import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    import uvicorn
    
    # Try full version first, fallback to minimal
    try:
        from app.main import app
        print("="*60)
        print("Starting RAG Multimodal Backend Server (FULL)")
        print("Server will be available at: http://localhost:8000")
        print("API Documentation: http://localhost:8000/docs")
        print("="*60)
    except Exception as e:
        print(f"Warning: Could not load full version: {e}")
        print("Loading minimal version...")
        from app.main_minimal import app
        print("="*60)
        print("Starting RAG Multimodal Backend Server (Minimal)")
        print("Server will be available at: http://localhost:8000")
        print("API Documentation: http://localhost:8000/docs")
        print("="*60)
    
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
