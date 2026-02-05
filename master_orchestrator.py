# orchestrator/master_orchestrator.py
class MasterOrchestrator:
    def __init__(self, agents, rag_context):
        self.ocr_agent = agents["ocr"]
        self.req_agent = agents["requirement"]
        self.memory_agent = agents["memory"]
        self.test_case_agent = agents["test_case"]
        self.csv_agent = agents["csv"]
        self.rag_context = rag_context

    def run(self, image_files):
        for image_path in image_files:
            print(f"[INFO] Processing {image_path}")
            
            # Step 1: OCR
            ui_text = self.ocr_agent.run(image_path)
            
            # Step 2: Requirement ID
            requirement_id = self.req_agent.run(image_path)
            
            # Step 3: Memory Cache
            cached, query_hash = self.memory_agent.check_cache(ui_text, requirement_id)
            if cached:
                result = cached
            else:
                # Step 4: Generate test cases & RTM
                result = self.test_case_agent.run(ui_text, requirement_id, self.rag_context)
                # Step 5: Store in memory
                self.memory_agent.store(query_hash, result)
            
            # Step 6: Save CSVs
            self.csv_agent.run(result, image_path)
