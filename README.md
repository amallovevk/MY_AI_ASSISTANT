# 🤖 OmniAI – Intelligent Personal Assistant

🚀 An AI-powered personal assistant capable of answering questions, automating tasks, and maintaining conversational memory using modern AI technologies.

---

## 🧠 Overview
OmniAI is a smart assistant designed to simulate real-world AI systems like ChatGPT and virtual assistants. It integrates natural language processing with task automation to provide an interactive and intelligent user experience.

---

## ✨ Features

### 🤖 AI Chat
- Conversational AI powered by LLM
- Context-aware responses using memory

### 🧠 Memory System
- Stores previous interactions
- Maintains conversation flow

### ⚙️ Task Automation
- Open Google, YouTube, VS Code
- Extendable for system-level commands

### 🌐 Web Interface
- Simple and interactive UI using Flask
- Real-time communication with backend

---

## 🛠️ Tech Stack

- **Language:** Python  
- **Backend:** Flask  
- **AI Model:** OpenAI / Gemini  
- **Environment:** dotenv  
- **Frontend:** HTML, JavaScript  

---

## 📂 Project Structure


omni_ai/
│
├── app.py
├── assistant/
│ ├── llm.py
│ ├── memory.py
│ ├── tasks.py
│ └── init.py
│
├── templates/
│ └── index.html
│
├── .env
├── requirements.txt
└── README.md


---

## 🚀 Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/omni-ai.git
cd omni-ai
2️⃣ Create virtual environment
python3 -m venv venv
source venv/bin/activate
3️⃣ Install dependencies
pip install -r requirements.txt
4️⃣ Add API Key

Create .env file:

OPENAI_API_KEY=your_api_key_here

OR (for free version):

GEMINI_API_KEY=your_api_key_here
5️⃣ Run the application
python3 app.py
🌐 Open in browser
http://127.0.0.1:5000
📸 Demo Features
Ask general questions
Automate browser tasks
Maintain conversation memory
🔥 Future Enhancements
🎤 Voice assistant (Speech-to-Text & Text-to-Speech)
📄 PDF-based question answering (RAG)
🧠 Long-term memory storage
🌐 Deployment on cloud (Render/AWS)
📱 Mobile app integration
🌍 Real-World Applications
Virtual personal assistant
Customer support automation
Smart productivity tools
AI-powered helpdesk systems
👨‍💻 Author

Amal V K
B.Tech AI & ML Student
