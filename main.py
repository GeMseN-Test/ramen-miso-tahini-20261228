import os
from pathlib import Path

RECIPE = "Boil 80g plain 3-minute instant ramen in 350g water at 100°C for 180s as you whisk 25g red miso, 15g tahini and 40g of that water smooth in a bowl, then stir in the pot's contents and 5g chili crisp."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
