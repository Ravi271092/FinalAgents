# agents/ocr_agent.py
from ocr.ocr_service import extract_text_from_image

# class OCRAgent:
#     def run(self, image_path: str) -> str:
#         return extract_text_from_image(image_path)


class OCRAgent:
    def run(self, image_path):
        print(f"[OCRAgent] Extracting text from {image_path}...")
        text = extract_text_from_image(image_path)
        print(f"[OCRAgent] Extracted text: {text[:50]}...")  # show only first 50 chars
        return text

