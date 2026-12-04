from __future__ import annotations

import math
import wave
from pathlib import Path


class AudioValidationError(ValueError):
    pass


def analyze_pcm_wav(path: str | Path) -> dict[str, float | int | str | bool | None]:
    """Analyze uncompressed PCM WAV samples using the Python standard library."""
    try:
        with wave.open(str(path), "rb") as wav:
            channels, width, rate, frames = wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes()
            if wav.getcomptype() != "NONE" or width not in (1, 2, 3, 4) or rate <= 0 or channels <= 0:
                raise AudioValidationError("Unsupported WAV encoding or audio format")
            raw = wav.readframes(frames)
    except (wave.Error, OSError) as exc:
        raise AudioValidationError("Unreadable or invalid WAV file") from exc
    if not raw or frames == 0:
        raise AudioValidationError("WAV file contains no audio frames")

    # Convert interleaved integer PCM samples to normalized magnitudes.
    values: list[float] = []
    if width == 1:
        values = [(sample - 128) / 128.0 for sample in raw]
    else:
        for offset in range(0, len(raw), width):
            chunk = raw[offset:offset + width]
            if len(chunk) != width:
                continue
            integer = int.from_bytes(chunk, "little", signed=True)
            values.append(integer / float(1 << (8 * width - 1)))
    if not values:
        raise AudioValidationError("WAV file contains no decodable samples")
    peak = max(abs(value) for value in values)
    rms = math.sqrt(sum(value * value for value in values) / len(values))
    return {
        "duration_seconds": frames / rate,
        "sample_rate_hz": rate,
        "channels": channels,
        "bit_depth": width * 8,
        "peak": peak,
        "rms": rms,
        "clipping_detected": peak >= 0.999,
        "lufs": None,
        "true_peak": None,
    }
