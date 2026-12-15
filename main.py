from pathlib import Path


# Draft: the vending machine deliberates for nine minutes and returns a
# single grape. Write the excuse as exact bytes, no trailing newline.
entry = b"Sorry I'm late; the vending machine took my card, thought about it for nine minutes, and returned a single grape."
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(entry)
