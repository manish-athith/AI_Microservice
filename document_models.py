from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List, Dict, Any
from datetime import datetime
from bson import ObjectId

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)

    @classmethod
    def __get_pydantic_json_schema__(cls, field_schema):
        field_schema.update(type="string")

# Request/Response Models
class DocumentUpload(BaseModel):
    filename: str
    content_type: str

class ExtractedField(BaseModel):
    field_name: str
    field_value: str
    confidence: float

class DocumentResponse(BaseModel):
    id: str
    filename: str
    upload_date: datetime
    extracted_text: str
    parsed_fields: List[ExtractedField]
    status: str

# Database Model
class DocumentDB(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    filename: str
    upload_date: datetime = Field(default_factory=datetime.utcnow)
    extracted_text: str
    parsed_fields: List[Dict[str, Any]]
    status: str = "processed"

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
    )