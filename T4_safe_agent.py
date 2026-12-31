# safe_agent.py - simple allow-listed tool pattern

courses = {
    "python": {"deadline": "2027-01-15", "mentor": "Training Team"},
    "ai": {"deadline": "2027-01-20", "mentor": "AI Team"}
}


def get_course_info(course_name):
    key = course_name.strip().lower()
    if key not in courses:
        return {"error": "Course not found"}
    return {"course": key, **courses[key]}


TOOLS = {
    "get_course_info": get_course_info
}


def run_tool(tool_name, arguments):
    # Never execute arbitrary tool names or raw generated code.
    if tool_name not in TOOLS:
        return {"error": "Tool is not allowed"}
    if not isinstance(arguments, dict):
        return {"error": "Arguments must be an object"}
    course_name = arguments.get("course_name", "")
    if not isinstance(course_name, str) or not course_name.strip():
        return {"error": "A course_name is required"}
    return TOOLS[tool_name](course_name)


if __name__ == "__main__":
    result = run_tool(
        "get_course_info",
        {"course_name": "python"}
    )
    print(result)
    # Connect an LLM tool-calling loop to choose this tool
    # and summarize its returned result for the user.
