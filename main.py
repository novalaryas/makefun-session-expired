"""Write the one-line entry to /output/entry.txt.

Reads entry.txt located beside this script and copies its exact bytes
to the output path. No network access; fully deterministic.
"""

from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    # Decode as UTF-8 explicitly so a malformed entry fails loudly,
    # then write the exact original bytes back out.
    contents = source.read_bytes()
    contents.decode("utf-8")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_bytes(contents)
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
