"""Offline Kannada neural speech synthesis with Piper."""

import re
import wave
from functools import cache
from io import BytesIO
from pathlib import Path
from threading import Lock

_MODEL = Path(__file__).resolve().parents[1] / "models/piper/kn_IN-google-medium.onnx"
_lock = Lock()

_DOCTOR = re.compile(
    r"(?<!\w)(?:dr|ಡಾ)(?:[ \t]*\.[ \t]*|[ \t]+)(?=[a-z\u0C80-\u0CFF])", re.I
)
_TIME = re.compile(
    r"(?<![\w:])(\d{1,2})(?::(\d{2}))?\s*([ap])\.?\s*m(?![a-z0-9])", re.I
)
_HOURS = (
    "", "ಒಂದು", "ಎರಡು", "ಮೂರು", "ನಾಲ್ಕು", "ಐದು", "ಆರು",
    "ಏಳು", "ಎಂಟು", "ಒಂಬತ್ತು", "ಹತ್ತು", "ಹನ್ನೊಂದು", "ಹನ್ನೆರಡು",
)
_MINUTES = {0: "", 15: "ಹದಿನೈದು", 30: "ಮೂವತ್ತು", 45: "ನಲವತ್ತೈದು"}


def _spoken_time(match: re.Match) -> str:
    hour, minute, period = match.groups()
    hour, minute = int(hour), int(minute or 0)
    if not 1 <= hour <= 12 or minute > 59:
        return match.group()

    # Piper reads standalone numbers in Kannada, but spells out leading zeroes.
    suffix = "ಏ ಎಂ" if period.lower() == "a" else "ಪೀ ಎಂ"
    parts = (_HOURS[hour], _MINUTES.get(minute, str(minute)), suffix)
    return " ".join(part for part in parts if part)


def kannada_speech_text(text: str) -> str:
    """Expand titles and appointment times only in the copy sent to Piper."""
    return _TIME.sub(_spoken_time, _DOCTOR.sub("ಡಾಕ್ಟರ್ ", text))


@cache
def _kannada_voice():
    from piper_tts import PiperVoice, SynthesisConfig

    voice = PiperVoice.load(_MODEL)
    config = SynthesisConfig(speaker_id=5, length_scale=1.04, sentence_silence=0.2)
    return voice, config


def kannada_wav(text: str) -> bytes:
    output = BytesIO()
    # Share one CPU model across requests and keep each reply in its own buffer.
    with _lock:
        voice, config = _kannada_voice()
        with wave.open(output, "wb") as wav:
            voice.synthesize_wav(kannada_speech_text(text), wav, syn_config=config)
            if not wav.getnframes():
                raise RuntimeError("Piper returned no Kannada audio")

    return output.getvalue()
