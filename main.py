"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: [first name], [your recent change] + [peer company]'s "
    "[metric win]: want the [1-page asset]?\n"
    "Example: Maya, your new Austin depot + Hartley's 18% fewer "
    "empty miles: want the 1-page route checklist?"
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable outside the grader.
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        with open(os.path.join(fallback_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
