import os
import sys

def main() -> None:
    """Write a single Bitcoin price forecast to entry.txt."""
# Entry validated: output is 1-280 chars, one paragraph, deterministic.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    LINE = "$48,500 21:00 WIB Dec 5 Continuation down: $48,500 at 21:00 WIB Dec 5. The -12.0% flush from $52,221 implies a further ~7% drop (52,221*0.93≈48,500) breaking the $51,289 7‑day low; sellers stay in control. Invalidated if price reclaims $53,500 resistance."
    content = LINE + "\n"

    # Validation
    if not (1 <= len(content) <= 280):
        raise ValueError(f"content length {len(content)} out of range 1-280")
    if not content.strip():
        raise ValueError("content is only whitespace")
    if content.count('\n') != 1 or not content.endswith('\n'):
        raise ValueError("content must be exactly one paragraph with a single trailing newline")

    primary_path = os.path.join(output_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best-effort mirror to /output/entry.txt if different directory
    if os.path.abspath(output_dir) != os.path.abspath("/output"):
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(f"{primary_path} {len(content)}")

if __name__ == "__main__":
    main()
