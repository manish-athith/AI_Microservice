import requests
import time
import os

BASE_URL = "http://localhost:8000"

def check_status(doc_id, max_wait=60):
    """Check status with progress updates"""
    print("Waiting for processing...")
    for i in range(max_wait):
        try:
            status_response = requests.get(f"{BASE_URL}/status/{doc_id}")
            if status_response.status_code == 200:
                status_data = status_response.json()
                current_status = status_data['status']
                
                if current_status == "completed":
                    print("Processing completed!")
                    return True
                elif "error" in current_status:
                    print(f"Processing failed: {current_status}")
                    return False
                else:
                    if i % 10 == 0:
                        print(f"   ...{i} seconds - Status: {current_status}")
            else:
                print(f"   ...{i} seconds - Checking status...")
                
        except Exception as e:
            print(f"   ...{i} seconds - Status check failed: {e}")
        
        time.sleep(1)
    
    print("Timeout waiting for processing")
    return False

def test_pdf_upload(pdf_path):
    """Test uploading a PDF file and extracting exam fields"""
    
    if not os.path.exists(pdf_path):
        print(f"File not found: {pdf_path}")
        return False
    
    try:
        print(f"Uploading: {pdf_path}")
        with open(pdf_path, "rb") as f:
            files = {"file": (os.path.basename(pdf_path), f, "application/pdf")}
            response = requests.post(f"{BASE_URL}/upload", files=files)
        
        print("Upload Response:", response.json())
        
        if response.status_code == 200:
            doc_id = response.json()["document_id"]
            print(f"Upload successful! Document ID: {doc_id}")
            
            if check_status(doc_id):
                print("Getting final results...")
                results_response = requests.get(f"{BASE_URL}/results/{doc_id}")
                
                if results_response.status_code == 200:
                    results = results_response.json()
                    print("\n" + "="*60)
                    print("DOCUMENT PROCESSING COMPLETE!")
                    print("="*60)
                    print(f"Filename: {results['filename']}")
                    print(f"Status: {results['status']}")
                    print(f"Total Fields Extracted: {len(results['parsed_fields'])}")
                    
                    categories = {}
                    for field in results['parsed_fields']:
                        if field['field_name'] not in categories:
                            categories[field['field_name']] = []
                        categories[field['field_name']].append(field)
                    
                    print("\nEXTRACTED FIELDS:")
                    print("-" * 40)
                    for category, fields in categories.items():
                        print(f"\n{category.upper()}:")
                        for field in fields[:5]:
                            print(f"   - {field['field_value']} (confidence: {field['confidence']})")
                    
                    if results['extracted_text']:
                        print(f"\nTEXT PREVIEW (first 300 chars):")
                        print("-" * 40)
                        preview = results['extracted_text'][:300] + "..." if len(results['extracted_text']) > 300 else results['extracted_text']
                        print(preview)
                        
                    print(f"\nTotal text length: {len(results.get('extracted_text', ''))} characters")
                    
                    return True
                else:
                    print(f"Results error: {results_response.json()}")
            else:
                print("Processing did not complete successfully")
            
        return False
        
    except Exception as e:
        print("Upload test failed:", e)
        return False

if __name__ == "__main__":
    print("AI-Powered Document Microservice - IMPROVED TEST")
    print("=" * 60)
    
    pdf_files = [
        "eng_1.pdf",
        "2_1_1_English L & L.pdf"
    ]
    
    successful_tests = 0
    
    for pdf_file in pdf_files:
        if os.path.exists(pdf_file):
            print(f"\nTESTING: {pdf_file}")
            print("-" * 40)
            if test_pdf_upload(pdf_file):
                successful_tests += 1
        else:
            print(f"File not found: {pdf_file}")
    
    print("\n" + "=" * 60)
    print(f"TEST SUMMARY: {successful_tests}/{len(pdf_files)} files processed successfully")
    print("=" * 60)