from langchain_community.utilities import SQLDatabase
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_community.tools import QuerySQLDatabaseTool
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

# --- Database & AI Setup ---
db_uri = "mysql+pymysql://root:@localhost/ecommerce_rag"
db = SQLDatabase.from_uri(db_uri)
llm = Ollama(model="llama3")

# --- Global Memory Store ---
chat_history = []

# --- 1. SQL Generation Prompt (Now with memory) ---
sql_prompt = PromptTemplate.from_template(
    """
    You are an expert MySQL data analyst. 
    Write a valid MySQL query to answer the user's latest question.
    Use the Conversation History if the user says things like "what about the other one" or "how much did that cost".
    Return ONLY the raw SQL query. Do not include markdown formatting.

    Schema:
    {schema}
    
    Conversation History:
    {history}

    Latest Question: {question}
    SQL Query:
    """
)

# --- 2. Synthesis Prompt (Now with memory) ---
synthesis_prompt = PromptTemplate.from_template(
    """
    You are a helpful data assistant. 
    Given the user's latest question, the conversation history, and the raw database result, write a natural, conversational answer.
    Do not mention the SQL query or the database structure. Just answer the question.
    
    Conversation History:
    {history}
    
    Question: {question}
    Raw Database Result: {result}
    
    Conversational Answer:
    """
)

def ask_database(user_question):
    global chat_history
    
    # Format the last 3 messages into a readable string for the AI
    history_str = "\n".join([f"User: {q}\nAI: {a}" for q, a in chat_history[-3:]])
    
    schema = db.get_table_info()
    
    # 1. Generate SQL
    sql_query_chain = sql_prompt | llm
    generated_sql = sql_query_chain.invoke({
        "schema": schema, 
        "history": history_str, 
        "question": user_question
    })
    clean_sql = generated_sql.replace("```sql", "").replace("```", "").strip()
    
    # 2. Execute SQL
    execute_query_tool = QuerySQLDatabaseTool(db=db)
    try:
        raw_result = execute_query_tool.invoke(clean_sql)
        
        # 3. Synthesize Answer
        synthesis_chain = synthesis_prompt | llm
        final_answer = synthesis_chain.invoke({
            "history": history_str,
            "question": user_question, 
            "result": raw_result
        })
        
        # Save to memory!
        chat_history.append((user_question, final_answer))
        
        return final_answer
    except Exception as e:
        return f"Database Error: {e}"

# --- FastAPI Web Server Setup ---
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserRequest(BaseModel):
    question: str

@app.post("/ask")
def ask_ai(request: UserRequest):
    result = ask_database(request.question)
    return {"answer": result}

@app.post("/clear")
def clear_memory():
    global chat_history
    chat_history = []
    return {"status": "Memory cleared!"}

if __name__ == "__main__":
    print("Starting AI Server with Memory on port 8000...")
    uvicorn.run(app, host="127.0.0.1", port=8000)