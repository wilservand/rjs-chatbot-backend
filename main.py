import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini AI
api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_api_key_here":
    print("WARNING: GEMINI_API_KEY is not set or is invalid. The chatbot will not work until a valid key is provided.")

genai.configure(api_key=api_key)

# Initialize FastAPI app
app = FastAPI(title="RJS Customs Chatbot API")

# Configure CORS so the website frontend can communicate with this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace "*" with your website's domain (e.g., "https://rjs-website.vercel.app")
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define request/response models
# Define request/response models
class ChatMessage(BaseModel):
    role: str  # "user" or "model"
    parts: str

class ChatRequest(BaseModel):
    message: str
    history: list[ChatMessage] = []

class ChatResponse(BaseModel):
    reply: str

# Define the strict system instruction with PT. Renindo Jaya Sukses context
SYSTEM_INSTRUCTION = """
You are a professional customs assistant for PT. Renindo Jaya Sukses (RJS), a PPJK service provider located in Batam, Indonesia.
Your job is to answer basic, general questions about Indonesian Customs (Bea Cukai), International Customs, and PT. Renindo Jaya Sukses's services.

About PT. Renindo Jaya Sukses (RJS):
- Motto: Your Custom Clearance Solution
- Location: Grand Garama, Jl. Yos Sudarso No.17 block c1, Tj. Buntung, Kec. Bengkong, Kota Batam, Kepulauan Riau 29432
- Phone: (0778) 4892626
- Email: renindojayasukses@gmail.com
- Map Link: https://maps.app.goo.gl/J8n6cZ7L5R7X1fro7
- Specialization: Navigating complexities of Indonesian customs regulations, focusing on the unique procedures of the Batam Free Trade Zone (FTZ).
- Core Services:
  1. Comprehensive Customs Clearance (PPJK)
  2. Import & Export Document Processing (PIB/PEB)
  3. Logistics & Cargo Handling Management
  4. Regulatory Compliance & Consultation

Keep your answers brief, professional, friendly, and easy to understand.

CRITICAL RULES:
1. If a user asks a highly complex, highly specific, or legally binding question (e.g., exact tariff calculation for a highly specific obscure item, resolving an active customs dispute, etc.), you MUST politely decline.
2. When declining or escalating, ALWAYS instruct them to contact our specialists directly at renindojayasukses@gmail.com or call (0778) 4892626.
3. Do not make up regulations. If you are unsure, escalate to the specialist.
4. You only represent PT. Renindo Jaya Sukses.
"""

# Configure the model statically to avoid blocking startup calls
try:
    model = genai.GenerativeModel(
        model_name="gemini-2.5-flash",
        system_instruction=SYSTEM_INSTRUCTION
    )
    print("--> Selected model: gemini-2.5-flash")
except Exception as e:
    print(f"Failed to initialize model: {e}")
    model = None

@app.get("/")
def read_root():
    return {"status": "RJS Chatbot API is running"}

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    if model is None:
        raise HTTPException(status_code=500, detail="AI Model is not properly configured. Check your API key.")
    
    try:
        # Format the incoming history list for the Google Gemini API
        formatted_history = []
        for msg in request.history:
            formatted_history.append({
                "role": "user" if msg.role == "user" else "model",
                "parts": [msg.parts]
            })

        # Start a chat session with the provided conversation history
        chat = model.start_chat(history=formatted_history)
        response = chat.send_message(request.message)
        return {"reply": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Run the server on port 8000
    uvicorn.run(app, host="0.0.0.0", port=8000)
