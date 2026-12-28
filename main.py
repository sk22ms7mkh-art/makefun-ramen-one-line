import os

LINE = "Simmer 1L water 20 min with ginger, garlic, shiitake stems; off heat whisk 2 tbsp miso, 1 tbsp tahini, soy, chili oil; boil ramen 2 min; top 6.5-min egg, scallions, sesame, lime: rich, then bright."

assert len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and "\r" not in LINE

if __name__ == "__main__":
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"chars={len(LINE)} lines=1")
