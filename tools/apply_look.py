"""Gives every page the shared GlowSculpt look: the stylesheet link and the site header.
Safe to run again (pages already done are skipped). Runs in .github/workflows/product-carousel.yml,
so new blog posts get it too. Help: https://docs.github.com/actions"""
import pathlib, re
CSS = '<link rel="stylesheet" href="/assets/css/look.css?v=1">'
L = [("/#top", "Face map"), ("/#jaw", "Jaw and neck"), ("/#masks", "Masks and LED"), ("/#makeup", "Make-up"),
     ("/#body", "Body"), ("/guides/", "Guides"), ("/about/", "About")]
links = "".join(f'<a href="{h}">{t}</a>' for h, t in L)
HEADER = (f'<header class="gh"><a class="gh-logo" href="/">GlowSculpt</a><nav aria-label="Main">{links}</nav>'
          f'<details><summary>Menu</summary><div>{links}</div></details></header>')
if __name__ == "__main__":
    n = 0
    for p in sorted(pathlib.Path(".").rglob("*.html")):
        if any(x.startswith(".") for x in p.parts) or p.name.startswith("google"):
            continue
        s = p.read_text(encoding="utf-8")
        if 'http-equiv="refresh"' in s or "<body" not in s or "look.css" in s:
            continue
        s = s.replace("</head>", CSS + "\n</head>", 1)
        s, k = re.subn(r"<header\b.*?</header>", lambda m: HEADER, s, count=1, flags=re.S)
        if not k:
            s = re.sub(r"(<body[^>]*>)", lambda m: m[1] + HEADER, s, count=1)
        p.write_text(s, encoding="utf-8")
        n += 1
    print("pages given the shared look:", n)
