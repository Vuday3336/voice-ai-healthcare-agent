from fastapi import (
    FastAPI,
    UploadFile,
    File,
    WebSocket
)

from fastapi.middleware.cors import (
    CORSMiddleware
)

from fastapi.staticfiles import (
    StaticFiles
)

from pydantic import BaseModel

import time

from agent.agent import (
    process_query
)

from services.language_detector import (
    detect_language
)

from services.stt import (
    transcribe_audio
)

from services.tts import (
    generate_audio
)

from memory.session_memory import (
    save_session,
    get_session
)

from memory.persistent_memory import (

    save_patient_memory,

    get_patient_memory
)

from scheduler.appointment_engine import (

    book_appointment,

    cancel_appointment,

    reschedule_appointment
)

from scheduler.campaign import (
    send_reminders
)

app = FastAPI()


# =========================
# STATIC
# =========================

app.mount(

    "/static",

    StaticFiles(
        directory="static"
    ),

    name="static"
)


# =========================
# CORS
# =========================

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)


class UserRequest(BaseModel):

    text: str


# =========================
# ROOT
# =========================

@app.get("/")

async def root():

    return {

        "message":
        "Healthcare Voice AI Running"
    }


# =========================
# TEXT CHAT
# =========================

@app.post("/chat")

async def chat(req: UserRequest):

    total_start = time.time()

    session_id = "user_1"

    patient_id = "patient_1"

    # SESSION MEMORY

    previous_memory = get_session(
        session_id
    )

    # PERSISTENT MEMORY

    patient_memory = get_patient_memory(
        patient_id
    )

    # LANGUAGE DETECTION

    language = detect_language(
        req.text
    )

    # LLM LATENCY

    llm_start = time.time()

    ai_output = await process_query(
        req.text
    )

    llm_latency = (
        time.time() - llm_start
    ) * 1000

    if "error" in ai_output:

        return ai_output

    save_session(
        session_id,
        ai_output
    )

    intent = ai_output.get(
        "intent"
    )

    doctor = ai_output.get(
        "doctor"
    )

    date = ai_output.get(
        "date"
    )

    appointment_time = ai_output.get(
        "time"
    )

    reasoning_trace = {

        "intent":
        intent,

        "doctor":
        doctor,

        "tool_used": None,

        "decision": None
    }

    # =====================
    # BOOK
    # =====================

    if intent == "book":

        reasoning_trace[
            "tool_used"
        ] = "book_appointment"

        booking = book_appointment(

            "Uday",

            doctor,

            date,

            appointment_time
        )

        reasoning_trace[
            "decision"
        ] = booking["message"]

    # =====================
    # CANCEL
    # =====================

    elif intent == "cancel":

        reasoning_trace[
            "tool_used"
        ] = "cancel_appointment"

        booking = cancel_appointment(

            "Uday",

            doctor
        )

        reasoning_trace[
            "decision"
        ] = booking["message"]

    # =====================
    # RESCHEDULE
    # =====================

    elif intent == "reschedule":

        reasoning_trace[
            "tool_used"
        ] = "reschedule_appointment"

        booking = reschedule_appointment(

            "Uday",

            doctor,

            date,

            appointment_time
        )

        reasoning_trace[
            "decision"
        ] = booking["message"]

    else:

        booking = {

            "success": False,

            "message":
            "Unsupported intent"
        }

    # SAVE PERSISTENT MEMORY

    save_patient_memory(

        patient_id,

        {

            "preferred_language":
            language,

            "last_doctor":
            doctor,

            "last_intent":
            intent
        }
    )

    total_latency = (
        time.time() - total_start
    ) * 1000

    return {

        "language":
        language,

        "session_memory":
        previous_memory,

        "persistent_memory":
        patient_memory,

        "reasoning_trace":
        reasoning_trace,

        "booking":
        booking,

        "latency_breakdown_ms": {

            "llm_latency":
            llm_latency,

            "total_latency":
            total_latency
        }
    }


# =========================
# VOICE CHAT
# =========================

@app.post("/voice-chat")

async def voice_chat(

    audio: UploadFile = File(...)
):

    try:

        stt_start = time.time()

        audio_path = (
            f"temp_{audio.filename}"
        )

        with open(
            audio_path,
            "wb"
        ) as f:

            f.write(
                await audio.read()
            )

        # =====================
        # STT
        # =====================

        text = transcribe_audio(
            audio_path
        )

        stt_latency = (
            time.time() - stt_start
        ) * 1000

        # =====================
        # AI
        # =====================

        ai_response = await chat(

            UserRequest(text=text)
        )

        response_text = (

            ai_response["booking"]
            ["message"]
        )

        # =====================
        # TTS
        # =====================

        detected_language = detect_language(
            text
        )

        language_map = {

            "English":"en",

            "Hindi":"hi",

            "Tamil":"ta"
        }

        tts_start = time.time()

        audio_filename = generate_audio(

            response_text,

            language_map.get(
                detected_language,
                "en"
            )
        )

        tts_latency = (
            time.time() - tts_start
        ) * 1000

        audio_url = (

            f"http://127.0.0.1:8000/"
            f"static/audio/{audio_filename}"
        )

        return {

            "success": True,

            "transcribed_text":
            str(text),

            "response_text":
            str(response_text),

            "audio_url":
            str(audio_url),

            "language":
            detected_language,

            "latency": {

                "stt_ms":
                round(stt_latency,2),

                "tts_ms":
                round(tts_latency,2)
            },

            "booking":
            ai_response["booking"],

            "reasoning_trace":
            ai_response[
                "reasoning_trace"
            ]
        }

    except Exception as e:

        return {

            "success": False,

            "error": str(e)
        }


# =========================
# REMINDERS
# =========================

@app.get("/send-reminders")

async def reminders():

    return {

        "campaign_results":
        send_reminders()
    }


# =========================
# WEBSOCKET
# =========================

@app.websocket("/ws")

async def websocket_endpoint(
    websocket: WebSocket
):

    await websocket.accept()

    while True:

        data = await websocket.receive_text()

        await websocket.send_text(

            f"AI received: {data}"
        )