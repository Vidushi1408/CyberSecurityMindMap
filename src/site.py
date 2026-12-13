import json
from pathlib import Path
from content import *

SRC = Path(__file__).resolve().parent
j = lambda x: json.dumps(x, ensure_ascii=False)
html = (SRC / "site.tpl").read_text(encoding="utf-8")
html = html.replace("__DATA__", j(TREE)).replace("__ICONS__", j(ICONS)).replace("__ASOF__", AS_OF)
(SRC.parent / "index.html").write_text(html, encoding="utf-8")
