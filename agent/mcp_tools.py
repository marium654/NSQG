# agent/mcp_tools.py

def log_quiz_result(user: str, quiz_data: dict, score: int):
    """
    Logs the user's quiz result.
    In the future, this could be a Context7 MCP tool call.
    """
    print(f"Logging quiz result for user {user}:")
    print(f"Score: {score}/{len(quiz_data['questions'])}")
