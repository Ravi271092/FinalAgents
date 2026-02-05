# agents/csv_agent.py
from utils.file_utils import save_test_cases_csv, save_rtm_csv

class CSVAgent:
    def run(self, result, image_path):
        test_case_rows = [
            [
                tc.get("TestCaseID", ""),
                tc.get("RequirementID", ""),
                tc.get("Title", ""),
                tc.get("Preconditions", ""),
                tc.get("Steps", ""),
                tc.get("ExpectedResult", ""),
                tc.get("Type", "")
            ] for tc in result.get("test_cases", [])
        ]
        rtm_rows = [
            [
                r.get("RequirementID", ""),
                r.get("TestCaseID", ""),
                r.get("CoverageType", "")
            ] for r in result.get("rtm", [])
        ]
        save_test_cases_csv(test_case_rows, image_path)
        save_rtm_csv(rtm_rows, image_path)




