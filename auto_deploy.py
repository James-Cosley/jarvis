import base64
import re
import time

import requests
from google import genai

# --- Configuration ---
GEMINI_API_KEY = "AQ.Ab8RN6I7XFjAC-p3pamMLxJXRaAOraqGEcT3LVIF5ng7iDVV6A"
GITHUB_TOKEN = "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"
GITHUB_USERNAME = "James-Cosley"
RENDER_API_KEY = "rnd_QRgLvaA5UeUt2Z7qk9QyI9SesRqF"
RENDER_OWNER_ID = "tea-dcarov97lnhs73ck0ji0" 

# Fast model first, fallback if busy (503)
MODELS = ["gemini-3.8-flash", "gemini-4-hydrogen"]


def extract_html(text: str) -> str:
    """Strips markdown html fences if Gemini includes them."""
    fence = "`" * 3
    match = re.search(rf"{fence}html\s*(.*?)\s*{fence}", text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    return text.strip()


def call_gemini_stream(client, prompt: str, retries: int = 3, delay: int = 3) -> str:
    """Streams the response to prevent timeouts and falls back across models."""
    for model_name in MODELS:
        for attempt in range(retries):
            try:
                print(f"   Generating with {model_name} (attempt {attempt + 1}/{retries})...")
                chunks = []
                for chunk in client.models.generate_content_stream(
                    model=model_name,
                    contents=prompt,
                ):
                    if chunk.text:
                        chunks.append(chunk.text)
                        print(".", end="", flush=True)
                print(" Done!")
                return "".join(chunks)
            except Exception as e:
                print(f"\n   {model_name} error ({type(e).__name__}: {e}). Retrying in {delay}s...")
                time.sleep(delay)
    raise RuntimeError("All models failed after retries.")


def generate_website_html(user_prompt: str) -> str:
    client = genai.Client(api_key=GEMINI_API_KEY)
    build_prompt = f"""
Create a fun, playable browser game in a single compact index.html file.

Game request: {user_prompt}

Rules:
- Keep the code clean, concise, and fast to load.
- Crisp visuals, smooth controls, and a restart button.
- Output ONLY the complete HTML code (no explanations).
"""
    print("1. Designing and generating game...")
    return extract_html(call_gemini_stream(client, build_prompt))


def upgrade_website_html(existing_html: str, upgrade_request: str) -> str:
    client = genai.Client(api_key=GEMINI_API_KEY)
    upgrade_prompt = f"""
You are upgrading an existing browser game in a single index.html file.

<current_html>
{existing_html}
</current_html>

Upgrade requested by user: {upgrade_request}

Rules:
- Keep all existing working features unless the upgrade asks to change them.
- Output ONLY the complete, updated HTML code (no explanations).
"""
    print("2. Applying upgrade with Gemini...")
    return extract_html(call_gemini_stream(client, upgrade_prompt))


def get_github_file(repo_name: str, path: str = "index.html"):
    """Fetches the current index.html content and SHA from GitHub."""
    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
    }
    url = f"https://api.github.com/repos/{GITHUB_USERNAME}/{repo_name}/contents/{path}"
    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    content = base64.b64decode(data["content"]).decode("utf-8")
    return content, data["sha"]


def create_github_repo(repo_name: str) -> str:
    print(f"2. Creating GitHub repository '{repo_name}'...")
    url = "https://api.github.com/user/repos"
    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
    }
    payload = {"name": repo_name, "private": False, "auto_init": True}
    resp = requests.post(url, headers=headers, json=payload, timeout=30)

    if resp.status_code == 422 and "already exists" in resp.text.lower():
        print("   Repo already exists, reusing it.")
        return f"https://github.com/{GITHUB_USERNAME}/{repo_name}"

    resp.raise_for_status()
    return resp.json()["html_url"]


def push_index_html_to_github(
    repo_name: str,
    html_content: str,
    sha: str = None,
    message: str = "Deploy generated game",
):
    print("3. Uploading index.html to GitHub...")
    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
    }
    url = f"https://api.github.com/repos/{GITHUB_USERNAME}/{repo_name}/contents/index.html"

    if sha is None:
        existing = requests.get(url, headers=headers, timeout=30)
        if existing.status_code == 200:
            sha = existing.json().get("sha")

    payload = {
        "message": message,
        "content": base64.b64encode(html_content.encode("utf-8")).decode("utf-8"),
    }
    if sha:
        payload["sha"] = sha

    resp = requests.put(url, headers=headers, json=payload, timeout=30)
    resp.raise_for_status()
    print("   Uploaded index.html!")


def deploy_to_render(repo_name: str, repo_url: str):
    print("4. Creating Render static site service...")
    url = "https://api.render.com/v1/services"
    headers = {
        "Authorization": f"Bearer {RENDER_API_KEY}",
        "Accept": "application/json",
        "Content-Type": "application/json",
    }
    payload = {
        "type": "static_site",
        "name": repo_name,
        "ownerId": RENDER_OWNER_ID,
        "repo": repo_url,
        "autoDeploy": "yes",
        "serviceDetails": {
            "publishPath": ".",
        },
    }
    resp = requests.post(url, headers=headers, json=payload, timeout=30)
    if resp.status_code == 400 and "already exists" in resp.text.lower():
        print("   Render service already exists — GitHub push will trigger auto-deploy!")
        return
    resp.raise_for_status()
    service = resp.json().get("service", resp.json())
    print(f"   Render service created! URL: {service.get('serviceDetails', {}).get('url', 'Check Render dashboard')}")


if __name__ == "__main__":
    mode = input("Do you want to (n)ew game or (u)pgrade an existing game? [n/u]: ").strip().lower()
    site_name = input("Enter website/repo name (lowercase, hyphens only): ").strip()

    if mode == "u":
        print(f"1. Fetching current index.html from '{site_name}'...")
        current_html, current_sha = get_github_file(site_name)
        upgrade_request = input("What would you like to upgrade or add?: ").strip()
        updated_html = upgrade_website_html(current_html, upgrade_request)
        push_index_html_to_github(
            site_name,
            updated_html,
            sha=current_sha,
            message=f"Upgrade: {upgrade_request[:50]}",
        )
        print("\nDone! Render will automatically redeploy your upgraded game in a minute.")
    else:
        user_prompt = input("Describe the website or game you want to build: ").strip()
        html = generate_website_html(user_prompt)
        repo_url = create_github_repo(site_name)
        push_index_html_to_github(site_name, html)
        deploy_to_render(site_name, repo_url)
        print("\nDone! Check your Render dashboard for the live link.")