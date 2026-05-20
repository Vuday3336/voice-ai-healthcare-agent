from gtts import gTTS

import uuid
import os


AUDIO_DIR = "static/audio"


def generate_audio(

    text,

    language="en"
):

    # Create folder if not exists

    os.makedirs(
        AUDIO_DIR,
        exist_ok=True
    )

    filename = (
        f"{uuid.uuid4()}.mp3"
    )

    filepath = os.path.join(
        AUDIO_DIR,
        filename
    )

    tts = gTTS(

        text=text,

        lang=language
    )

    tts.save(filepath)

    return filename