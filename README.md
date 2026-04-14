# Nursing College Admission Assistant

An end-to-end AI-powered conversational chatbot designed to streamline the admission queries for a Nursing College. It utilizes an OpenAI LLM pipeline for intelligent interactions, specifically trained to filter candidates based on Biology requirements, share program details (B.Sc Nursing), discuss fee structures (₹70,000 in 3 installments), and handle multi-language fallback.

## 🚀 Features
- **Conversational AI flow**: Structured admission query handling.
- **Multilingual Support**: Can chat in English, Hindi, Hinglish, Punjabi, Tamil, and Telugu.
- **Memory & Context**: Remembers conversation states using MongoDB.
- **Responsive Modern UI**: WhatsApp-style smooth chat interface built with React.js & Tailwind CSS.
- **Typing Animations & Intent Detection**: Smart UX for an intuitive chat experience.

## 📁 Project Structure

```
.
├── backend/            # FastAPI Python backend
│   ├── main.py         # App entry point & APIs
│   ├── database.py     # MongoDB connection setup
│   ├── chatbot.py      # OpenAI LLM integration
│   ├── requirements.txt
│   └── .env.example
├── frontend/           # React.js Vite application
│   ├── src/            # Components and styles
│   ├── package.json
│   └── vite.config.js
└── docs/               # Architecture documents and screenshots
```

## 🛠 Tech Stack
- **Frontend**: React.js, Tailwind CSS v4, Vite, Lucide-React
- **Backend**: FastAPI, Async Python, Uvicorn
- **AI/LLM**: OpenAI GPT (`gpt-3.5-turbo` or equivalent) with System Prompt Engineering
- **Database**: MongoDB (motor asyncio)

## ⚙️ Local Setup Instructions

### 1. Backend Setup
1. Open a terminal and navigate to the `backend` folder:
   ```bash
   cd backend
   ```
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file in the `backend` folder and add your credentials:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   MONGO_URI=mongodb://localhost:27017  # Or your MongoDB Atlas URI
   ```
5. Run the FastAPI server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```
   The backend API will be running at `http://localhost:8000`. It includes auto-generated Swagger docs at `http://localhost:8000/docs`.

### 2. Frontend Setup
1. Open a new terminal and navigate to the `frontend` folder:
   ```bash
   cd frontend
   ```
2. Install frontend dependencies:
   ```bash
   npm install
   ```
3. Run the Vite development server:
   ```bash
   npm run dev
   ```
   The interactive UI will be available at `http://localhost:5173`.

## 🌐 API Endpoints
- `GET /` : Health check/root endpoint.
- `POST /chat` : Accepts a user's `session_id` and `message`, processes it via the LLM pipeline using the structured conversation flow, and returns the response.
- `POST /restart` : Helper logic for clearing session states.

## 🚀 Deployment Instructions

### Backend (Render / Railway)
1. Push the repository to GitHub.
2. In Render/Railway, create a new Web Service and link your repo.
3. Set the Root Directory to `backend`.
4. Build command: `pip install -r requirements.txt`
5. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
6. Add Environment Variables (`GROQ_API_KEY` and `MONGO_URI`).

### Frontend (Vercel)
1. In Vercel, import your GitHub repository.
2. Set the Framework Preset to Vite.
3. Set Root Directory to `frontend`.
4. Add Environment Variable `VITE_API_URL` pointing to your deployed backend URL.
5. Deploy.

### Database (MongoDB Atlas)
1. Create a cluster on MongoDB Atlas.
2. Allow access from anywhere (`0.0.0.0/0`) or specific backend IPs.
3. Copy the Connection String and set it as `MONGO_URI` in the backend environment.
