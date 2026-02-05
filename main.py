# from orchestrator.master_orchestrator import MasterOrchestrator
# from ocr.ocr_service_agent import OCRAgent
# from rtm.rtm_generator_agent import RequirementAgent
# from memory.vector_store_agent import MemoryAgent
# from llm.test_case_agent import TestCaseAgent
# from utils.csvagent import CSVAgent

# from orchestrator.master_orchestrator import MasterOrchestrator
# from ocr.ocr_service_agent import OCRAgent
# from rtm.rtm_generator_agent import RequirementAgent
# from memory.vector_store_agent import MemoryAgent
# from llm.test_case_agent import TestCaseAgent
# from utils.csvagent import CSVAgent

from orchestrator.master_orchestrator import MasterOrchestrator

from ocr.ocr_service_agent import OCRAgent
from rtm.rtm_generator_agent import RequirementAgent
from memory.vector_store_agent import MemoryAgent
from llm.test_case_agent import TestCaseAgent
from utils.csvagent import CSVAgent
from utils.file_utils import get_image_files



#from agents import MasterOrchestrator, OCRAgent, RequirementAgent, MemoryAgent, TestCaseAgent, CSVAgent


from utils.file_utils import get_image_files

import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

IMAGE_FOLDER = "C:/Users/GenAIBLRANCUSR48/Documents/Agents/images"
RAG_PATH = "C:/Users/GenAIBLRANCUSR48/Documents/Agents/docs"







# Load RAG

def load_rag_context(rag_folder):
    context = []
    for file in os.listdir(rag_folder):
        if file.endswith(".txt"):
            with open(os.path.join(rag_folder, file), "r", encoding="utf-8") as f:
                context.append(f"\n### {file}\n{f.read()}")
    return "\n".join(context)

rag_context = load_rag_context(RAG_PATH)


# Initialize agents
agents = {
    "ocr": OCRAgent(),
    "requirement": RequirementAgent(),
    "memory": MemoryAgent(),
    "test_case": TestCaseAgent(),
    "csv": CSVAgent()
}

# Instantiate Master Orchestrator
master = MasterOrchestrator(agents, rag_context)

# Run orchestration
image_files = get_image_files(IMAGE_FOLDER)
master.run(image_files)
