# Python to C++ Translator (Gradio App)

This is a Python-based web application built with Gradio that allows you to translate Python code into high-performance C++ code using Groq's API. It also compiles and executes both versions to compare their execution times.

## Prerequisites

1. **Python 3.8+**
2. **C++ Compiler:** `clang++` must be installed and accessible in your system's PATH.
3. **Groq API Key:** You need a Groq API key saved in a `.env` file.

## Installation

Install the required Python packages using pip:

```bash
pip install openai python-dotenv gradio
```

## Setup

Create a `.env` file in the same directory as your script and add your Groq API key:

```env
GROQ_API=your_groq_api_key_here
```

## Running the App

Ensure you have your `main.py` file saved in the directory, then run the script from your terminal:

```bash
python main.py
```
Or if using `uv`:
```bash
uv run python main.py
```

The application will start a local web server (usually at `http://127.0.0.1:7860`). Open that URL in your browser to use the translator.
