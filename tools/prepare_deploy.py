"""Create a public-only Cloudflare asset directory from the portfolio source."""
from pathlib import Path
import shutil
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / '.deploy-public'
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for name in ['index.html', 'styles.css', 'refinements.css', 'script.js', 'resume.html', 'resume.css', 'joe-gallant.jpg', 'favicon.svg', 'Joe_Gallant.vcf', 'Joe_Gallant_Resume_2026.pdf', 'Joe_Gallant_Resume_2026.docx']:
    shutil.copy2(ROOT / name, OUT / name)
shutil.copytree(ROOT / 'assets', OUT / 'assets')
(OUT / '_headers').write_text('/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n')
(OUT / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://joegallant.me/sitemap.xml\n')
(OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://joegallant.me/</loc></url><url><loc>https://joegallant.me/resume.html</loc></url></urlset>\n')
print(f'Prepared {sum(p.is_file() for p in OUT.rglob("*"))} public files.')
