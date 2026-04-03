from fastapi import FastAPI, UploadFile, File
import shutil
import os
from week1_ocr_pipeline import extract_text_from_pdf
from week2_ner_spacy import extract_entities
from week3_rules import apply_heuristics

app = FastAPI(title="LexiScan Auto API")

@app.post("/extract")
async def extract_contract_data(file: UploadFile = File(...)):
    """
    End-to-End Pipeline: Accepts PDF -> OCR -> NER -> Heuristics -> JSON
    """
    # 1. Save uploaded file temporarily
    temp_pdf_path = f"temp_{file.filename}"
    with open(temp_pdf_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    try:
        # 2. Week 1: OCR Extraction
        raw_text = extract_text_from_pdf(temp_pdf_path)
        
        # 3. Week 2: NER Deep Learning Model
        raw_entities = extract_entities(raw_text)
        if "error" in raw_entities:
            return raw_entities # Model not trained yet
            
        # 4. Week 3: Rule-Based Heuristics
        final_entities = apply_heuristics(raw_entities)
        
        return {
            "status": "success",
            "filename": file.filename,
            "extracted_data": final_entities
        }
        
    finally:
        # Clean up the temporary file
        if os.path.exists(temp_pdf_path):
            os.remove(temp_pdf_path)

# Run with: uvicorn app:app --reload