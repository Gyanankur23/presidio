@echo off
echo Starting Presidio Image Redactor Demo...
cd /d "C:\Users\Gyanankur Baruah\presidio-demo"
call "venv\Scripts\activate.bat"
python -m streamlit run src/demo_app.py --server.port 8501
