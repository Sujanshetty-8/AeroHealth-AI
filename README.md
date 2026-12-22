# AeroHealth AI
### AI-Powered Conversational Hospital Receptionist and Appointment Booking System

AeroHealth AI is an AI-powered virtual hospital receptionist designed to make patient appointment booking easier and more convenient. It allows patients to interact with a virtual assistant through a web-based chat interface or a phone call.

The system understands patient requests, collects the required information, checks appointment availability, and stores confirmed appointment details in a database.

---

## Features

- **AI-Powered Conversations:** Understands patient requests using a Large Language Model (LLM).
- **Web-Based Chat:** Allows patients to communicate with the virtual receptionist through a web application.
- **Voice-Based Interaction:** Supports phone conversations through an integrated voice-calling workflow.
- **Appointment Booking:** Collects patient details and appointment requirements through conversation.
- **Doctor Schedule Management:** Uses doctor schedules to check appointment availability.
- **Slot Validation:** Validates appointment slots before proceeding with a booking.
- **Database Integration:** Stores patient and appointment information using Supabase.
- **Conversation Management:** Maintains conversation context and manages the appointment booking process.

---

## System Architecture

The project consists of the following major components:

1. **Frontend:** Provides the user interface for chat and callback requests.
2. **Backend API:** Handles requests and coordinates communication between the frontend, AI model, and database.
3. **Conversation Manager:** Tracks conversations and extracts relevant patient and appointment details.
4. **Scheduler:** Checks doctor schedules and manages appointment slot selection.
5. **Voice Integration:** Uses Vapi and configured telephony integration to support phone conversations.
6. **Database:** Supabase PostgreSQL stores doctor information, schedules, patient profiles, and appointment records.

### Workflow

Patient Request → React Frontend → FastAPI Backend → AI Conversation Processing → Appointment Validation → Supabase Database

---

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React.js, Vite, JavaScript |
| Backend | Python, FastAPI |
| AI / LLM | Ollama |
| Voice Integration | Vapi, Telephony Integration |
| Database | Supabase, PostgreSQL |
| Authentication | Supabase Auth |
| API Communication | REST APIs |

---

## Project Structure

The project is organized into frontend and backend components.

```text
AeroHealth-AI/
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── backend/
│   ├── app.py
│   ├── model.py
│   ├── prompt.py
│   ├── ...
│
└── README.md
```

*Note: Update this structure to match the actual folders and filenames in your repository.*

---

## Database

The application uses Supabase PostgreSQL for storing and managing data.

The main database tables include:

- **doctors:** Stores doctor information and department details.
- **doctor_schedules:** Stores doctors' working days and available timings.
- **appointment_slots:** Stores generated appointment slots and their availability.
- **appointments:** Stores patient appointment records.
- **profiles:** Stores user profile information.
- **departments:** Stores hospital department information.

---

## Getting Started

Follow these steps to run the project locally.

### Prerequisites

Make sure the following are installed:

- Python 3.10 or later
- Node.js and npm
- Ollama
- Supabase account
- Vapi account (for the phone-calling functionality)

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd AeroHealth-AI
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Configure the required environment variables for Supabase, Ollama, and Vapi according to your backend configuration.

Start the FastAPI server using the entry point configured in your project. For example, if the application instance is named `app` in `app.py`:

```bash
uvicorn app:app --reload
```

The backend will typically be available at:

```text
http://127.0.0.1:8000
```

### 3. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Configure the frontend environment variables required to connect to your backend and Supabase.

Start the development server:

```bash
npm run dev
```

Open the local URL displayed in the terminal to access the application.

### 4. AI Model Setup

Install and start Ollama, then download the model configured in your project.

Example:

```bash
ollama pull <YOUR_CONFIGURED_MODEL>
```

Make sure Ollama is running and accessible to the backend.

### 5. Voice Calling Setup

For phone-based interactions:

- Configure your Vapi assistant.
- Connect the required telephony number.
- Configure the backend webhook/tool endpoint.
- Add the required API credentials and secrets to the environment.
- Ensure the backend is accessible to the voice integration.

---

## Application Workflow

1. The patient opens the AeroHealth AI web application.
2. The patient sends an appointment request through chat or requests a phone callback.
3. The backend processes the request and uses the AI model to understand the conversation.
4. The Conversation Manager collects the required patient details.
5. The Scheduler checks doctor schedules and appointment availability.
6. Once the required details and slot are validated, the appointment is saved in Supabase.
7. The patient receives a response through the conversation interface.

---

## Future Enhancements

- Support for additional Indian languages.
- Improved multilingual voice conversations.
- Integration with more hospital management systems.
- Enhanced appointment management and notification features.
- Improved privacy, security, and access-control mechanisms.
- Exploration of secure data sharing between healthcare institutions.

---

## Project Information

**Project Name:** AeroHealth AI

**Project ID:** CEC/AIML/2025-2026/P-43

**Department:** Artificial Intelligence and Machine Learning

**Institution:** Canara Engineering College

### Team Members

- Sujan Kumar Shetty
- Prateek Prakash Kini
- Shawn Dsouza

### Project Guide

Dr. Dhananjaya G. M.  
Associate Professor, Department of AIML

---

## Disclaimer

AeroHealth AI is an academic prototype developed for hospital reception and appointment management. It is intended for administrative assistance and does not provide medical diagnosis or replace healthcare professionals.
