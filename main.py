import os
LINE = "Simmer 1L water 20 min with ginger, garlic, shiitake stems; whisk in 2 tbsp miso, 1 tbsp tahini, 1 tsp soy, chili oil; ramen 2 min; top with 6.5-min egg, scallions, sesame, lime: rich, then bright."
if __name__ == "__main__":
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "entry.txt"), "w").write(LINE)
    print(LINE)
