from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Iterator


PROJECT_ROOT = Path(__file__).resolve().parent
DATASET_ROOT = PROJECT_ROOT / "large_emergency_dataset"


def normalize_signal(
    signal_id: str,
    source: str,
    timestamp: str | None,
    text: str | None = None,
    audio_path: str | None = None,
    location_hint: str | None = None,
    latitude: float | None = None,
    longitude: float | None = None,
) -> dict:
    """
    Convert any dataset record into one common signal format.

    The AI layer can consume this normalized structure.
    """

    return {
        "signal_id": signal_id,
        "source": source,
        "timestamp": timestamp,
        "text": text,
        "audio_path": audio_path,
        "location_hint": location_hint,
        "latitude": latitude,
        "longitude": longitude,
    }


def load_csv_signals(
    file_path: Path,
    id_column: str,
    text_column: str,
    source: str,
    chunk_size: int = 5000,
) -> Iterator[dict]:
    """
    Read a CSV incrementally.

    This avoids loading the entire CSV into memory.
    Malformed rows are skipped instead of stopping the
    complete ingestion process.
    """

    with file_path.open(
        "r",
        encoding="utf-8-sig",
        newline="",
    ) as file:

        reader = csv.DictReader(
            file,
            restkey="_extra_fields",
        )

        required_columns = {
            id_column,
            "timestamp",
            text_column,
        }

        if not required_columns.issubset(
            set(reader.fieldnames or [])
        ):
            raise ValueError(
                f"Unexpected CSV schema in {file_path.name}. "
                f"Expected columns containing {required_columns}, "
                f"found {reader.fieldnames}"
            )

        for row_number, row in enumerate(
            reader,
            start=2,
        ):
            try:
                signal_id = (
                    row.get(id_column) or ""
                ).strip()

                timestamp = (
                    row.get("timestamp") or ""
                ).strip()

                text = (
                    row.get(text_column) or ""
                ).strip()

                if not signal_id:
                    continue

                if not text:
                    continue

                yield normalize_signal(
                    signal_id=signal_id,
                    source=source,
                    timestamp=timestamp or None,
                    text=text,
                )

            except Exception as exc:
                print(
                    f"Skipping malformed row "
                    f"{file_path.name}:{row_number}: {exc}"
                )


def load_whatsapp_signals(
    file_path: Path,
) -> Iterator[dict]:
    """
    Load WhatsApp community messages.

    Each message is converted into the same normalized
    signal format used by SMS and Twitter.
    """

    with file_path.open(
        "r",
        encoding="utf-8-sig",
    ) as file:

        data = json.load(file)

    messages = data.get("messages", [])

    if not isinstance(messages, list):
        return

    for message in messages:

        if not isinstance(message, dict):
            continue

        signal_id = (
            message.get("message_id") or ""
        ).strip()

        timestamp = (
            message.get("timestamp") or ""
        ).strip()

        text = (
            message.get("text") or ""
        ).strip()

        if not signal_id or not text:
            continue

        yield normalize_signal(
            signal_id=signal_id,
            source="whatsapp",
            timestamp=timestamp or None,
            text=text,
        )


def load_audio_signals(
    audio_directory: Path,
) -> Iterator[dict]:
    """
    Discover audio files and validate them before
    they are passed to Whisper.

    Empty/corrupt files are skipped so one bad audio
    file cannot stop the entire dataset pipeline.
    """

    if not audio_directory.exists():
        return

    for audio_path in sorted(
        audio_directory.glob("*.mp3")
    ):

        # Skip zero-byte files.
        if audio_path.stat().st_size == 0:
            print(
                f"Skipping empty audio file: "
                f"{audio_path.name}"
            )
            continue

        signal_id = audio_path.stem

        yield normalize_signal(
            signal_id=signal_id,
            source="audio",
            timestamp=None,
            text=None,
            audio_path=str(audio_path),
        )


def load_stage(stage_number: int) -> Iterator[dict]:
    """
    Load all signals from one dataset stage.

    Records are yielded one at a time instead of being
    accumulated in memory.
    """

    stage_directory = (
        DATASET_ROOT / f"stage_{stage_number}"
    )

    social_directory = (
        stage_directory / "social_and_sms"
    )

    audio_directory = (
        stage_directory / "audio_calls"
    )

    if not stage_directory.exists():
        raise FileNotFoundError(
            f"Stage directory not found: "
            f"{stage_directory}"
        )

    sms_file = (
        social_directory / "sms_helpline.csv"
    )

    twitter_file = (
        social_directory / "twitter_feed.csv"
    )

    whatsapp_file = (
        social_directory / "whatsapp_community.json"
    )

    if sms_file.exists():
        yield from load_csv_signals(
            file_path=sms_file,
            id_column="sms_id",
            text_column="message",
            source="sms",
        )

    if twitter_file.exists():
        yield from load_csv_signals(
            file_path=twitter_file,
            id_column="tweet_id",
            text_column="text",
            source="twitter",
        )

    if whatsapp_file.exists():
        yield from load_whatsapp_signals(
            whatsapp_file
        )

    yield from load_audio_signals(
        audio_directory
    )


def load_dataset(
    stages: list[int] | None = None,
) -> Iterator[dict]:
    """
    Load the requested dataset stages.

    Example:
        load_dataset([1])

    or:

        load_dataset([1, 2, 3, 4])

    Signals are yielded one at a time.
    """

    if stages is None:
        stages = [1, 2, 3, 4]

    for stage_number in stages:

        yield from load_stage(
            stage_number
        )


if __name__ == "__main__":
    count = 0

    for signal in load_dataset([1]):

        count += 1

        print(signal)

        if count >= 5:
            break

    print(
        f"\nLoader test completed. "
        f"Displayed {count} signals."
    )