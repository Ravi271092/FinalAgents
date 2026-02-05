# agents/requirement_agent.py
# from rtm.rtm_generator_agent import derive_requirement_id

# class RequirementAgent:
#     def run(self, image_path):
#         return derive_requirement_id(image_path)
    
from rtm.rtm_generator import derive_requirement_id

# class RequirementAgent:
#     def run(self, image_path: str) -> str:
#         return derive_requirement_id(image_path)

class RequirementAgent:
    def run(self, image_path):
        print(f"[RequirementAgent] Deriving requirement ID for {image_path}...")
        req_id = derive_requirement_id(image_path)
        print(f"[RequirementAgent] Requirement ID: {req_id}")
        return req_id


