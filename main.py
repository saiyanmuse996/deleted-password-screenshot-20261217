from pathlib import Path

SUBJECT = (
    "Bug: Photos app can't find the screenshot of my new password, "
    "which I deleted immediately so nobody could find it."
)


def write_entry() -> Path:
    if not 1 <= len(SUBJECT) <= 200:
        raise ValueError("subject line out of range")
    if "deleted immediately" not in SUBJECT:
        raise ValueError("the reporter must plainly be at fault")
    if "\n" in SUBJECT or not SUBJECT.startswith("Bug: "):
        raise ValueError("must stay one bug-report subject line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SUBJECT, encoding="utf-8")
    return out


if __name__ == "__main__":
    write_entry()
