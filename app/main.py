from fastapi import FastAPI, HTTPException
from openai import OpenAIError

from app.schema.device import ExtractRequest, ExtractResponse, SearchRequest, SearchResponse, SearchResult
from app.services.extraction import ExtractionError, UnsafeInputError, extract_device
from app.services.search import hybrid_search

app = FastAPI(title="Mobile Device Assistant API")


@app.post("/extract", response_model=ExtractResponse)
def extract(request: ExtractRequest):
    try:
        return extract_device(request.text)
    except UnsafeInputError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except ExtractionError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error
    except OpenAIError as error:
        raise HTTPException(status_code=502, detail="The extraction provider is unavailable.") from error


@app.post("/search", response_model=SearchResponse)
def search(request: SearchRequest):
    results = hybrid_search(request.q)
    return SearchResponse(
        results=[SearchResult(document=document, score=score) for document, score in results]
    )
