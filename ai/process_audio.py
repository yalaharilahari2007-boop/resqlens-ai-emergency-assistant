from ai.ai_filter import is_emergency
from ai.audio_transcription import transcribe_audio
from ai.extraction import extract_incident


def process_audio(
    audio_path: str,
    timestamp: str,
    latitude: float | None = None,
    longitude: float | None = None,
    location_hint: str | None = None,
):
    """
    Process an emergency audio signal.

    Pipeline:
        Audio
          ↓
        Whisper transcription
          ↓
        Emergency filter
          ↓
        Incident DNA extraction

    Structured location/coordinates can be supplied by the
    ingestion layer when available.
    """

    transcript = transcribe_audio(audio_path)

    emergency = is_emergency(transcript)

    if not emergency:
        return {
            "is_emergency": False,
            "transcript": transcript,
            "incident": None,
        }

    incident = extract_incident(
        text=transcript,
        source="audio",
        timestamp=timestamp,
        latitude=latitude,
        longitude=longitude,
        location_hint=location_hint,
    )

    return {
        "is_emergency": True,
        "transcript": transcript,
        "incident": incident.model_dump(),
    }