#!/usr/bin/env python3
"""content/*.md -> docs/ (静的サイト). status: approved の記事だけ公開し、品質ゲートを通す。"""
import os, re, sys, html, datetime, pathlib, shutil
import markdown

ROOT = pathlib.Path(__file__).parent
CONTENT, OUT = ROOT / "content", ROOT / "docs"
SITE_NAME = os.environ.get("SITE_NAME", "勤怠管理システム比較ナビ")
SITE_URL = os.environ.get("SITE_URL", "").rstrip("/")
PR_NOTICE = "【PR】この記事には広告(アフィリエイトリンク)が含まれます。掲載順や評価は報酬額ではなく、公式情報に基づいて作成しています。"
MIN_CHARS = 1500

CSS = """:root{--bg:#fff;--fg:#1f2328;--mute:#656d76;--line:#d0d7de;--accent:#0b5fff}
@media(prefers-color-scheme:dark){:root{--bg:#0d1117;--fg:#e6edf3;--mute:#9198a1;--line:#30363d;--accent:#58a6ff}}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.8 system-ui,"Hiragino Sans","Noto Sans JP",sans-serif}
main,header,footer{max-width:760px;margin:0 auto;padding:0 16px}
header{padding-top:16px;padding-bottom:8px;border-bottom:1px solid var(--line)}
header a{color:var(--fg);font-weight:700;text-decoration:none}
a{color:var(--accent)}.pr{background:rgba(127,127,127,.12);padding:8px 12px;border-radius:6px;font-size:.85em;color:var(--mute)}
img{max-width:100%;height:auto}
table{border-collapse:collapse;display:block;overflow-x:auto}th,td{border:1px solid var(--line);padding:6px 10px}
footer{color:var(--mute);font-size:.85em;padding-top:24px;padding-bottom:40px}"""

def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError("front matter がありません")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    return meta, m.group(2).strip()

def gate(meta, body):
    errs = []
    for k in ("title", "date", "description", "status"):
        if not meta.get(k): errs.append(f"front matter '{k}' が空")
    if len(body) < MIN_CHARS: errs.append(f"本文が短い({len(body)}字 < {MIN_CHARS}字)")
    if not re.search(r"https?://", body): errs.append("公式サイト等のリンクがない")
    if "TODO" in body or "【要確認" in body: errs.append("TODO/【要確認】が残っている")
    if not re.search(r"(確認日|最終確認|情報の確認)", body): errs.append("情報の確認日の記載がない")
    for alt, src in re.findall(r"!\[(.*?)\]\((.*?)\)", body):
        if not alt.strip(): errs.append(f"画像にalt(説明文)がない: {src}")
        if not src.startswith("http") and not (CONTENT / src).exists():
            errs.append(f"画像ファイルが見つからない: {src}")
    return errs

def page(title, desc, inner, slug=""):
    canon = f'<link rel="canonical" href="{SITE_URL}/{slug}">' if SITE_URL else ""
    return f"""<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">{canon}
<style>{CSS}</style></head><body>
<header><a href="./">{html.escape(SITE_NAME)}</a></header>
<main>{inner}</main>
<footer>© {datetime.date.today().year} {html.escape(SITE_NAME)}</footer></body></html>"""

def main():
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.html"): f.unlink()
    if (CONTENT / "images").exists():
        shutil.copytree(CONTENT / "images", OUT / "images", dirs_exist_ok=True)
    # content/static/ の中身(Search Consoleの確認用ファイルなど)をサイトのルートにそのままコピー
    if (CONTENT / "static").exists():
        shutil.copytree(CONTENT / "static", OUT, dirs_exist_ok=True)
    posts, failed = [], False
    for p in sorted(CONTENT.glob("*.md")):
        if p.name.startswith("_") or p.name == "plan.md": continue
        try:
            meta, body = parse(p)
        except ValueError as e:
            print(f"✗ {p.name}: {e}"); failed = True; continue
        if meta.get("status") != "approved":
            print(f"- {p.name}: draft(スキップ)"); continue
        errs = gate(meta, body)
        if errs:
            print(f"✗ {p.name}: " + " / ".join(errs)); failed = True; continue
        slug = p.stem + ".html"
        content = markdown.markdown(body, extensions=["tables", "fenced_code"])
        inner = f'<h1>{html.escape(meta["title"])}</h1><p class="pr">{PR_NOTICE}</p>' \
                f'<p><small>更新日: {meta["date"]}</small></p>{content}'
        (OUT / slug).write_text(page(meta["title"], meta["description"], inner, slug), encoding="utf-8")
        posts.append((meta["date"], meta["title"], slug))
        print(f"✓ {p.name}")
    posts.sort(reverse=True)
    items = "".join(f'<li><a href="{s}">{html.escape(t)}</a> <small>({d})</small></li>' for d, t, s in posts)
    (OUT / "index.html").write_text(page(SITE_NAME, "勤怠管理システムの比較と選び方",
        f"<h1>{html.escape(SITE_NAME)}</h1><p class=\"pr\">{PR_NOTICE}</p><ul>{items}</ul>"), encoding="utf-8")
    if SITE_URL:
        urls = "".join(f"<url><loc>{SITE_URL}/{s}</loc></url>" for _, _, s in posts)
        (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>'
            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>', encoding="utf-8")
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print(f"公開 {len(posts)} 本")
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
