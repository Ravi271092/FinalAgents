# agents/test_case_agent_wrapper.py
from llm.test_case_agent1 import generate_test_cases_and_rtm

# class TestCaseAgent:
#     def run(self, ui_text, requirement_id, rag_context):
#         return generate_test_cases_and_rtm(ui_text, requirement_id, rag_context)

class TestCaseAgent:
    def run(self, ui_text, requirement_id, rag_context):
        print(f"[TestCaseAgent] Generating test cases for {requirement_id} using RAG context...")
        result = generate_test_cases_and_rtm(ui_text, requirement_id, rag_context)
        print(f"[TestCaseAgent] Generated {len(result.get('test_cases', []))} test cases")
        return result
    

    




