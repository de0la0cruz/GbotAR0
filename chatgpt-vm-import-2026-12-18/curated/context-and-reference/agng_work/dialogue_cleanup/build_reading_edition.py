from pathlib import Path
import hashlib
import json
import re
import zipfile

BASE = Path('/workspace/scratch/38f72ad72673')
WORK = BASE / 'agng_work/dialogue_cleanup'
OUT = BASE / 'AGNG_DIALOGUE_READING_2026-11-22'
OUT.mkdir(exist_ok=True)

parts = [(WORK / f'part{i}.txt').read_text() for i in (1, 2, 3)]

# Preserve meaning where a fluent edit would otherwise settle an uncertainty.
parts[0] = parts[0].replace(
    "A: Sorry about that. That's not your fault.",
    "[Speaker uncertain]: Sorry about that.\n\n[Speaker uncertain]: Well, then, that's not your fault."
)
parts[0] = parts[0].replace(
    "In total, you'd be making $78,000. [The figures are inconsistent in the supplied text.]",
    "In total, you'd be making 78 [unit unstated]. [The figures are inconsistent in the supplied text.]"
)
parts[1] = parts[1].replace(
    "I know it is in a lot of cultures, but Korean culture especially.",
    "I know it [unclear: ‘isn't a lot of cultures’], but Korean culture especially."
)
parts[1] = parts[1].replace(
    "Well, that's still TMI. It makes no difference. “Transactional” sounds too capitalistic.",
    "Well, that's still TMI. [Unclear: ‘I mean, it's what if it doesn't no difference.’] “Transactional” sounds too capitalistic."
)
parts[2] = parts[2].replace(
    "I always have to be quiet, because...",
    "I always do that to be quiet, because..."
)
parts[2] = parts[2].replace(
    "A: I, uh, summa cum laude.",
    "A: I, uh, [probably ‘summa cum laude’; transcribed as ‘assume a kumlade’]."
)

headings = [
    ('1. The breakup and what remained', 'The breakup and what remained'),
    ('2. AI as a talking partner', 'AI as a talking partner'),
    ('3. Church, anxiety, and what had been heard through others', 'Church, anxiety, and what had been heard through others'),
    ('4. Marriage, divorce, and comparisons', 'Marriage, divorce, and comparisons'),
    ('5. Religion, jail, and former classmates', 'Religion, jail, and former classmates'),
    ('6. Disability benefits and work', 'Disability benefits and work'),
    ('7. Friends, faith, and the return to an old memory', 'Friends, faith, and the return to an old memory'),
    ('REMEMBERING THE BEGINNING', 'Remembering the beginning'),
    ('FRIENDS, LOSS, AND DIFFERENT PATHS', 'Friends, loss, and different paths'),
    ('PARTY MEMORIES AND THE APARTMENT VISIT', 'Party memories and the apartment visit'),
    ('INTERRUPTION AND PARENTHOOD', 'Interruption and parenthood'),
    ('SUBSTANCES, SLEEP, AND MANIA', 'Substances, sleep, and mania'),
    ('CHOICE, “ACCIDENTS,” AND THE WISH FOR AN ORDINARY LIFE', 'Choice, “accidents,” and the wish for an ordinary life'),
    ('HORMONES AND EMBODIMENT', 'Hormones and embodiment'),
    ('VIEWS ABOUT TRANSITION AND PUBLIC POLICY', 'Views about transition and public policy'),
    ('Why we get along', 'Why we get along'),
    ('Smoking and an interruption', 'Smoking and an interruption'),
    ('Politics', 'Politics'),
    ('Banking and Bitcoin', 'Banking and Bitcoin'),
    ('Zeno and philosophy', 'Zeno and philosophy'),
    ('The dog and the goodbye', 'The dog and the goodbye'),
]
body = '\n\n'.join(s.strip() for s in parts)
body = body.replace('PART III — RAPPORT, RECOGNITION, AND THE END OF THE CALL\n\n', '')
for i, (old, title) in enumerate(headings, 1):
    body, count = re.subn(r'(?m)^' + re.escape(old) + r'$', f'{i}. {title}', body)
    assert count == 1, (old, count)

intro = '''A CONVERSATION AFTER THE BREAKUP
Edited dialogue — private reading edition
Prepared 22 November 2026; conversation date unknown

EDITORIAL NOTE
This edition cleans the supplied text for reading. It is not verbatim and has not been checked against audio. Repeated starts, filler and some repeated acknowledgments have been reduced; substantive topics remain in their original sequence. The original supplied message remains the source.

A: the opening voice, apparently Edgar, identified provisionally from local conversational cues.
B: the other main voice; no name is supplied from outside this transcript.
[Speaker uncertain]: the text does not support a confident allocation of the turn.
[Unclear ...]: wording, reference or transcription cannot be recovered confidently.

All A/B labels are editorial hypotheses. A continuous run of text does not guarantee a continuous speaker. The reading should be corrected if the audio or either participant establishes a different turn boundary. Descriptive section headings were added by the editor.

Medical, financial, legal, political, biographical and group claims are preserved as the speakers' statements. Editing their grammar does not verify or endorse them. The earlier sexual-assault disclosure remains separate from later remarks about intentional choices. Statements beginning “today” or “now” retain their place inside the conversation and are not assigned the preparation date above.

'''
dialogue = intro + body + '\n'
dialogue_path = OUT / 'Conversation_After_the_Breakup_Edited_Dialogue.txt'
dialogue_path.write_text(dialogue)

reading = (WORK / 'relationship_reading.txt').read_text()
reading_path = OUT / 'Conversation_After_the_Breakup_Relationship_Reading.txt'
reading_path.write_text(reading)

editorial = {
    'title': 'A Conversation After the Breakup — Editorial record',
    'prepared': '2026-11-22',
    'source': 'Latest user-supplied transcript in this conversation',
    'source_audio_provided': False,
    'recording_date': None,
    'speaker_identification': 'PROVISIONAL_FROM_TEXT',
    'edition': 'READABLE_EDIT_NOT_VERBATIM',
    'root_review': [
        'Read all three edited segments against the supplied conversation.',
        'Kept the apology and not-your-fault response separately unassigned, rather than assigning both to A.',
        'Restored the unspecified unit in the benefits amount 78, rather than silently making it $78,000.',
        'Preserved the unclear negative in the passage about firstborn sons and cultures.',
        'Marked the garbled sentence before transactional instead of supplying makes no difference as certain.',
        'Restored the closing wording I always do that to be quiet rather than creating an obligation have to be quiet.',
        'Marked summa cum laude as a probable phonetic reading, not a verified award.',
        'Preserved cannot/can’t in the rapport question and did not silently reverse its polarity.',
        'Kept 15 drinks and the following sexual remark unresolved; no substance or addressee is supplied.',
        'The intentional/transactional exchange remains unassigned and is not merged with the earlier assault disclosure.',
    ],
    'segment_editor_notes': [json.loads((WORK / f'part{i}_notes.json').read_text()) for i in (1, 2, 3)],
    'limits': [
        'No forensic transcription or audio diarization.',
        'No diagnosis or determination of either participant’s present romantic intention.',
        'No independent verification of allegations or external claims.',
        'No public posting, third-party contact, canonical admission or device transfer.',
        'The new relationship reading is interpretive prose, separate from the edited dialogue.',
    ],
}
(OUT / 'EDITORIAL_NOTES.json').write_text(json.dumps(editorial, ensure_ascii=False, indent=2) + '\n')
(OUT / 'START_HERE.txt').write_text(
    'A CONVERSATION AFTER THE BREAKUP\n\n'
    'The Edited Dialogue is a complete reading edition with provisional speaker labels and 21 sections. '
    'It is not a verbatim or audio-verified transcript.\n\n'
    'The Relationship Reading is a separate interpretation of the conversation. It does not establish '
    'a current relationship status or another person’s intentions.\n\n'
    'EDITORIAL_NOTES.json records meaningful corrections and uncertainty.\n'
    'The package is intended for private review. It has not been published.\n'
)

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

manifest = {
    'title': 'A Conversation After the Breakup',
    'prepared': '2026-11-22',
    'scope': 'All packaged files except MANIFEST.json',
    'files': [
        {'name': p.name, 'bytes': p.stat().st_size, 'sha256': digest(p)}
        for p in sorted(OUT.iterdir()) if p.is_file() and p.name != 'MANIFEST.json'
    ],
}
(OUT / 'MANIFEST.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
zip_path = BASE / 'Conversation_After_the_Breakup_Package_2026-11-22.zip'
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for p in sorted(OUT.iterdir()):
        if p.is_file():
            z.write(p, arcname=f'{OUT.name}/{p.name}')
with zipfile.ZipFile(zip_path) as z:
    assert z.testzip() is None
    for item in manifest['files']:
        content = z.read(f"{OUT.name}/{item['name']}")
        assert len(content) == item['bytes']
        assert hashlib.sha256(content).hexdigest() == item['sha256']
print(json.dumps({
    'edited_dialogue': str(dialogue_path),
    'reading': str(reading_path),
    'package': str(zip_path),
    'dialogue_words': len(dialogue.split()),
    'reading_words': len(reading.split()),
    'sections': len(headings),
    'package_crc_and_manifest_verified': True,
}, indent=2))
