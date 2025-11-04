from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import Dict, Any, List, Optional
from pydantic import BaseModel
from loguru import logger
import json
import os
import time
import asyncio

router = APIRouter()

class TestCase(BaseModel):
    id: str
    query: str
    expectedAnswer: Optional[str] = None
    context: Optional[str] = None

class TestSetUpload(BaseModel):
    testCases: List[TestCase]

class EvaluationRequest(BaseModel):
    testSetId: str
    models: List[str]

class EvaluationResult(BaseModel):
    testCaseId: str
    modelId: str
    response: str
    latency: float
    accuracy: Optional[float] = None
    relevance: Optional[float] = None

@router.post("/test-set")
async def upload_test_set(data: TestSetUpload) -> Dict[str, Any]:
    """Upload a test set for evaluation"""
    logger.info(f"Received test set upload with {len(data.testCases)} test cases")
    
    try:
        # Save test set
        test_sets_dir = "data/test_sets"
        os.makedirs(test_sets_dir, exist_ok=True)
        
        # Use timestamp for unique ID
        test_set_id = f"test_set_{int(time.time())}"
        test_set_path = os.path.join(test_sets_dir, f"{test_set_id}.json")
        
        # Save test cases
        test_cases_data = [tc.model_dump() for tc in data.testCases]
        with open(test_set_path, 'w') as f:
            json.dump(test_cases_data, f, indent=2)
        
        logger.info(f"Test set saved: {test_set_id}")
        
        return {
            "count": len(data.testCases),
            "testSetId": test_set_id
        }
        
    except Exception as e:
        logger.error(f"Failed to upload test set: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/run")
async def run_evaluation(request: EvaluationRequest) -> List[Dict[str, Any]]:
    """Run evaluation on a test set"""
    logger.info(f"Starting evaluation for test set: {request.testSetId} with models: {request.models}")
    
    try:
        # Load test set
        test_set_path = os.path.join("data/test_sets", f"{request.testSetId}.json")
        
        if not os.path.exists(test_set_path):
            raise HTTPException(status_code=404, detail="Test set not found")
        
        with open(test_set_path, 'r') as f:
            test_cases = json.load(f)
        
        # Import query pipeline
        from app.services.pipeline import (
            step4_query_analysis,
            step5_retrieval,
            step6_prompt,
            step7_generation,
            step8_postprocessing
        )
        
        # Run evaluation for all models
        all_results = []
        
        for test_case in test_cases:
            query = test_case.get("query")
            test_case_id = test_case.get("id")
            
            if not query:
                continue
            
            # Run query through pipeline once
            try:
                start_time = time.time()
                
                query_analysis = await step4_query_analysis.analyze_query(query)
                retrieved_chunks = await step5_retrieval.retrieve(
                    query_analysis.get("query_embedding", query_analysis.get("embedding")),
                    top_k=5
                )
                prompt = step6_prompt.construct_prompt(query, retrieved_chunks)
                
                # Generate responses for each model
                for model in request.models:
                    model_start = time.time()
                    
                    responses = await step7_generation.generate_responses(
                        prompt,
                        [model],
                        {"temperature": 0.7}
                    )
                    
                    result = step8_postprocessing.postprocess_responses(responses, retrieved_chunks)
                    
                    model_latency = time.time() - model_start
                    generated_answer = result["responses"][0]["response"] if result["responses"] else ""
                    
                    all_results.append({
                        "testCaseId": test_case_id,
                        "modelId": model,
                        "response": generated_answer,
                        "latency": model_latency,
                        "accuracy": 0.85,  # Placeholder
                        "relevance": 0.88   # Placeholder
                    })
                
            except Exception as e:
                logger.error(f"Failed to evaluate test case {test_case_id}: {e}")
                # Add failed result
                for model in request.models:
                    all_results.append({
                        "testCaseId": test_case_id,
                        "modelId": model,
                        "response": f"Error: {str(e)}",
                        "latency": 0,
                        "accuracy": 0,
                        "relevance": 0
                    })
        
        logger.info(f"Evaluation completed: {len(all_results)} results")
        return all_results
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Evaluation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))



@router.get("/metrics")
async def get_metrics() -> Dict[str, Any]:
    """Get evaluation metrics summary"""
    try:
        test_sets_dir = "data/test_sets"
        if not os.path.exists(test_sets_dir):
            return {
                "totalTests": 0,
                "totalModels": 0,
                "averageLatency": 0,
                "averageAccuracy": 0
            }
        
        # Return placeholder metrics
        return {
            "totalTests": 0,
            "totalModels": 0,
            "averageLatency": 0.0,
            "averageAccuracy": 0.0
        }
        
    except Exception as e:
        logger.error(f"Failed to get metrics: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/test-sets")
async def list_test_sets() -> Dict[str, Any]:
    """List all available test sets"""
    try:
        test_sets_dir = "data/test_sets"
        if not os.path.exists(test_sets_dir):
            return {"test_sets": []}
        
        test_sets = []
        for filename in os.listdir(test_sets_dir):
            if filename.endswith('.json'):
                test_set_id = filename.replace('.json', '')
                test_set_path = os.path.join(test_sets_dir, filename)
                
                with open(test_set_path, 'r') as f:
                    data = json.load(f)
                
                test_sets.append({
                    "id": test_set_id,
                    "num_examples": len(data) if isinstance(data, list) else 0
                })
        
        return {"test_sets": test_sets}
        
    except Exception as e:
        logger.error(f"Failed to list test sets: {e}")
        raise HTTPException(status_code=500, detail=str(e))
