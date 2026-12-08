# Advertisement Prominence Analysis

## Project Objective

Build a system that analyzes advertisement prominence in video content by:
- Accepting one video file
- Analyzing exactly one advertised product
- Extracting video frames at 1 frame per second
- Detecting the target product in each frame using a cloud GPU model
- Calculating product bounding-box screen area
- Calculating product appearance rate and average screen area
- Generating a final prominence score and JSON report

## V1 Scope

This version implements the **project foundation only**. The following are **NOT** implemented in V1:
- Video frame extraction
- AI-based product detection
- Cloud GPU integration
- Prominence scoring algorithms

V1 provides only the project structure, virtual environment, dependencies, and configuration scaffolding.

## Technology Stack

- **Language**: Python 3.12
- **Dependencies**: requests, pydantic, python-dotenv, pytest
- **AI Inference**: Free cloud GPU environment (not local)
- **OS**: Windows (Git Bash)
- **No Docker, databases, or frontend frameworks**

## Project Directory Structure

```
advertisement-prominence/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── config/
│
├── data/
│   ├── input/
│   ├── frames/
│   └── results/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── video/
│   │   ├── __init__.py
│   │   └── frame_extractor.py
│   │
│   ├── detection/
│   │   ├── __init__.py
│   │   └── detector_client.py
│   │
│   ├── scoring/
│   │   ├── __init__.py
│   │   └── aggregator.py
│   │
│   └── schemas/
│       ├── __init__.py
│       └── frame_result.py
│
└── tests/
    └── test_scoring.py
```

## Local Development Setup

### 1. Prerequisites
- Python 3.12.x
- Git

### 2. Create and Activate Virtual Environment

```bash
# From the project root directory
python -m venv .venv
source .venv/Scripts/activate
```

### 3. Install Dependencies

```bash
.venv/Scripts/python -m pip install --upgrade pip
.venv/Scripts/python -m pip install -r requirements.txt
```

### 4. Verify Installation

```bash
.venv/Scripts/python -c "import requests; import pydantic; import dotenv; import pytest; print('All imports successful')"
```

### 5. Run Tests

```bash
.venv/Scripts/python -m pytest
```

## Virtual Environment Activation

### Git Bash / Linux / macOS
```bash
source .venv/Scripts/activate
```

### PowerShell
```powershell
.venv\Scripts\Activate.ps1
```

### Command Prompt (cmd.exe)
```cmd
.venv\Scripts\activate.bat
```

## Important Notes

- **AI inference will run on a free cloud GPU environment**, not the local computer.
- Cloud GPU integration has **NOT** been implemented yet — this is a future task.
- Never commit API keys, credentials, videos, extracted frames, or generated result files.
- Data directories (`data/input`, `data/frames`, `data/results`) are kept in Git via `.gitkeep` files but their contents are ignored.

## Current Implementation Status

| Component | Status |
|-----------|--------|
| Project structure | ✅ Created |
| Virtual environment | ✅ Created |
| Dependencies | ✅ Installed (requests, pydantic, python-dotenv, pytest) |
| Git repository | ✅ Initialized |
| .gitignore | ✅ Configured |
| README.md | ✅ Created |
| Video frame extraction | ❌ Not started |
| Product detection | ❌ Not started |
| Cloud GPU client | ❌ Not started |
| Scoring aggregation | ❌ Not started |
| Schema definitions | ❌ Not started |
| Tests | ❌ Only test_scoring.py exists (empty) |