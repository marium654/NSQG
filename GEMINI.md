Project Title
 PDF Summarizer & Quiz Generator Agent
 Using OpenAgents SDK, Streamlit, PyPDF, Gemini, and Context7 MCP
 Phase 1 – Requirements & Design
  Clarify Functional Requirements
 User uploads a PDF.
 System extracts text using PyPDF.
 System generates a clean, meaningful summary.
 User can click Create Quiz after summarization.
 System generates quiz from the original PDF text, not from the 
summary.
 Quiz can be:
 MCQ only, or
 Mixed style MCQ  true/false + short answer).
  Clarify Non‑Functional Requirements
 Simple, responsive web UI (preferably Streamlit).
 Reasonable performance for medium‑sized PDFs (e.g., up to 50 
pages).
 Clear error messages for:
 Invalid PDFs.
 Very large PDFs.
 LLM or network errors.
  Choose Tech Stack
 Programming language: Python
 UI Streamlit
 PDF extraction: PyPDF (pypdf / PyPDF2
 Project Title
 1
LLM Gemini (via Gemini CLI / API, wrapped by OpenAgents SDK
 Agent framework: OpenAgents SDK
 Tool provider: Context7 MCP
  Define High‑Level Architecture
 Frontend Streamlit app):
 Handles file upload.
 Collects user options (quiz type, number of questions).
 Displays summary and quiz.
 Backend logic Python modules):
 PDF text extraction with PyPDF.
 Prompt building for summary and quiz.
 Calls to OpenAgents  Gemini.
 Optional Context7 MCP tool calls.
 Phase 2 – Project Setup
  Initialize Project
 Create project folder 
pdf_quiz_agent/ .
 Initialize a virtual environment.
 Create a 
requirements.txt with entries like:
 streamlit
 pypdf or 
PyPDF2
 openagents (or appropriate OpenAgents SDK package)
 google-generativeai (if using Gemini API directly)
 Any MCP/Context7 dependencies.
  Set Up Configuration
 Project Title
 Create 
agent/
 config.py to manage:
 GEMINI_MODEL_NAME
 2
 GEMINI_API_KEY
Context7 credentials / MCP config.
 Use environment variables for secrets:
 export GEMINI_API_KEY...
 export CONTEXT7_API_KEY...
  Set Up File Structure
 pdf_quiz_agent/
 │
 ├─ app.py                 # Streamlit UI
 ├─ agent/
 │   ├─ __init__.py
 │   ├─ config.py          # API keys, model names
 │   ├─ pdf_utils.py       # PDF text extraction
 │   ├─ prompts.py         # Prompt templates
 │   ├─ agent_core.py      # Agent logic OpenAgents  Gemini)
 │   └─ mcp_tools.py       # Context7 MCP integration
 └─ requirements.txt
 Phase 3 – Core Building Blocks
  Implement PDF Extraction PyPDF
 In 
pdf_
 utils.py :
 Implement 
extract_text_from_pdf(file) → str :
 Open file with PyPDF.
 Iterate pages.
 Extract text and concatenate.
 Normalize whitespace.
 Add basic error handling:
 Corrupted PDF.
 Empty text.
  Design Prompts (
 prompts.py)
 Project Title
 Summary prompt:
 3
Input: 
pdf_text .
 Output: structured summary with:
 Short title.
 24 paragraph overview.
 Bullet list of key points.
 Quiz prompt:
 Input: original 
questions).
 pdf_text and options MCQ or mixed, number of 
Output: JSON with:
 {
 }
 "type": "mcq" or "mixed",
 "questions": [
 {
 "id" 1,
 "question": "...",
 "options": ["A. ...", "B. ...", "C. ...", "D. ..."],
 "correct_option": "B",
 "explanation": "..."
 }
 ]
  Integrate OpenAgents  Gemini (agent_
 core.py)
 Initialize OpenAgents client configured to talk to Gemini.
 Project Title
 Implement:
 summarize_pdf_agent(pdf_text: str) → str
 generate_quiz_agent(pdf_text: str, quiz_type: str, num_questions: int) → dict
 Each function:
 Builds proper prompt (from 
Calls LLM via OpenAgents.
 prompts.py ).
 Parses and returns clean output (text summary / quiz JSON.
 4
 Integrate Context7 MCP (mcp_
 tools.py)
 Register Context7 tools with the OpenAgents runtime.
 Decide minimal MCP usage, for example:
 Log quiz results.
 Fetch additional context.
 Ensure:
 Tools are discoverable by the agent.
 You can call at least one tool to demonstrate integration.
 Phase 4 – UI Implementation (Streamlit)
  Create Streamlit Layout (
 app.py)
 Sidebar:
 File uploader for PDF.
 Quiz settings:
 Select box: 
Quiz type = ["MCQ only", "Mixed"] .
 Slider: 
Number of questions .
 Buttons:
 Summarize PDF .
 Create Quiz (disabled until summary is ready).
 Main area:
 Tabs: 
"Summary" and 
"Quiz" .
  Handle File Upload and Text Extraction
 When a user uploads a PDF
 Read file into memory.
 Call 
extract_text_from_pdf .
 Store the resulting text in 
st.session_state["pdf_text"] .
 Show a small preview: first 12 paragraphs or first N characters.
 Project Title
 5
  Implement Summary Flow
When user clicks Summarize PDF:
 Check that 
pdf_text exists.
 Use 
with st.spinner("Summarizing PDF...") :
 Call 
summarize_pdf_agent(pdf_text) .
 Store result in 
st.session_state["summary"] .
 In Summary tab:
 Display nicely in a card/container.
  Implement Quiz Generation Flow
 Enable Create Quiz button only if 
On Create Quiz:
 Read 
pdf_text (not summary).
 Read user quiz options:
 quiz_type .
 num_questions .
 Use 
summary exists.
 with st.spinner("Generating quiz...") :
 Call 
generate_quiz_agent(pdf_text, quiz_type, num_questions) .
 Store in 
st.session_state["quiz"] .
  Render Quiz and Capture Answers
 Project Title
 In Quiz tab:
 If quiz data exists:
 Loop through questions.
 For each MCQ
 Display question text.
 Use 
st.radio for options.
 Store answers in 
st.session_state["answers"][question_id] .
 Add Submit Quiz button.
 On Submit Quiz:
 6
Compare user answers with 
correct_option .
 Compute score.
 Display:
 Total correct / total questions.
 Per‑question feedback and explanation.
 Phase 5 – Testing & Validation
  Unit Tests for Core Logic
 Test PDF extraction on a sample PDF.
 Test prompt building for:
 Summary.
 Quiz.
 Test that quiz JSON from LLM can be parsed safely.
 If parsing fails, show a user‑friendly error.
  End‑to‑End Manual Testing
 Use different PDFs:
 Short article.
 Lecture notes.
 Longer chapter.
 Validate:
 Summary fidelity (captures main ideas).
 Quiz relevance and difficulty.
 UI responsiveness and clarity.
  Edge Cases
 Empty or near‑empty PDF.
 Very long PDFs (maybe add character limit or chunking).
 No internet / LLM failure:
 Show error and suggest retry.
 Project Title
 7
Phase 6 – Enhancements (Optional)
  UI & UX Improvements
 Download buttons:
 Download summary as 
Download quiz JSON.
 .txt or 
.md .
 “Regenerate quizˮ button for new variations.
 Difficulty selector: Easy / Medium / Hard.
  Further Agent Intelligence
 Use Context7 tools to:
 Store generated quizzes.
 Retrieve userʼs past quizzes.
 Let agent:
 Analyze userʼs quiz performance.
 Adjust difficulty over time.
 Phase 7 – Documentation & Packaging
  Create README / Documentation
 Describe:
 Project overview.
 Setup instructions.
 Environment variables.
 How to run: 
streamlit run 
Example screenshots.
  Prepare for PDF Export
 Project Title
 Copy this entire plan into:
 A Notion page, or
 A Word/Google Doc.
 Export that page as PDF.
 app.py .
 8
Share or submit it as your “Step‑by‑Step Project Plan."