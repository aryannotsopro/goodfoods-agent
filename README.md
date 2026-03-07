# GoodFoods Reservation System

A complete End-to-End Restaurant Booking AI Agent with function calling and real-time tool orchestration.

## Features
- AI Agent with Function Calling (GPT-4o)
- Multi-step reasoning for search, availability checking, and booking
- FastAPI backend REST API
- Streamlit chat-based UI frontend
- Real-time availability and waitlist management

## Setup Instructions

1. **Clone the repository and enter the directory**
   ```bash
   cd GoodFoods
   ```

2. **Set up the Python Environment**
   Make sure you have Python 3.11+ installed.
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**
   Copy the example environment file and add your OpenAI API Key.
   ```bash
   cp .env.example .env
   # Edit .env and set OPENAI_API_KEY
   ```

4. **Generate Seed Data**
   Run the seed script to populate the `restaurants.json` and `bookings.json` files.
   ```bash
   python backend/data/seed_data.py
   ```

5. **Run the Application Locally**
   
   *Terminal 1 - Backend (FastAPI)*
   ```bash
   uvicorn backend.main:app --reload
   ```
   
   *Terminal 2 - Frontend (Streamlit)*
   ```bash
   streamlit run frontend/app.py
   ```

## Docker Setup (Optional)
If you prefer to run the application using Docker:
```bash
docker-compose up --build
```
