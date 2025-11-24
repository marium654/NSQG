# agent/agent_core.py

import json
import google.generativeai as genai
from . import config
from . import prompts

genai.configure(api_key=config.GEMINI_API_KEY)
model = genai.GenerativeModel(config.GEMINI_MODEL_NAME)

def summarize_pdf_agent(pdf_text: str) -> str:
    """
    Summarizes the given PDF text using the Gemini API.
    """
    prompt = prompts.SUMMARY_PROMPT.format(pdf_text=pdf_text)
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error during summarization: {e}"

def generate_quiz_agent(pdf_text: str, quiz_type: str, num_questions: int) -> dict:
    """
    Generates a quiz from the given PDF text using the Gemini API.
    """
    prompt = prompts.QUIZ_PROMPT.format(
        quiz_type=quiz_type,
        num_questions=num_questions,
        pdf_text=pdf_text
    )
    try:
        response = model.generate_content(prompt)
        # Clean the response by removing ```json and ```
        cleaned_response = response.text.strip().replace("```json", "").replace("```", "")
        return json.loads(cleaned_response)
    except json.JSONDecodeError:
        return {"error": "Failed to decode the quiz JSON from the API response."}
    except Exception as e:
        return {"error": f"An unexpected error occurred: {e}"}
