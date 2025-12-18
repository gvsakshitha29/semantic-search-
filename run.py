import subprocess
import sys
import os

def run_fastapi():
    """Start FastAPI backend with Uvicorn."""
    return subprocess.Popen([sys.executable, "-m", "uvicorn", "app.api:app", "--reload"])

def run_streamlit():
    """Start Streamlit UI."""
    return subprocess.Popen([sys.executable, "-m", "streamlit", "run", "app/ui.py"])

if __name__ == "__main__":
    print("🚀 Launching Semantic Search System...")

    # Start API
    fastapi_proc = run_fastapi()
    print("✅ FastAPI server running at http://127.0.0.1:8000")

    # Start Streamlit UI
    streamlit_proc = run_streamlit()
    print("✅ Streamlit UI running at http://localhost:8501")

    try:
        # Keep main process alive while subprocesses run
        fastapi_proc.wait()
        streamlit_proc.wait()
    except KeyboardInterrupt:
        print("\n🛑 Stopping services...")
        fastapi_proc.terminate()
        streamlit_proc.terminate()