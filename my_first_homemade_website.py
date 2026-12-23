import re
from ddgs import DDGS
from google import genai

# 1. Initialize client (replace with your new, regenerated API key)
ai = genai.Client(api_key="AQ.Ab8RN6I7XFjAC-p3pamMLxJXRaAOraqGEcT3LVIF5ng7iDVV6A")

# 2. Get user input
prompt_msg = "Put in the product in the format of (I want (product)): "
thing = input(prompt_msg)

# 3. Extract the product name
if "i want" in thing.lower():
  # Split on 'i want' (case-insensitive) and clean up parentheses
  query = re.split(r"i want", thing, flags=re.IGNORECASE)[-1]
  stuff = re.sub(r"[()]", "", query).strip()
else:
  stuff = thing.strip()

print(f"Searching for: {stuff}")

# 4. Search DuckDuckGo for renewal pricing
with DDGS() as ddgs:
  results = list(ddgs.text(f"{stuff} renewal price", max_results=3))

context = "\n".join([f"{r['title']}: {r['body']}" for r in results])

# 5. Summarize with Gemini
ai_prompt = (
    f"Summarize the following search results for {stuff}, finding the price "
    "per renewal plus per month and year how much after each month/year and what you could get if you saved it instead:\n\n"
    f"{context}"
)

# Pass the current, supported model name directly
response = ai.models.generate_content(
    model="gemini-3.5-flash-lite", contents=ai_prompt
)

print(response.text)


# Use .text to print just the answer instead of the raw response object
print(response.text)

