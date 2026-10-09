from __future__ import annotations

import json

from ai.ai_filter import is_emergency
from ai.extraction import extract_incident
from ai.process_audio import process_audio
from data.loader import load_dataset


def process_signal(signal: dict) -> dict:
    """
    Send one normalized dataset signal through the AI pipeline.

    Text:
        text -> emergency filter -> Incident DNA

    Audio:
        audio -> Whisper -> emergency filter -> Incident DNA
    """

    try:
        source = signal["source"]

        # -------------------------
        # AUDIO SIGNAL
        # -------------------------
        if source == "audio":

            result = process_audio(
                audio_path=signal["audio_path"],
                timestamp=signal["timestamp"] or "unknown",
                latitude=signal["latitude"],
                longitude=signal["longitude"],
                location_hint=signal["location_hint"],
            )

            return {
                "signal_id": signal["signal_id"],
                "source": source,
                "success": True,
                "result": result,
            }

        # -------------------------
        # TEXT SIGNAL
        # -------------------------
        text = signal["text"] or ""

        emergency = is_emergency(text)

        # Ignore non-emergency/noise signals.
        if not emergency:
            return {
                "signal_id": signal["signal_id"],
                "source": source,
                "success": True,
                "result": {
                    "is_emergency": False,
                    "incident": None,
                },
            }

        # Only emergency text reaches Incident DNA extraction.
        incident = extract_incident(
            text=text,
            source=source,
            timestamp=signal["timestamp"] or "unknown",
            latitude=signal["latitude"],
            longitude=signal["longitude"],
            location_hint=signal["location_hint"],
        )

        return {
            "signal_id": signal["signal_id"],
            "source": source,
            "success": True,
            "result": {
                "is_emergency": True,
                "incident": incident.model_dump(),
            },
        }

    except Exception as exc:
        return {
            "signal_id": signal.get("signal_id"),
            "source": signal.get("source"),
            "success": False,
            "error": str(exc),
        }


def process_stage(
    stage_number: int,
    max_signals: int | None = None,
) -> None:
    """
    Process signals from one dataset stage.

    max_signals limits processing during testing.
    """

    processed = 0
    successful = 0
    failed = 0
    emergencies = 0
    noise = 0

    for signal in load_dataset([stage_number]):

        result = process_signal(signal)

        processed += 1

        if result["success"]:
            successful += 1

            if result["result"]["is_emergency"]:
                emergencies += 1
            else:
                noise += 1

        else:
            failed += 1

            print(
                f"\nFAILED SIGNAL: "
                f"{result['signal_id']}"
            )

            print(
                f"ERROR: {result['error']}"
            )

        print(
            json.dumps(
                result,
                ensure_ascii=False,
                indent=2,
            )
        )

        if (
            max_signals is not None
            and processed >= max_signals
        ):
            break

    print("\n========================")
    print("Stage processing summary")
    print("========================")
    print(f"Stage: {stage_number}")
    print(f"Processed: {processed}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"Emergencies: {emergencies}")
    print(f"Noise: {noise}")


if __name__ == "__main__":
    process_stage(
        stage_number=1,
        max_signals=10,
    )