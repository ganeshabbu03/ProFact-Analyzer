from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import typing
import json
import io
from pydantic import BaseModel
from pypdf import PdfReader

# Custom module import
from extractor import perform_intelligent_extraction, InsightFound

# Initialize Environment
load_dotenv()

# Application Instance
app = FastAPI(title="ProFact Analyzer", description="Advanced PDF Insight Engine")

# Security & Access Control
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalysisResultEnvelope(BaseModel):
    insights: typing.List[InsightFound]
    metadata: typing.Dict[str, str]

@app.get("/")
def heartbeat():
    return {"status": "active", "service": "ProFact Engine v1.0"}

@app.post("/analyze-document", response_model=AnalysisResultEnvelope)
async def process_document_request(
    document: UploadFile = File(...),
    query_markers: str = Form(...) 
):
    """
    Ingests a value-added document and a set of query markers for intelligent analysis.
    """
    # Validate content type
    if document.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Unsupported Media Type: PDF Required")
    
    try:
        # Decode markers
        target_list = json.loads(query_markers)
        if not isinstance(target_list, list):
             raise HTTPException(status_code=400, detail="Malformed Data: Markers must be a list")

        # Read Stream
        file_buffer = await document.read()
        pdf_stream = io.BytesIO(file_buffer)
        
        # PDF Layer Extraction
        reader_instance = PdfReader(pdf_stream)
        accumulated_text = ""
        
        for p_idx, page in enumerate(reader_instance.pages):
            accumulated_text += page.extract_text() + "\n"
            
        # Execute core logic
        discovered_insights = await perform_intelligent_extraction(accumulated_text, target_list)
        
        return AnalysisResultEnvelope(
            insights=discovered_insights,
            metadata={
                "filename": document.filename, 
                "total_pages": str(len(reader_instance.pages))
            }
        )

    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="JSON Parsing Failure")
    except Exception as e:
        print(f"System Error: {e}")
        raise HTTPException(status_code=500, detail="Internal Processing Error")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
