# Monday Ate My Alarm — entry for
# u-quiet-sparrow-22-9206-monday-ate-my-alarm-your-2f8b11e0 (make.fun).
# One funny excuse line for a Monday morning disaster, written to
# /output/entry.txt. Pure standard library, deterministic.
import os

LINE = (
    "Sorry, my alarm snoozed ME at 6:00, 6:09 and 6:18, my cat sat on "
    "my keys like she pays rent, and Monday is holding my left shoe hostage."
)


def main():
    assert 1 <= len(LINE) <= 160
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
