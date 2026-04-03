
import pytesseract
from pdf2image import convert_from_path
import os

def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Converts a scanned PDF into images and extracts text using Tesseract OCR.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"Cannot find the file: {pdf_path}")

    print(f"Processing {pdf_path}...")
    
    # Convert PDF pages to images (requires poppler-utils installed on system)
    pages = convert_from_path(pdf_path, dpi=300)
    
    full_text = []
    for i, page in enumerate(pages):
        print(f"Running OCR on page {i + 1}...")
        # Add custom config to handle noisy text better if needed
        custom_config = r'--oem 3 --psm 6'
        text = pytesseract.image_to_string(page, config=custom_config)
        full_text.append(text)
        
    return "\n".join(full_text)

# --- Test the OCR ---
if __name__ == "__main__":
    # Example usage (replace with a real scanned pdf)
    # text = extract_text_from_pdf("sample_contract.pdf")
    # print(text)
    pass