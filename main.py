"""A battery at 3% reviews the day's decisions."""

CHARGE_LOG = {
    100: "you spent me on maps, photos, and doomscrolling",
    3: "I'm suddenly family",
}


def last_words() -> str:
    opening = "At 100% you ignored me while"
    return f"{opening} {CHARGE_LOG[100]}; at 3%, {CHARGE_LOG[3]}."


def emit() -> None:
    from pathlib import Path

    line = last_words()
    assert len(line.split()) <= 25, "the battery is too weak for extra words"
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
