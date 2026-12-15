from pathlib import Path


# Final: the vending machine deliberates for nine minutes and returns a
# single grape. Write the 113-character excuse as exact bytes, no newline.
entry = b"Sorry I'm late; the vending machine took my card, thought about it for nine minutes, and returned a single grape."
output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(entry)
