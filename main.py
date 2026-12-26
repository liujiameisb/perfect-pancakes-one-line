from pathlib import Path

entry = (
    "Whisk 200g flour, 2 tsp baking powder, 1 tsp sugar and a pinch of salt "
    "with 300ml milk and 1 egg until just combined, rest 10 minutes, then "
    "fry ladles in butter for 2 minutes per side until golden."
)

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(entry, encoding="utf-8")
