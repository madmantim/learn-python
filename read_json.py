import json
from pathlib import Path

data = json.loads(Path("movie.json").read_text(encoding="utf-8"))
title = data.get("title")
part = data["release"]["part"]
total = data["release"]["totalParts"]

print(f"Title: {title}")
print(f"Release: Part {part} of {total}")
print("Formats:", ", ".join(data["formats"]))
print("AUD price incl GST:", data["priceAUD"])
