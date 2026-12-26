"""Build the paper PDFs from Markdown.  Needs pandoc and Chrome or Edge.

    python paper/build.py
"""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPERS = [("SWLA_paper_EN.md", "en"), ("SWLA_paper.md", "zh-CN")]
BROWSERS = [
    "google-chrome", "chromium", "chrome", "msedge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]

CSS = """
@page { size: A4; margin: 22mm 24mm 20mm; @bottom-right { content: counter(page); font: 8pt sans-serif; color: #5d6666; } }
body { font: 10pt/1.62 Inter, "Noto Sans CJK SC", "Microsoft YaHei", "PingFang SC", sans-serif; color: #1b1f1f; margin: 0; }
h1 { font-size: 21pt; line-height: 1.25; font-weight: 500; color: #0e4a50; margin: 0 0 6pt; }
.sub { font-size: 11.5pt; color: #5d6666; padding-bottom: 9pt; border-bottom: 1.2pt solid #0e4a50; margin: 0 0 9pt; }
h2 { font-size: 13.5pt; font-weight: 500; color: #0e4a50; margin: 21pt 0 8pt; }
h3 { font-size: 11.2pt; font-weight: 500; color: #0e4a50; margin: 14pt 0 5pt; }
h4 { font-size: 10pt; font-weight: 600; margin: 11pt 0 4pt; }
h2, h3, h4 { break-after: avoid; }
p { margin: 0 0 8pt; orphans: 2; widows: 2; }
blockquote { background: #eef1f0; margin: 9pt 0; padding: 8pt 12pt 1pt; font-size: 9.5pt; break-inside: avoid; }
ul { margin: 0 0 9pt; padding-left: 16pt; } li { margin-bottom: 3pt; } li p { margin: 0; }
table { border-collapse: collapse; width: 100%; font-size: 8.6pt; line-height: 1.45; margin: 9pt 0 4pt; break-inside: avoid; }
th { background: #0e4a50; color: #fff; font-weight: 500; } th, td { border: .6pt solid #cfd6d5; padding: 4pt 6pt; text-align: left; vertical-align: top; }
.cap { text-align: center; font-size: 8.5pt; color: #5d6666; margin-bottom: 12pt; }
.ref { font-size: 8.8pt; line-height: 1.5; padding-left: 17pt; text-indent: -17pt; margin-bottom: 5pt; overflow-wrap: anywhere; }
sup, sub { font-size: .72em; line-height: 0; }
"""


def to_html(markdown: str, lang: str) -> str:
    # Three line prefixes mark the subtitle, table captions and references.
    for prefix, name in (("SUB", "sub"), ("CAP", "cap"), ("REF", "ref")):
        markdown = re.sub(rf"^{prefix} (.+)$", rf"::: {name}\n\1\n:::", markdown, flags=re.M)
    # A reference must not be read as a numbered list.
    markdown = re.sub(r"^(::: ref\n\d+)\. ", r"\1\\. ", markdown, flags=re.M)
    markdown = re.sub(r"(?<![(<])(https?://\S+?)(?=[.,]?(?:\s|$))", r"<\1>", markdown)
    body = subprocess.run(["pandoc", "-f", "markdown-tex_math_dollars", "-t", "html"], input=markdown,
                          capture_output=True, text=True, encoding="utf-8", check=True).stdout
    title = markdown.splitlines()[0].lstrip("# ")
    return f'<!doctype html><html lang="{lang}"><meta charset="utf-8"><title>{title}</title><style>{CSS}</style>{body}</html>'


def main() -> None:
    browser = next((b for b in BROWSERS if shutil.which(b) or Path(b).exists()), None)
    if not browser or not shutil.which("pandoc"):
        raise SystemExit("Install pandoc and Chrome or Edge first.")
    for name, lang in PAPERS:
        source = HERE / name
        target = HERE.parent / f"{source.stem}.pdf"
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "paper.html"
            page.write_text(to_html(source.read_text(encoding="utf-8"), lang), encoding="utf-8")
            subprocess.run([browser, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                            f"--user-data-dir={tmp}/profile", f"--print-to-pdf={target}", page.as_uri()],
                           check=True, capture_output=True)
        print(target.name)


if __name__ == "__main__":
    main()
