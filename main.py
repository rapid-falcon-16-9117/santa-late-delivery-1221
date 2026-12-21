import os

LINE = (
    "Mr. Chen, Noah's 2021 train was impounded by the elf union; "
    "sign for it now and I won't tell the audit about your 14 cookie bribes."
)


def output_dir():
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"]
    for path in candidates:
        if not path:
            continue
        try:
            os.makedirs(path, exist_ok=True)
            probe = os.path.join(path, ".write-probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return path
        except OSError:
            continue
    return "./output"


def main():
    assert 90 <= len(LINE) <= 140, f"line length {len(LINE)} outside 90-140"
    os.umask(0o022)
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
