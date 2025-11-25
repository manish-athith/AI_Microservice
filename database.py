from app.config import settings
import json
import os
from datetime import datetime

# Simple file-based database for demo (since MongoDB isn't installed)
class FileDatabase:
    def __init__(self):
        self.data_file = "documents_db.json"
        self._ensure_data_file()
    
    def _ensure_data_file(self):
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                json.dump({}, f)
    
    async def insert_document(self, document_data):
        with open(self.data_file, 'r') as f:
            data = json.load(f)
        
        doc_id = str(len(data) + 1)
        document_data['_id'] = doc_id
        document_data['upload_date'] = datetime.utcnow().isoformat()
        
        data[doc_id] = document_data
        
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)
        
        return doc_id
    
    async def find_document(self, doc_id):
        with open(self.data_file, 'r') as f:
            data = json.load(f)
        
        return data.get(doc_id)
    
    async def update_document(self, doc_id, update_data):
        with open(self.data_file, 'r') as f:
            data = json.load(f)
        
        if doc_id in data:
            data[doc_id].update(update_data)
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        return False

# Create database instance
file_db = FileDatabase()

# Mock the MongoDB functions to use our file database
async def connect_to_mongo():
    print(" Using file-based database (MongoDB not required)")

async def close_mongo_connection():
    print(" Database connection closed")

def get_documents_collection():
    return file_db