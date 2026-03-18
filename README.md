# 🧠 Data Warehouse AI: Text-to-SQL RAG Pipeline

An AI-powered web application that allows users to query a relational database using natural language. 

Built with a **Local LLM (Llama 3)**, this application ensures 100% data privacy by executing all Natural Language Processing (NLP) and SQL generation on-premise without relying on external cloud APIs.

## 🚀 Features
- **Conversational RAG Memory:** The AI remembers conversation context, allowing for natural follow-up questions (e.g., "Who bought the keyboard?" -> "When did they sign up?").
- **Zero-Cost Local Inference:** Powered by Ollama running Llama 3 on local GPU hardware.
- **Automated SQL Execution:** Translates plain English into complex MySQL `JOIN` statements, executes them safely, and synthesizes the raw data into human-readable responses.
- **FastAPI Backend:** Lightweight, high-performance RESTful API connecting the AI engine to the frontend.
- **Asynchronous Chat UI:** Clean, modern dark-mode interface built with HTML/CSS/JS.

## 🛠️ Tech Stack
- **AI/NLP:** LangChain, Llama 3 (via Ollama)
- **Backend:** Python, FastAPI, Uvicorn
- **Database:** MySQL (XAMPP), SQLAlchemy, PyMySQL
- **Frontend:** HTML5, CSS3, Vanilla JavaScript

## ⚙️ How It Works
1. **User Input:** A user types a question into the web interface.
2. **Context Retrieval:** LangChain fetches the MySQL database schema and the recent conversation history.
3. **SQL Generation:** The local Llama 3 model writes the exact SQL query required to answer the question.
4. **Execution:** SQLAlchemy runs the generated SQL against the local MySQL database.
5. **Synthesis:** The raw database output is passed back to Llama 3, which translates the data into a polite, conversational sentence.
6. **Delivery:** FastAPI sends the final text back to the frontend chat UI.