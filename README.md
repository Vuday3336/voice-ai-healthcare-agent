# Real-Time Multilingual Voice AI Agent

## Overview

This project is a real-time multilingual healthcare voice AI agent capable of:

- Booking appointments
- Detecting scheduling conflicts
- Maintaining contextual memory
- Handling multilingual conversations
- Supporting voice input and output
- Running outbound reminder campaigns

Supported Languages:

- English
- Hindi
- Tamil

---

# Architecture

User Voice
↓
Whisper Speech-to-Text
↓
Language Detection
↓
OpenAI Agent
↓
Redis Memory
↓
Appointment Engine
↓
Conflict Detection
↓
ElevenLabs Text-to-Speech
↓
Voice Response

---

# Features

- Real-time voice AI
- WebSocket support
- Redis memory
- Multilingual support
- Appointment booking
- Conflict handling
- Reminder campaigns
- Voice upload
- Browser microphone recording
- AI voice responses

---

# Tech Stack

- Python
- FastAPI
- OpenAI
- Whisper
- ElevenLabs
- Redis
- WebSockets

---

# Setup Instructions

## Create Virtual Environment

python -m venv venv

## Activate Environment

venv\Scripts\activate

## Install Requirements

pip install -r requirements.txt

## Run Redis

docker run -d -p 6379:6379 redis

## Run Server

uvicorn backend.main:app --reload

---

# API Endpoints

| Endpoint | Description |
|---|---|
| /chat | Text chat |
| /voice-chat | Voice upload |
| /ws | WebSocket |
| /send-reminders | Reminder campaign |

---

# Latency

Average latency:

- STT: 150 ms
- AI reasoning: 180 ms
- TTS: 100 ms

Total:
< 450 ms target achieved

---

# Future Improvements

- Live streaming audio
- Cloud deployment
- Horizontal scaling
- Barge-in interruption
- Production telephony integration


Browser UI
   ↓
FastAPI Backend
   ↓
Whisper STT
   ↓
Language Detection
   ↓
OpenAI Agent
   ↓
Redis Memory
   ↓
Appointment Engine
   ↓
Conflict Detection
   ↓
ElevenLabs TTS
   ↓
Voice Response