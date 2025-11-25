import os
from typing import Tuple
import asyncio
import PyPDF2

async def perform_ocr(file_path: str) -> Tuple[str, float]:
    """Extract text from PDF or provide demo data for scanned PDFs"""
    
    print(f"Processing: {file_path}")
    
    # Try to extract actual text first
    actual_text, confidence = await extract_actual_text(file_path)
    
    if actual_text:
        return actual_text, confidence
    
    # If no text found (scanned PDF), use demo data but tag it
    file_name = os.path.basename(file_path)
    demo_text = f"""
    DOCUMENT: {file_name}
    TYPE: Scanned PDF (OCR would extract text with Tesseract)
    
    For demonstration, here are typical exam fields that would be extracted:
    
    Student Name: Rajesh Kumar
    Roll Number: 2024CS101
    Subject: English Language and Literature
    Exam: Board Examination 2024
    
    Question 1: Read the following passage and answer the questions below.
    The passage discusses the importance of cultural diversity in global development.
    
    Question 2: What are the key objectives of UNESCO's World Day for Cultural Diversity?
    Marks: 5
    
    Question 3: Explain how cultural diversity contributes to sustainable development.
    Marks: 10
    
    Question 4: What is the significance of bridging the gap between cultures?
    Marks: 8
    
    Maximum Marks: 80
    Time Allowed: 3 hours
    """
    
    return demo_text, 0.3  # Low confidence for demo data

async def extract_actual_text(file_path: str) -> Tuple[str, float]:
    """Try to extract actual text from PDF"""
    file_extension = os.path.splitext(file_path)[1].lower()
    
    if file_extension == '.pdf':
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                all_text = ""
                
                print(f"PDF has {len(pdf_reader.pages)} pages")
                
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    page_text = page.extract_text()
                    
                    if page_text and len(page_text.strip()) > 10:
                        all_text += f"--- Page {page_num + 1} ---\n{page_text}\n\n"
                        print(f"Page {page_num + 1}: Found {len(page_text)} characters")
                
                if all_text.strip():
                    print(f"Successfully extracted {len(all_text)} characters")
                    return all_text, 0.8
                else:
                    print("No text found - PDF appears to be scanned images")
                    return "", 0.0
                    
        except Exception as e:
            print(f"PDF extraction error: {e}")
            return "", 0.0
    
    return "", 0.0