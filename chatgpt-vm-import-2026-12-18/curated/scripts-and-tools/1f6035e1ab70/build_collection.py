from pathlib import Path
from collections import Counter
import json
import re
from PIL import Image, ImageDraw, ImageFont

ROOT = Path('/workspace/scratch/1f6035e1ab70')
OUT = ROOT / 'deliverables'
FRAMES = ROOT / 'playblast_frames'
OUT.mkdir(exist_ok=True)
FRAMES.mkdir(exist_ok=True)

raw = (ROOT / 'maxims_draft.txt').read_text(encoding='utf-8')
sections = []
entries = []
for block in raw.split('## ')[1:]:
    lines = [x.strip() for x in block.splitlines() if x.strip()]
    title, items = lines[0], lines[1:]
    assert len(items) == 50, (title, len(items))
    start = len(entries) + 1
    for item in items:
        entries.append({'number': len(entries) + 1, 'section': title, 'text': item})
    sections.append({'title': title, 'start': start, 'end': len(entries), 'items': items})
assert len(sections) == 20 and len(entries) == 1000
assert len({x['text'].casefold() for x in entries}) == 1000

opening = '''THE PEACE BETWEEN
Vicios de vida, oficios de esperanza
1,000 original maxims and an imagined untold history

Written for Edgar / A.G. N.G.
October 31, 2026

OPENING NOTE

“I love you” takes three words in English. No token count proves love or divinity. The peace a person feels can matter without its cause being settled. This collection asks how the words we cherish might become things we do for one another.

This edition takes the original-maxims option in your request. All 1,000 maxims and the following story were newly composed with AI for this request. They are not quotations from, translations of, or lost writings by the named authors. The fictional chronicle is complete as a story; it does not claim to recover the whole of unwritten history.

LITERARY POINTS OF DEPARTURE

Rubén Darío: sensuous language, beauty, mortality, and hope.
Jorge Luis Borges: libraries, mirrors, memory, identity, and uncertain records.
Alfred, Lord Tennyson: time, grief, continuity, and return.
Robert Louis Stevenson: travel, childhood, play, and ordinary courage.
Sir Walter Raleigh, provisionally: ambition, worldly power, and its limits.

These are selected thematic associations, not summaries of those writers' complete works or imitations attributed to them. Your Darío title appears to refer to Cantos de vida y esperanza (1905). “Sir Richard Raleigh” is treated provisionally as Sir Walter Raleigh. Bibliographic links appear at the end.

CONTENTS
'''

parts = [opening]
for sec in sections:
    parts.append(f"{sec['start']:04d}–{sec['end']:04d}  {sec['title']}\n")
parts.append('\nAfterword: The City That Mislaid Its Peace — a complete fictional chronicle\n')
parts.append('\n' + '=' * 68 + '\nTHE THOUSAND MAXIMS\n' + '=' * 68 + '\n')
for sec in sections:
    parts.append(f"\n{sec['title'].upper()}\n{sec['start']:04d}–{sec['end']:04d}\n\n")
    for n, line in enumerate(sec['items'], start=sec['start']):
        parts.append(f'{n:04d}. {line}\n\n')
story = (ROOT / 'untold_history_draft.txt').read_text(encoding='utf-8')
parts.append('\n' + '=' * 68 + '\nAFTERWORD\n' + '=' * 68 + '\n\n' + story)
parts.append('''

====================================================================
BIBLIOGRAPHIC NOTES
====================================================================

1. Biblioteca Virtual Miguel de Cervantes, catalogue record for Rubén Darío, Cantos de vida y esperanza. The record identifies the original Madrid publication as 1905.
https://www.cervantesvirtual.com/obra/cantos-de-vida-y-esperanza/

2. Poetry Foundation, author profile for Sir Walter Raleigh. Used to check the likely intended author name; this does not establish that “Sir Richard Raleigh” was your intended reference.
https://www.poetryfoundation.org/poets/sir-walter-ralegh

These sources support the bibliographic notes only. The maxims and fictional chronicle are original generated text, not extracts from those sources.

EDITION NOTE

Verified: 1,000 consecutively numbered maxims; 20 sections of 50; no exact duplicate maxims. The companion film is a 60-second silent playblast featuring six excerpts, not a reading of the entire collection. This text file contains the complete collection and story.

END
''')
text = ''.join(parts)
target = OUT / 'AGNG_1000_Maxims_and_Untold_History.txt'
target.write_text(text, encoding='utf-8')
numbers = [int(n) for n in re.findall(r'^(\d{4})\. ', text, flags=re.M)]
assert numbers == list(range(1, 1001))

W, H = 1080, 1350
BG = '#13252C'
PAPER = '#F7EED8'
GOLD = '#D6AD70'
MUTED = '#9BB0B0'
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
SERIF = '/usr/share/fonts/opentype/urw-base35/P052-Roman.otf'
ITALIC = '/usr/share/fonts/opentype/urw-base35/P052-Italic.otf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, words, f, width):
    lines, line = [], ''
    for word in words.split():
        candidate = (line + ' ' + word).strip()
        if line and draw.textlength(candidate, font=f) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines

def base(position):
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((82, 62), 'A.G. N.G.  /  THE PEACE BETWEEN', font=font(SANS, 22), fill=MUTED)
    d.line((82, 112, 998, 112), fill='#426068', width=2)
    d.line((82, 1210, 998, 1210), fill='#426068', width=2)
    d.line((82, 1210, 82 + int(916 * position), 1210), fill=GOLD, width=4)
    d.text((82, 1254), 'ORIGINAL WORDS  ·  OCTOBER 2026', font=font(MONO, 19), fill=MUTED)
    d.text((911, 1254), f'{round(position * 100):02d}%', font=font(MONO, 19), fill=MUTED)
    return im, d

def title_card():
    im, d = base(0)
    d.text((82, 209), 'VICIOS DE VIDA,', font=font(SANS, 29), fill=GOLD)
    d.text((82, 252), 'OFICIOS DE ESPERANZA', font=font(SANS, 29), fill=GOLD)
    for j, line in enumerate(['The peace', 'between.']):
        d.text((77, 407 + j * 135), line, font=font(SERIF, 125), fill=PAPER)
    d.text((82, 764), '1,000 original maxims', font=font(ITALIC, 48), fill=PAPER)
    d.text((82, 828), 'and an imagined untold history', font=font(ITALIC, 44), fill=PAPER)
    d.arc((670, 913, 957, 1200), 180, 360, fill=GOLD, width=3)
    d.line((672, 1055, 955, 1055), fill=GOLD, width=3)
    d.text((82, 1082), 'A 60-SECOND SILENT PLAYBLAST', font=font(SANS, 24), fill=MUTED)
    d.text((82, 1124), 'Six excerpts from the complete collection', font=font(SANS, 24), fill=MUTED)
    return im

chosen = [
    'A presence may comfort us before we have found a name for the comfort.',
    'The peace between us needs fewer monuments than repairs.',
    'Even paradise, imagined carefully, requires somewhere to wash the dishes.',
    'An experience can change a life without explaining the universe.',
    'The most useful glory may be the light in a room where everyone can read.',
    'Leave a lamp where its light reaches beyond your own chair.',
]
selected = [next(e for e in entries if e['text'] == s) for s in chosen]

def quote_card(entry, index):
    im, d = base((index + 1) / 7)
    d.text((82, 198), f"MAXIM {entry['number']:04d} / 1000", font=font(MONO, 28), fill=GOLD)
    size = 80
    while True:
        f = font(SERIF, size)
        lines = wrap(d, entry['text'], f, 884)
        if len(lines) * int(size * 1.28) <= 595:
            break
        size -= 2
    y = 417
    for line in lines:
        d.text((80, y), line, font=f, fill=PAPER)
        y += int(size * 1.28)
    section_name = entry['section'].split('. ', 1)[1]
    for j, line in enumerate(wrap(d, section_name, font(ITALIC, 31), 740)):
        d.text((84, 1055 + j * 42), line, font=font(ITALIC, 31), fill=MUTED)
    d.ellipse((901, 1060, 961, 1120), outline=GOLD, width=3)
    d.line((932, 1090, 981, 1090), fill=GOLD, width=3)
    return im

def end_card():
    im, d = base(1)
    d.text((82, 206), 'THE COMPLETE COLLECTION', font=font(SANS, 29), fill=GOLD)
    for j, line in enumerate(['1,000 maxims.', 'One imagined', 'history.']):
        d.text((78, 397 + j * 118), line, font=font(SERIF, 97), fill=PAPER)
    d.text((82, 835), 'A little room for peace.', font=font(ITALIC, 51), fill=PAPER)
    d.text((82, 1053), 'The full text accompanies this film.', font=font(SANS, 29), fill=MUTED)
    d.text((82, 1105), 'Written for Edgar', font=font(SANS, 25), fill=MUTED)
    return im

cards = [title_card()] + [quote_card(e, i) for i, e in enumerate(selected)] + [end_card()]
durations = [4] + [8] * 6 + [8]
assert sum(durations) == 60
concat = []
for i, (im, duration) in enumerate(zip(cards, durations)):
    path = FRAMES / f'card_{i:02d}.png'
    im.save(path)
    concat += [f"file '{path}'", f'duration {duration}']
concat += [f"file '{FRAMES / 'card_07.png'}'"]
(ROOT / 'playblast_concat.txt').write_text('\n'.join(concat) + '\n')
sheet = Image.new('RGB', (1080, 675), '#080E11')
for i, im in enumerate(cards):
    thumb = im.resize((270, 337), Image.Resampling.LANCZOS)
    sheet.paste(thumb, ((i % 4) * 270, (i // 4) * 337))
sheet.save(ROOT / 'playblast_contact_sheet.png')
report = {'maxims': len(entries), 'section_counts': [len(s['items']) for s in sections], 'exact_duplicates': 0, 'story_words': len(story.split()), 'collection_words': len(text.split()), 'text_bytes': target.stat().st_size, 'playblast_duration_seconds': sum(durations), 'playblast_excerpt_numbers': [e['number'] for e in selected]}
(ROOT / 'validation_report.json').write_text(json.dumps(report, indent=2))
print(json.dumps(report))
