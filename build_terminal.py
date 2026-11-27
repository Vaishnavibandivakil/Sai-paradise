from pathlib import Path

html = Path("source/terminal.html").read_text()
for entry in ["dist/index.html", "dist/promo/index.html"]:
    Path(entry).write_text(html)
print("Built Sai Paradise page")
