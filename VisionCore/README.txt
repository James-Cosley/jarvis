================================================================
  VISIONCORE OS v1.0 - QUICK START GUIDE
================================================================

1. INSTALL DEPENDENCIES:
   pip install fastapi uvicorn google-genai pydantic

2. ADD GEMINI API KEY (OPTIONAL - FOR PAGE FORGE):
   Create a .env file in this folder with:
   GEMINI_API_KEY=your_api_key_here

3. START SERVER:
   python -m uvicorn visioncore_website:app --host 127.0.0.1 --port 8091
   Open: http://127.0.0.1:8091
================================================================
