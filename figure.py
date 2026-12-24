"""Generate a four-path graph and signed gap chart from exact counts."""
from pathlib import Path
from theta_matroids import ThetaMatroid

ink, teal, red = '#193549', '#007468', '#ad4629'
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 318" width="960" height="318" role="img" aria-labelledby="title">',
       '<title id="title">Four paths of lengths 4, 3, 3, 1 and defect-two gaps for three larger graphs</title>',
       '<rect width="960" height="318" rx="14" fill="#f6f6ef"/>']


def label(x, y, s, size=17, color=ink, weight=400):
    svg.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{s}</text>')


label(30,39,'Four paths, two terminals',23,ink,700)
label(30,67,'Path lengths (4, 3, 3, 1)',16)
seen = set()
for line in [[(48,185),(100,107),(183,96),(266,107),(318,185)],
             [(48,185),(134,148),(232,148),(318,185)],
             [(48,185),(134,262),(232,262),(318,185)],
             [(48,185),(318,185)]]:
    pts = ' '.join(f'{x},{y}' for x,y in line)
    svg.append(f'<polyline fill="none" stroke="{teal}" stroke-width="3" points="{pts}"/>')
    seen.update(line)
for x,y in sorted(seen):
    r = 8 if x in (48,318) else 5
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ink}"/>')
svg.append('<path d="M367 26V292 M775 84V266" stroke="#a7b3af"/>')
label(394,39,'When does log-concavity fail?',23,ink,700)
label(394,67,'Signed gap at defect 2, in billions',16)
for i, p in enumerate([(25,25,25,1),(26,26,26,1),(25,26,26,1)]):
    gap = ThetaMatroid(*p).log_concavity_difference(2)
    w = abs(gap) * 12 / 1e9
    y = 110 + 62*i
    color = teal if gap >= 0 else red
    label(394,y+6,str(p))
    svg.append(f'<rect x="{775-w if gap < 0 else 775}" y="{y-10}" width="{w}" height="20" fill="{color}"/>')
    label(866,y+6,f'{gap/1e9:+.2f}',17,color,700)
label(394,292,'Negative values mark a failed inequality.',16)
svg.append('</svg>')
Path(__file__).with_name('assets').joinpath('theta.svg').write_text('\n'.join(svg), encoding='utf8')
