import re
from typing import List, Dict
from app.models.document_models import ExtractedField

async def parse_document_text(text: str) -> List[ExtractedField]:
    """Parse extracted text to find exam-related fields"""
    
    parsed_fields = []
    
    if not text or len(text.strip()) < 10:
        return parsed_fields
    
    print(f"Parsing text: {len(text)} characters")
    
    # Enhanced patterns for exam documents
    patterns = {
        "student_name": [
            r"Name:\s*([A-Za-z\s]{3,50})",
            r"Student Name:\s*([A-Za-z\s]{3,50})",
        ],
        "roll_number": [
            r"Roll No:\s*([A-Za-z0-9\-\s]{2,20})",
            r"Roll Number:\s*([A-Za-z0-9\-\s]{2,20})",
        ],
        "subject": [
            r"Subject:\s*([A-Za-z\s]{3,30})",
            r"English Language",
            r"MATHEMATICS",
            r"SCIENCE",
        ],
        "question_number": [
            r"Question\s*(\d+)",
            r"Q\.?\s*(\d+)",
        ],
        "marks": [
            r"Marks:\s*(\d+)",
            r"(\d+)\s*marks",
        ],
        "exam_type": [
            r"Board Examination",
            r"Final Exam",
        ]
    }
    
    # Search for patterns
    for field_name, regex_list in patterns.items():
        for pattern in regex_list:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if isinstance(match, tuple):
                    value = match[0] if match else ""
                else:
                    value = match
                
                value = value.strip()
                if value and len(value) > 1:
                    confidence = 0.8
                    parsed_fields.append(
                        ExtractedField(
                            field_name=field_name,
                            field_value=value,
                            confidence=confidence
                        )
                    )
                    print(f"Found {field_name}: {value}")
    
    # Extract questions
    question_matches = re.findall(r"(Question\s*\d+[^?]*\??)", text, re.IGNORECASE)
    for i, question in enumerate(question_matches[:10]):
        if len(question.strip()) > 15:
            parsed_fields.append(
                ExtractedField(
                    field_name=f"question_{i+1}",
                    field_value=question.strip(),
                    confidence=0.7
                )
            )
    
    print(f"Total fields extracted: {len(parsed_fields)}")
    return parsed_fields