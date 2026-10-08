from ai.audio_transcription import transcribe_audio
from ai.ai_filter import is_emergency
from ai.extraction import extract_incident


def process_audio(audio_path: str, timestamp: str):
    """
    Process an emergency audio call from transcription
    through emergency filtering and Incident DNA extraction.
    """

    transcript = transcribe_audio(audio_path)

    if not is_emergency(transcript):
        return {
            "is_emergency": False,
            "transcript": transcript,
            "incident": None,
        }

    incident = extract_incident(
        text=transcript,
        source="audio",
        timestamp=timestamp,
    )

    return {
        "is_emergency": True,
        "transcript": transcript,
        "incident": incident.model_dump(),
    }