import os


OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    line = (
        "Annual performance review: watering met KPI, light placement adequate, "
        "zero yellowing incidents; absences logged as unauthorized leave — "
        "overall, meets expectations, seasonal disengagement."
    )
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
