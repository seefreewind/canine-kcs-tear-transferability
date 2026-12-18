"""Fallback after logged MinerU engine and flash failures. No gel quantification."""
from pathlib import Path
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'data/raw/supplements_v2/10_3390_ani16020160/a40e0571_animals-4018029-supplementary.pdf'
out=ROOT/'mineru_output/yogo2026';out.mkdir(parents=True,exist_ok=True)
d=pymupdf.open(p)
(out/'fallback.md').write_text('# MinerU unavailable; PyMuPDF fallback\n\n'+'\n\n'.join(f'## Page {i+1}\n'+pg.get_text() for i,pg in enumerate(d)))
for i in [1,2,7]:d[i].get_pixmap().save(str(out/f'page_{i+1}.png'))
