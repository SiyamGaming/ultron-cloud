ULTRON // Cloud HUD & AI Command Center

A lightweight, cloud-ready web dashboard and personal AI assistant inspired by JARVIS & ULTRON, powered by Google Gemini 2.5 Flash and FastAPI. Built to run 24/7 on cloud platforms (Render, Railway, VPS) for instant access from any desktop or mobile browser.

Key Features

• 24/7 Cloud Accessibility: Lightweight FastAPI architecture engineered for zero-downtime cloud deployment.
• Tactical HUD Interface: Responsive, dark-mode terminal UI inspired by cinematic AI command centers.
• Gemini 2.5 Flash Integration: Fast, intelligent, and context-aware responses via the official google-genai SDK.
• Secure Environment Management: API keys are safely loaded via cloud environment variables without hardcoding sensitive credentials.
• Cross-Device Ready: Fully responsive web layout accessible from mobile phones, tablets, and desktops.

Tech Stack

• Backend: Python 3.10+, FastAPI, Uvicorn
• AI Engine: Google Gemini API (google-genai)
• Frontend: HTML5, CSS3 (Custom Tactical HUD), Vanilla JavaScript

Quick Deployment (Render / Railway)

1. Fork or Clone this repository to your GitHub account.
2. Create a new Web Service on Render or Railway connected to this repository.
3. Configure the build and start commands:
	• Build Command: pip install -r requirements.txt
	• Start Command: python cloud_app.py
4. Add the following Environment Variable:
	• GEMINI_API_KEY: Your Google AI Studio API Key (AIza...)
5. Deploy and access your live ULTRON HUD URL.

Local Setup

bash
# Clone the repository
git clone https://github.com/SiyamGaming/ultron-cloud.git
cd ultron-cloud

# Install dependencies
pip install -r requirements.txt

# Set your API key and run
export GEMINI_API_KEY="your_api_key_here"
python cloud_app.py
Use code with caution.
Open http://localhost:8000 in your browser to launch the dashboard.

Disclaimer

This project is an independent open-source AI assistant interface built for educational and personal productivity purposes.
