from __future__ import annotations

import re

MAQAMS = ("Rast", "Bayati", "Hijaz", "Nahawand", "Kurd", "Ajam", "Saba", "Sikah", "Huzam", "Jiharkah", "Suznak")
RHYTHMS = ("Maqsum", "Saidi", "Baladi", "Malfuf", "Samai", "Wahda", "Duyek")
GENRES = ("pop", "rock", "hip-hop", "trap", "r&b", "edm", "jazz", "latin", "cinematic", "orchestral")


def _find_case_insensitive(text: str, values: tuple[str, ...]) -> str | None:
    folded = text.casefold()
    return next((value for value in values if value.casefold() in folded), None)


def make_plan(prompt: str, instrumental: bool = False) -> dict[str, object]:
    """Extract explicit hints only; this is not an NLP model or audio generator."""
    bpm_match = re.search(r"\b(\d{2,3})\s*(?:bpm)?\b", prompt, flags=re.IGNORECASE)
    bpm = int(bpm_match.group(1)) if bpm_match else None
    if bpm is not None and not 30 <= bpm <= 240:
        bpm = None
    return {
        "source": "deterministic_keyword_parser",
        "prompt": prompt,
        "genre": _find_case_insensitive(prompt, GENRES),
        "maqam": _find_case_insensitive(prompt, MAQAMS),
        "rhythm": _find_case_insensitive(prompt, RHYTHMS),
        "bpm": bpm,
        "instrumental": instrumental,
        "unknown_fields": ["key", "mood", "instruments", "vocal_style", "duration", "structure"],
    }
