#!/bin/bash

echo "🚀 Starting Food AI App..."

# move to project root (optional)
cd "$(dirname "$0")"

# create venv if not exists
if [ ! -d "venv" ]; then
  echo "📦 Creating virtual environment..."
  python3 -m venv venv
fi

# activate venv
echo "✅ Activating virtual environment..."
source venv/bin/activate

# install requirements
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# run backend
echo "🔥 Running FastAPI server..."
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
