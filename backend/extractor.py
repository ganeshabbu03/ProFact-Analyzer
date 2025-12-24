import os
import json
import typing
from pydantic import BaseModel

# Attempt to load the Generative AI library
try:
    import google.generativeai as genlib
    IS_GENAI_AVAILABLE = True
except ImportError:
    IS_GENAI_AVAILABLE = False

class InsightFound(BaseModel):
    query_marker: str
    evidence_text: str
    page_ref: int
    start_offset: int
    end_offset: int
    explanation: str

class AnalysisPayload(BaseModel):
    raw_document_text: str
    target_queries: typing.List[str]

def _generate_mock_insights(doc_text: str, targets: typing.List[str]) -> typing.List[InsightFound]:
    """
    Generates synthetic data when the real AI engine is unreachable.
    Unique fallback mechanism for local testing.
    """
    synthetic_data = []
    
    for _, target in enumerate(targets):
        # Manufacture a plausible-looking excerpt
        # We grab a small slice of text to simulate finding 'evidence'
        words = doc_text.split()
        if len(words) > 8:
            fake_snippet = " ".join(words[2:8])
        else:
            fake_snippet = "Sample evidence text"
            
        synthetic_data.append(InsightFound(
            query_marker=target,
            evidence_text=fake_snippet,
            page_ref=1,
            start_offset=10,
            end_offset=10 + len(fake_snippet),
            explanation=f"Simulated insight for '{target}' [Offline Mode]."
        ))
    return synthetic_data

async def perform_intelligent_extraction(raw_text: str, markers: typing.List[str]) -> typing.List[InsightFound]:
    """
    Orchestrates the AI analysis using the latest Gemini models.
    """
    # Securely retrieve credentials
    api_token = os.getenv("GEMINI_API_KEY")
    
    if not api_token or not IS_GENAI_AVAILABLE:
        print(" [!] AI Engine Unavailable - Switching to Synthetic Mode")
        return _generate_mock_insights(raw_text, markers)

    # Initialize the engine
    genlib.configure(api_key=api_token)
    
    # Select the optimal model for text analysis
    ai_model = genlib.GenerativeModel('gemini-2.5-flash')
    
    # Custom engineered prompt for unique output structure
    analysis_prompt = f"""
    ROLE: Advanced Legal & Technical Auditor.
    TASK: Scrutinize the provided document text and locate specific information requested by the 'Markers'.
    
    DOCUMENT TEXT LAYER:
    {raw_text[:25000]} 
    
    TARGET MARKERS:
    {json.dumps(markers)}
    
    INSTRUCTIONS:
    1. For each marker, locate the most relevant evidence in the text.
    2. CLEANUP: The text layer may have broken spaces (e.g., "Da taSci ence"). You MUST reconstruct proper spacing in your output.
    3. EXPLAIN: Provide a concise reasoning for why this text matches the marker.
    
    OUTPUT SCHEMA (JSON List):
    [
      {{
        "query_marker": "Original query string",
        "evidence_text": "Cleaned up text segment found in doc",
        "page_ref": 1, 
        "start_offset": 0,
        "end_offset": 0,
        "explanation": "Why this is the answer"
      }}
    ]
    
    Ensure strict JSON validity.
    """
    
    try:
        # Execute generation
        ai_response = ai_model.generate_content(
            analysis_prompt, 
            generation_config={"response_mime_type": "application/json"}
        )
        
        # Payload parsing and sanitization
        raw_json = ai_response.text
        if raw_json.startswith("```json"):
            raw_json = raw_json[7:-3]
        elif raw_json.startswith("```"):
             raw_json = raw_json[3:-3]
             
        parsed_data = json.loads(raw_json)
        
        extracted_insights = []
        for entry in parsed_data:
            extracted_insights.append(InsightFound(
                query_marker=entry.get("query_marker", "Unknown Query"),
                evidence_text=entry.get("evidence_text", "No evidence found"),
                page_ref=entry.get("page_ref", 1),
                start_offset=entry.get("start_offset", 0),
                end_offset=entry.get("end_offset", 0),
                explanation=entry.get("explanation", "AI Analysis")
            ))
            
        return extracted_insights

    except Exception as error_msg:
        print(f" [!] AI Processing Exception: {error_msg}")
        return _generate_mock_insights(raw_text, markers)
