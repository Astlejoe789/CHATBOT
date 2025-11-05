# Simple Chatbot (Streamlit)

A lightweight, offline chatbot you can run on your laptop. No API keys required.

## Features

- Clean chat UI using Streamlit
- Intent-based responses loaded from `intents.json`
- Memory of the current session's conversation
- Easy to customize: add your own intents and responses

## Quick Start

1. **Install Python 3.9+** (if not already installed).
2. Open a terminal in this folder.
3. Create a virtual environment (recommended):
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```
4. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the app:
   ```bash
   streamlit run app.py
   ```
6. Your browser will open at `http://localhost:8501`.
   Chat with the bot in the input box at the bottom.

## Customize the Bot

- Add or edit intents in `intents.json`.
- Each intent has:
  - `tag`: a short name
  - `patterns`: example user messages to match
  - `responses`: possible replies

After changes, **save** and **refresh the Streamlit page** to reload.

## Common Issues

- If the page doesn't open, check the terminal for the exact URL and click it.
- If `streamlit` command isn't found, make sure your virtual environment is activated.
- If the bot isn't responding as expected, verify the JSON syntax in `intents.json`.

## Output

![alt text](<Screenshot 2025-11-05 230051.png>)
![alt text](<Screenshot 2025-11-05 230241.png>)
