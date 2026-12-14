"""Write the reusable product-photo prompt formula entry to entry.txt."""

import hashlib
import os
from pathlib import Path

LENGTH_LIMITS = (1, 780)

TEMPLATE = (
    "[PRODUCT] in [COLOUR + FINISH], studio e-commerce photo. "
    "Lighting: one large softbox 45 degrees above left, white bounce card right, "
    "thin rim light behind to lift the edge. "
    "Background: seamless light-grey sweep, soft contact shadow, matte acrylic riser. "
    "Camera: three-quarter front view at product height. "
    "Lens: 100mm macro, f/11, focus-stacked, no perspective distortion. "
    "Style: clean catalogue realism, true-to-life colour, crisp edges, 1:1 crop."
)

EXAMPLE = "Example: brushed-steel oil pourer, satin finish."


def build_formula() -> str:
    """Join TEMPLATE and EXAMPLE and validate the character-length gate."""
    text = f"{TEMPLATE}\n{EXAMPLE}"
    if not (LENGTH_LIMITS[0] <= len(text) <= LENGTH_LIMITS[1]):
        raise SystemExit(
            f"Entry length {len(text)} is outside the allowed {LENGTH_LIMITS[0]}..{LENGTH_LIMITS[1]} character range."
        )
    if not text.strip():
        raise SystemExit("Entry text must not be only whitespace.")
    return text


def write_entry(out_dir: str) -> Path:
    """Write the validated formula byte-for-byte as UTF-8 to <out_dir>/entry.txt."""
    text = build_formula()
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_bytes(text.encode("utf-8"))
    return entry_path


def main() -> None:
    """Resolve the output directory, write entry.txt, and optionally log stats."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    entry_path = write_entry(out_dir)
    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        payload = entry_path.read_bytes()
        chars = len(payload.decode("utf-8"))
        digest = hashlib.sha256(payload).hexdigest()
        print(f"chars={chars} sha256={digest}")


if __name__ == "__main__":
    main()
