# agent/prompts.py

SUMMARY_PROMPT = """
Summarize the following text. The summary should have:
- A short title.
- A 2-4 paragraph overview.
- A bullet list of key points.

Text:
{pdf_text}
"""

QUIZ_PROMPT = """
Create a quiz from the following text.
The quiz should be in JSON format with the following structure:
{{
  "type": "{quiz_type}",
  "questions": [
    {{
      "id": 1,
      "question": "...",
      "options": ["A. ...", "B. ...", "C. ...", "D. ..."],
      "correct_option": "B",
      "explanation": "..."
    }}
  ]
}}

Number of questions: {num_questions}
Text:
{pdf_text}
"""
