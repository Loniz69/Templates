"""Render both landing-page templates against every record in sample_data.json.

Usage:  python render.py
Output: out/<template>_<n>_<slugified-business-name>.html — open in a browser
to visually verify, including the record with photos=[] / year_established=null.
"""

import json
import re
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).parent
OUT = ROOT / "out"
TEMPLATES = sorted(p.name for p in (ROOT / "templates").glob("*.html.j2"))


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def main() -> None:
    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        undefined=StrictUndefined,  # fail loudly on any variable outside the schema
        autoescape=True,
    )
    records = json.loads((ROOT / "sample_data.json").read_text(encoding="utf-8"))
    OUT.mkdir(exist_ok=True)

    for template_name in TEMPLATES:
        template = env.get_template(template_name)
        for i, record in enumerate(records, start=1):
            html = template.render(**record)
            stem = template_name.split(".")[0]
            out_path = OUT / f"{stem}_{i}_{slugify(record['business_name'])}.html"
            out_path.write_text(html, encoding="utf-8")
            print(f"rendered {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
