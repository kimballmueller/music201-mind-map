from pathlib import Path
here = Path(__file__).parent
data = "\n".join((here / f).read_text() for f in ("ch1-8.txt", "ch9-12.txt") if (here / f).exists())
(here / "index.html").write_text((here / "template.html").read_text().replace("/*DATA*/", data))
