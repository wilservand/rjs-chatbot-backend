# RJS Customs AI Chatbot Backend

A lightweight, stateless Python backend API serving a Google Gemini-powered chatbot assistant for **PT. Renindo Jaya Sukses** (RJS), a customs clearance (PPJK) specialist in Batam, Indonesia.

This API acts as a secure proxy between the RJS website frontend and the Google Gemini API, handling context injection and keeping the local system prompts private.

---

## ⚙️ Key Technical Features

- **Stateless Execution:** Does not persist conversation state on the server. The request payload accepts the user's `history` context, keeping resources light and allowing concurrent, isolated visitor sessions without logs overlapping.
- **Model Upgraded:** Integrates `gemini-2.5-flash` for fast responses and rich instruction adherence.
- **Context Injection:** Injects RJS-specific business background (Batam Free Trade Zone specialization, office location, email, and phone contact channels).
- **Escalation Logic:** Strict rules prevent the AI from fabricating calculations. For complex tariff requests or active legal disputes, it politely redirects the user to official RJS specialist channels.
- **Fast Startup:** Avoids synchronous API model lookups on startup, preventing server timeout hangs in serverless environments (e.g., Render, Railway, Cloud Run).

---

## 🛠️ Technology Stack

- **Framework:** FastAPI
- **Web Server:** Uvicorn
- **AI Integration:** Google Generative AI SDK (`google-generativeai`)
- **Validation:** Pydantic
- **Environment Management:** python-dotenv

---

## 💻 Local Setup & Running

1. **Navigate to the directory:**
   ```bash
   cd rjs-chatbot-backend
   ```

2. **Create a Python Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup Environment Variables:**
   Create a `.env` file in the root directory:
   ```env
   GEMINI_API_KEY=your_actual_google_gemini_api_key
   ```

5. **Start the API Server:**
   ```bash
   python main.py
   ```
   The API will run locally at: `http://localhost:8000`

---

## ☁️ Deployment (e.g., Render)

When deploying to a Platform-as-a-Service like **Render**:
1. Connect your repository to Render.
2. Choose **Web Service** (Python runtime).
3. Set the configuration details:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. Add the environment variable `GEMINI_API_KEY` under the **Environment** tab.
