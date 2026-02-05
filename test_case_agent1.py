import json
import re
from langchain_ollama import ChatOllama

def _extract_json(text: str):
    """
    Extract first JSON object from LLM output
    """
    match = re.search(r"\{[\s\S]*\}", text)
    if not match:
        return None
    return match.group(0)

def generate_test_cases_and_rtm(ui_text: str, requirement_id: str, rag_context:str):
    prompt = f"""
You are a senior QA engineer for an enterprise application.

UI Screen Text:
{ui_text}

Relevant Application Requirements (RAG):
{rag_context}


Return ONLY valid JSON in this exact schema.
No explanations. No markdown.

{{
  "test_cases": [
    {{
      "TestCaseID": "TC-001",
      "RequirementID": "{requirement_id}",
      "Title": "",
      "Preconditions": "",
      "Steps": "",
      "ExpectedResult": "",
      "Type": "Positive | Negative | Edge"
    }}
  ],
  "rtm": [
    {{
      "RequirementID": "{requirement_id}",
      "TestCaseID": "TC-001",
      "CoverageType": "Full | Partial"
    }}
  ]
}}
"""

    llm = ChatOllama(
        model="llama-3.2-3b-it:latest",
        temperature=0.1,
        streaming=False,
        num_ctx=4096
    )
    messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": "Generate Test cases based on the requirement.txt"}
    ]
    response = llm.invoke(input=messages)

    if not response.content.strip():
        raise RuntimeError("LLM returned empty response")

    json_text = _extract_json(response.content)

    if not json_text:
        raise RuntimeError("No JSON found in LLM output")

    return json.loads(json_text)