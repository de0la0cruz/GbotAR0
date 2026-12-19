from __future__ import annotations

import html
import re
from dataclasses import dataclass, field
from pathlib import Path


UPLOAD = Path("/workspace/scratch/2735cb70e809/upload")
OUTPUT = Path("/workspace/sites/notgod-aphorisms/dist/index.html")


@dataclass
class Entry:
    text: str
    title: str = ""
    part: str = ""


@dataclass
class Collection:
    title: str
    kind: str
    deck: str
    entries: list[Entry] = field(default_factory=list)


def lines(filename: str) -> list[str]:
    return (UPLOAD / filename).read_text(encoding="utf-8").splitlines()


def dot_blocks(source: list[str]) -> list[tuple[int, str, str]]:
    blocks: list[tuple[int, str, str]] = []
    current: tuple[int, str] | None = None
    body: list[str] = []
    for raw in source:
        match = re.match(r"^(\d+)\.\s+(.+)$", raw)
        if match:
            if current:
                blocks.append((current[0], current[1], " ".join(body).strip()))
            current = (int(match.group(1)), match.group(2).strip())
            body = []
        elif current and raw.startswith(("   ", "    ")):
            body.append(raw.strip())
        elif current and (not raw.strip() or raw.startswith("END ")):
            if body or raw.startswith("END "):
                blocks.append((current[0], current[1], " ".join(body).strip()))
                current = None
                body = []
    if current:
        blocks.append((current[0], current[1], " ".join(body).strip()))
    return blocks


def as_entries(blocks: list[tuple[int, str, str]]) -> list[Entry]:
    result = []
    for _, lead, continuation in blocks:
        if continuation:
            result.append(Entry(text=continuation, title=lead))
        else:
            result.append(Entry(text=lead))
    return result


def parse_cycles() -> list[Collection]:
    source = lines("RASe Aphorisms Cycles 3-8.txt")
    starts = [
        (index, line)
        for index, line in enumerate(source)
        if re.match(r"^RASe Aphorisms — Cycle\d", line)
    ]
    result = []
    for position, (start, heading) in enumerate(starts):
        end = starts[position + 1][0] if position + 1 < len(starts) else len(source)
        match = re.match(r"^RASe Aphorisms — Cycle(\d+):\s*(.+?)\s*\((\d+)\)$", heading)
        assert match, heading
        cycle, name, expected = match.group(1), match.group(2), int(match.group(3))
        entries = as_entries(dot_blocks(source[start + 1 : end]))
        assert len(entries) == expected, (heading, len(entries), expected)
        result.append(
            Collection(
                title=f"{name} — Cycle {cycle}",
                kind="Aphorisms",
                deck={
                    "3": "Exact occurrence, anchors, projections, and the recorded zero.",
                    "4": "Census, headings, typed blocks, and the conformance limit.",
                    "5": "Neighbours, resonance, counterpoint, and retained remainder.",
                    "6": "Four-surface fusion, seed inventories, and disjoint evidence.",
                    "7": "What survives when lenses meet without losing their rank.",
                    "8": "The cross-unit map, where recurrence remains accountable.",
                }[cycle],
                entries=entries,
            )
        )
    return result


def fixed_collection(
    filename: str,
    title: str,
    kind: str,
    deck: str,
    expected: int,
    *,
    last: int | None = None,
    exclude_zero: bool = False,
) -> Collection:
    blocks = dot_blocks(lines(filename))
    if exclude_zero:
        blocks = [block for block in blocks if block[0] != 0]
    if last is not None:
        blocks = blocks[-last:]
    entries = as_entries(blocks)
    assert len(entries) == expected, (title, len(entries), expected)
    return Collection(title=title, kind=kind, deck=deck, entries=entries)


def parse_rhizome() -> Collection:
    source = lines("The Proof-Carrying Rhizome — 48 aphorisms.txt")
    part = ""
    entries: list[Entry] = []
    for raw in source:
        heading = re.match(r"^\d+\)\s+(.+):$", raw)
        if heading:
            part = heading.group(1)
            continue
        item = re.match(r"^\d+\.\s+(.+)$", raw)
        if item:
            entries.append(Entry(text=item.group(1).strip(), part=part))
    assert len(entries) == 48, len(entries)
    return Collection(
        title="The Proof-Carrying Rhizome",
        kind="Aphorisms",
        deck="Forty-eight compressed propositions across authority, concurrency, evidence, scope, attestation, and lifecycle.",
        entries=entries,
    )


def parse_aphorism_series(series: int) -> Collection:
    source = lines(f"RASe Aphorisms Series {series}.txt")
    entries: list[Entry] = []
    part = ""
    for raw in source:
        run = re.match(
            rf"^RASe Aphorisms — Series {series} Run (\d+):\s*(.+)$",
            raw,
        )
        if run:
            run_number, run_name = run.group(1), run.group(2)
            short_name = (
                "Tier 1"
                if run_name.startswith("Tier 1")
                else "Tier 2 · ASTsp"
                if run_name.startswith("Tier 2")
                else "Tier 3 · SSE"
                if run_name.startswith("Tier 3")
                else run_name
            )
            part = f"Run {run_number} · {short_name}"
            continue
        cross_map = re.match(
            rf"^# RASe Series {series} — Run 6 Cross-Unit Map$",
            raw,
        )
        if cross_map:
            part = "Run 6 · Cross-Unit Map"
            continue
        item = re.match(r"^\d+\.\s+(.+)$", raw)
        if item and part:
            entries.append(Entry(text=item.group(1).strip(), part=part))
    assert len(entries) == 59, (series, len(entries))
    return Collection(
        title=f"RASe Aphorisms — Series {series}",
        kind="Aphorisms",
        deck="Fifty-nine forms across Tier 1, ASTsp, SSE, Spark, Fan-In, and the Cross-Unit Map.",
        entries=entries,
    )


def parse_living_voids() -> Collection:
    source = lines("RASe Voids — Living Field Package(1).txt")
    entries: list[Entry] = []
    part = ""
    current_title = ""
    current_text: list[str] = []

    def close() -> None:
        nonlocal current_title, current_text
        if current_title:
            entries.append(
                Entry(
                    text=" ".join(current_text).strip(),
                    title=current_title,
                    part=part,
                )
            )
        current_title = ""
        current_text = []

    for raw in source:
        section = re.match(r"^[IVX]+\.\s+(.+?)\s+—", raw)
        if section:
            close()
            part = section.group(1).title()
            continue
        item = re.match(r"^\d+\.\s+(.+)$", raw)
        if item:
            close()
            current_title = item.group(1).strip()
            continue
        if current_title and raw.startswith(("   ", "    ")):
            current_text.append(raw.strip())
        elif raw.startswith("END "):
            close()
    close()
    assert len(entries) == 30, len(entries)
    return Collection(
        title="Living Field",
        kind="Voids",
        deck="Thirty protected, generative, and forbidden voids: a negative anatomy for the living field.",
        entries=entries,
    )


first = Collection(
    title="First Collection",
    kind="Aphorisms",
    deck="Eight brief forms on style, reality, solitude, and the deed.",
    entries=[
        Entry("Style is topology."),
        Entry("A life made of art is an art made of life."),
        Entry("The times that I thought I was alone, I was accompanied by myself."),
        Entry("Loneliness is situational."),
        Entry("There are no transcendences, only transcendence."),
        Entry("The horizon is a vertical."),
        Entry("Idiosyncrasy is the signature of style."),
        Entry("The body grounds. Facticity governs. The deed resumes."),
    ],
)


collections: list[Collection] = [
    first,
    *parse_cycles(),
    fixed_collection(
        "RASe Aphorisms — Cycle4 The House Rule of Distance.txt",
        "The House Rule of Distance",
        "Aphorisms",
        "A distance is not a subject. A threshold is not a finding. A neighbourhood is not a kinship. A rank is not jurisdiction.",
        32,
        last=32,
    ),
    fixed_collection(
        "RASe Topologies — Invariant Topologies Series(1).txt",
        "Invariant Topologies",
        "Topologies",
        "Constitutional topology stated as twenty-four readable units.",
        24,
    ),
    fixed_collection(
        "RASe Aporias — System Living Map Package(1).txt",
        "System Living Map",
        "Aporias",
        "Necessary poles in the living architecture whose premature collapse would destroy information.",
        24,
        exclude_zero=True,
    ),
    fixed_collection(
        "RASe Aporias — Distance RD Package(1).txt",
        "Distance",
        "Aporias",
        "Fourteen relations in which both poles must remain jointly available.",
        14,
    ),
    fixed_collection(
        "RASe Aporias — Series1 Structure and Resonance.txt",
        "Structure & Resonance",
        "Aporias",
        "Six open relations sharpened by structural and semantic evidence.",
        6,
    ),
    fixed_collection(
        "RASe Metas — Series1 Structure and Resonance.txt",
        "Structure & Resonance",
        "Metas",
        "Eight rules governing how structural and semantic results may be reported.",
        8,
    ),
    fixed_collection(
        "RASe Metas — Distance Retrieval Package(1).txt",
        "Distance Retrieval",
        "Metas",
        "Twelve propositions on attention governance, thresholds, exclusion, and refusal.",
        12,
    ),
    fixed_collection(
        "RASe Koans — Series1 Cross-Cycle Seams.txt",
        "Cross-Cycle Seams",
        "Koans",
        "Nine seams between structural census and semantic resonance.",
        9,
    ),
    parse_rhizome(),
    *[parse_aphorism_series(series) for series in range(3, 10)],
    fixed_collection(
        "RASe Aporias — Living Field Package(1).txt",
        "Living Field",
        "Aporias",
        "Six living formulations in which recurrence remains distinct from identity and resonance from relation.",
        6,
    ),
    parse_living_voids(),
    fixed_collection(
        "RASe Voids — Protected Voids Series(1).txt",
        "Protected Voids",
        "Voids",
        "Sixteen absences that should not be filled: the system's negative anatomy.",
        16,
    ),
    parse_aphorism_series(10),
    fixed_collection(
        "RASe Metas — Living Field Elevated Package(1).txt",
        "The Living Field — Elevated",
        "Metas",
        "Eight elevated metas joining instrument, boundary, negation, source, disagreement, and limit to the living field.",
        8,
    ),
    fixed_collection(
        "RASe Metas — Derived Constitutional Package(1).txt",
        "Derived Constitutional Metas",
        "Metas",
        "Fifteen propositions on effectful edges, typed remainder, refusal, reachability, lifecycle, and protected voids.",
        15,
    ),
]


total = sum(len(collection.entries) for collection in collections)
assert len(collections) == 29, len(collections)
assert total == 786, total

normalized_seen: dict[str, tuple[str, int]] = {}
for collection in collections[:16]:
    for position, entry in enumerate(collection.entries, 1):
        normalized = re.sub(r"\s+", " ", entry.text).strip().casefold()
        normalized_seen.setdefault(normalized, (collection.title, position))
for collection in collections[16:]:
    for position, entry in enumerate(collection.entries, 1):
        normalized = re.sub(r"\s+", " ", entry.text).strip().casefold()
        if normalized in normalized_seen:
            other = normalized_seen[normalized]
            raise AssertionError(
                f"Exact duplicate between {other} and {(collection.title, position)}"
            )
        normalized_seen[normalized] = (collection.title, position)


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def collection_toc(index: int, collection: Collection) -> str:
    return f"""
      <a class="contents-card" href="#collection-{index:02d}">
        <span class="contents-number">{index:02d}</span>
        <span class="contents-copy">
          <strong>{esc(collection.title)}</strong>
          <small>{esc(collection.kind)} · {len(collection.entries)} forms</small>
        </span>
        <span class="contents-arrow" aria-hidden="true">↘</span>
      </a>"""


def entry_html(collection_index: int, entry_index: int, entry: Entry) -> str:
    entry_id = f"c{collection_index:02d}-{entry_index:03d}"
    title = f'<h3>{esc(entry.title)}</h3>' if entry.title else ""
    part = f'<span class="part">{esc(entry.part)}</span>' if entry.part else ""
    density = " entry--long" if len(entry.text) > 260 else (" entry--medium" if len(entry.text) > 140 else "")
    return f"""
        <article class="entry{density}" id="{entry_id}">
          <div class="entry-rail">
            <a href="#{entry_id}" aria-label="Permanent link to {collection_index}.{entry_index}">
              {collection_index:02d}.{entry_index:02d}
            </a>
            {part}
          </div>
          <div class="entry-copy">
            {title}
            <p>{esc(entry.text)}</p>
          </div>
        </article>"""


def collection_html(index: int, collection: Collection) -> str:
    entries = "".join(
        entry_html(index, entry_index, entry)
        for entry_index, entry in enumerate(collection.entries, 1)
    )
    return f"""
    <section class="collection" id="collection-{index:02d}">
      <header class="collection-header">
        <div class="collection-folio">{index:02d}</div>
        <div class="collection-heading">
          <p>{esc(collection.kind)} · {len(collection.entries)} forms</p>
          <h2>{esc(collection.title)}</h2>
          <div class="collection-deck">{esc(collection.deck)}</div>
        </div>
        <a class="to-contents" href="#contents">Contents ↑</a>
      </header>
      <div class="collection-entries">
        {entries}
      </div>
    </section>"""


toc = "".join(collection_toc(index, collection) for index, collection in enumerate(collections, 1))
body = "".join(collection_html(index, collection) for index, collection in enumerate(collections, 1))


document = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <meta
      name="description"
      content="Seven hundred four aphorisms, topologies, aporias, metas, koans, and voids by Edgar E Delacruz."
    />
    <meta name="theme-color" content="#f3f0e8" />
    <title>• AntiGod_ : ⁻⁻NotGod • {{Aphorisms, Aporias, &amp; Metas}}.</title>
    <style>
      :root {{
        color-scheme: light;
        --paper: #f3f0e8;
        --ink: #151515;
        --muted: #68645d;
        --line: #c9c3b8;
        --signal: #e14424;
        --blue: #1938d1;
        --max: 92rem;
      }}

      * {{ box-sizing: border-box; }}
      html {{ scroll-behavior: smooth; }}

      body {{
        margin: 0;
        background:
          linear-gradient(90deg, transparent 0 76%, rgba(25, 56, 209, 0.025) 76% 100%),
          var(--paper);
        color: var(--ink);
        font-family: Georgia, "Times New Roman", serif;
        font-size: 18px;
        line-height: 1.5;
        -webkit-font-smoothing: antialiased;
      }}

      a {{ color: inherit; }}
      a:focus-visible {{ outline: 3px solid var(--blue); outline-offset: 4px; }}

      .skip-link {{
        position: fixed;
        top: 0;
        left: 1rem;
        z-index: 30;
        padding: 0.65rem 1rem;
        background: var(--ink);
        color: var(--paper);
        transform: translateY(-120%);
      }}

      .skip-link:focus {{ transform: translateY(0); }}

      .page {{
        width: min(100%, var(--max));
        margin: 0 auto;
        border-inline: 1px solid var(--line);
      }}

      .masthead {{
        display: grid;
        grid-template-columns: 9rem 1fr auto;
        min-height: 8rem;
        border-bottom: 1px solid var(--line);
      }}

      .mark {{
        display: grid;
        place-items: center;
        border-right: 1px solid var(--line);
        background: var(--signal);
        color: #fff9ef;
        font-family: Arial, Helvetica, sans-serif;
        font-weight: 800;
        letter-spacing: -0.04em;
        text-decoration: none;
      }}

      .title-block {{
        display: flex;
        align-items: center;
        padding: 1.25rem 2rem;
      }}

      h1 {{
        margin: 0;
        font-family: Arial, Helvetica, sans-serif;
        font-size: clamp(1.55rem, 3.3vw, 3.45rem);
        font-weight: 800;
        line-height: 0.96;
        letter-spacing: -0.055em;
        text-transform: none;
      }}

      h1 span {{ display: block; }}

      .edition {{
        display: flex;
        align-items: flex-end;
        padding: 1.35rem 1.7rem;
        border-left: 1px solid var(--line);
        color: var(--muted);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 0.78rem;
        line-height: 1.4;
        letter-spacing: 0.11em;
        text-align: right;
        text-transform: uppercase;
      }}

      .opening {{
        display: grid;
        grid-template-columns: 9rem 1fr;
        min-height: 63vh;
        border-bottom: 1px solid var(--line);
      }}

      .vertical-label {{
        padding: 2rem 1.2rem;
        border-right: 1px solid var(--line);
        color: var(--muted);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 0.75rem;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        writing-mode: vertical-rl;
        transform: rotate(180deg);
      }}

      .opening-copy {{
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        gap: 5rem;
        padding: clamp(2rem, 7vw, 7rem);
      }}

      .opening blockquote {{
        max-width: 16ch;
        margin: 0;
        font-size: clamp(3.1rem, 7.9vw, 8rem);
        line-height: 0.96;
        letter-spacing: -0.057em;
      }}

      .opening em {{
        color: var(--blue);
        font-weight: 400;
      }}

      .opening-meta {{
        display: flex;
        justify-content: space-between;
        gap: 1rem;
        color: var(--muted);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 0.78rem;
        letter-spacing: 0.11em;
        text-transform: uppercase;
      }}

      .contents {{
        padding: clamp(2rem, 5vw, 5rem);
        border-bottom: 1px solid var(--line);
        scroll-margin-top: 1rem;
      }}

      .section-label {{
        margin: 0 0 2rem;
        color: var(--muted);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 0.78rem;
        letter-spacing: 0.13em;
        text-transform: uppercase;
      }}

      .contents-grid {{
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        border-top: 1px solid var(--line);
        border-left: 1px solid var(--line);
      }}

      .contents-card {{
        display: grid;
        grid-template-columns: 3.2rem 1fr auto;
        gap: 1rem;
        align-items: center;
        min-height: 7.4rem;
        padding: 1rem 1.2rem;
        border-right: 1px solid var(--line);
        border-bottom: 1px solid var(--line);
        text-decoration: none;
        transition: background-color 150ms ease, color 150ms ease;
      }}

      .contents-card:hover {{
        background: var(--ink);
        color: var(--paper);
      }}

      .contents-number,
      .contents-copy small,
      .contents-arrow {{
        font-family: Arial, Helvetica, sans-serif;
      }}

      .contents-number {{
        color: var(--signal);
        font-size: 0.78rem;
        font-weight: 700;
      }}

      .contents-copy {{
        display: grid;
        gap: 0.35rem;
      }}

      .contents-copy strong {{
        font-size: clamp(1.15rem, 2vw, 1.55rem);
        font-weight: 400;
        line-height: 1.1;
      }}

      .contents-copy small {{
        color: var(--muted);
        font-size: 0.72rem;
        letter-spacing: 0.08em;
        text-transform: uppercase;
      }}

      .contents-card:hover .contents-copy small {{ color: #c8c5bd; }}
      .contents-arrow {{ font-size: 1.1rem; }}

      .collection {{ scroll-margin-top: 1rem; }}

      .collection-header {{
        display: grid;
        grid-template-columns: 9rem minmax(0, 1fr) auto;
        min-height: 21rem;
        border-bottom: 1px solid var(--line);
      }}

      .collection-folio {{
        display: flex;
        align-items: flex-start;
        justify-content: center;
        padding-top: 2rem;
        border-right: 1px solid var(--line);
        color: var(--signal);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 1rem;
        font-weight: 700;
      }}

      .collection-heading {{
        display: flex;
        flex-direction: column;
        justify-content: flex-end;
        padding: clamp(2rem, 5vw, 5rem);
      }}

      .collection-heading > p {{
        margin: 0 0 1rem;
        color: var(--muted);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 0.75rem;
        letter-spacing: 0.13em;
        text-transform: uppercase;
      }}

      .collection-heading h2 {{
        max-width: 16ch;
        margin: 0;
        font-size: clamp(3.2rem, 7vw, 7rem);
        font-weight: 400;
        line-height: 0.88;
        letter-spacing: -0.06em;
      }}

      .collection-deck {{
        max-width: 58ch;
        margin-top: 1.5rem;
        color: var(--muted);
        font-size: 1rem;
      }}

      .to-contents {{
        align-self: start;
        margin: 2rem;
        color: var(--muted);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 0.72rem;
        letter-spacing: 0.1em;
        text-decoration: none;
        text-transform: uppercase;
      }}

      .entry {{
        display: grid;
        grid-template-columns: 9rem minmax(0, 1fr);
        min-height: 28rem;
        border-bottom: 1px solid var(--line);
        scroll-margin-top: 1rem;
      }}

      .entry-rail {{
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        gap: 1rem;
        padding: 1.8rem 1.1rem;
        border-right: 1px solid var(--line);
        color: var(--muted);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 0.72rem;
        letter-spacing: 0.1em;
        text-transform: uppercase;
      }}

      .entry-rail a {{ text-decoration: none; }}
      .entry-rail a:hover {{ color: var(--signal); }}
      .part {{ writing-mode: vertical-rl; transform: rotate(180deg); }}

      .entry-copy {{
        display: flex;
        flex-direction: column;
        justify-content: center;
        gap: 1.25rem;
        padding: clamp(2rem, 6vw, 6rem);
      }}

      .entry-copy h3 {{
        max-width: 42rem;
        margin: 0;
        color: var(--signal);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        line-height: 1.35;
        text-transform: uppercase;
      }}

      .entry-copy p {{
        max-width: 27ch;
        margin: 0;
        font-size: clamp(2.5rem, 5.8vw, 5.9rem);
        line-height: 1.01;
        letter-spacing: -0.048em;
      }}

      .entry--medium .entry-copy p {{
        max-width: 38ch;
        font-size: clamp(2.1rem, 4.5vw, 4.4rem);
        line-height: 1.05;
      }}

      .entry--long .entry-copy p {{
        max-width: 54ch;
        font-size: clamp(1.7rem, 3.4vw, 3.2rem);
        line-height: 1.12;
        letter-spacing: -0.035em;
      }}

      .collection:nth-of-type(3n + 1) .entry:nth-child(4n + 2) {{
        background: var(--blue);
        color: #fff;
      }}

      .collection:nth-of-type(3n + 1) .entry:nth-child(4n + 2) .entry-rail {{
        color: rgba(255, 255, 255, 0.7);
        border-color: rgba(255, 255, 255, 0.35);
      }}

      .collection:nth-of-type(3n + 1) .entry:nth-child(4n + 2) .entry-copy h3 {{
        color: #fff;
      }}

      .colophon {{
        display: grid;
        grid-template-columns: 9rem 1fr;
        min-height: 21rem;
        border-top: 1px solid var(--line);
      }}

      .colophon-pattern {{
        border-right: 1px solid var(--line);
        background: repeating-linear-gradient(
          -45deg,
          transparent,
          transparent 9px,
          var(--line) 9px,
          var(--line) 10px
        );
      }}

      .colophon-copy {{
        display: grid;
        grid-template-columns: 1fr auto;
        align-items: end;
        gap: 2rem;
        padding: clamp(2rem, 6vw, 6rem);
      }}

      .formula {{
        margin: 0;
        font-size: clamp(1.8rem, 4vw, 4rem);
        letter-spacing: -0.03em;
      }}

      .byline {{
        margin: 1.1rem 0 0;
        color: var(--muted);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 0.75rem;
        letter-spacing: 0.11em;
        text-transform: uppercase;
      }}

      .return {{
        color: var(--muted);
        font-family: Arial, Helvetica, sans-serif;
        font-size: 0.75rem;
        letter-spacing: 0.1em;
        text-decoration: none;
        text-transform: uppercase;
      }}

      @media (max-width: 760px) {{
        .masthead {{ grid-template-columns: 4.25rem 1fr; min-height: 6.4rem; }}
        .mark {{ font-size: 0.8rem; }}
        .title-block {{ padding: 1rem 1.1rem; }}
        .edition {{
          grid-column: 1 / -1;
          justify-content: flex-end;
          padding: 0.75rem 1rem;
          border-top: 1px solid var(--line);
          border-left: 0;
        }}
        .opening {{ grid-template-columns: 4.25rem 1fr; min-height: 70vh; }}
        .opening-copy {{ padding: 2.4rem 1.35rem; }}
        .opening blockquote {{ font-size: clamp(3rem, 15vw, 5.4rem); }}
        .opening-meta {{ flex-direction: column; }}
        .contents {{ padding: 2.4rem 1rem; }}
        .contents-grid {{ grid-template-columns: 1fr; }}
        .contents-card {{ min-height: 6.5rem; }}
        .collection-header {{ grid-template-columns: 4.25rem 1fr; min-height: 25rem; }}
        .collection-folio {{ padding-top: 1.5rem; }}
        .collection-heading {{ padding: 2.6rem 1.25rem; }}
        .collection-heading h2 {{ font-size: clamp(3rem, 14vw, 5rem); }}
        .to-contents {{ grid-column: 2; margin: 0 1.25rem 1.5rem; }}
        .entry {{ grid-template-columns: 4.25rem minmax(0, 1fr); min-height: 28rem; }}
        .entry-rail {{ padding: 1.3rem 0.65rem; }}
        .entry-copy {{ padding: 2.4rem 1.25rem; }}
        .entry-copy p {{ font-size: clamp(2.3rem, 11.5vw, 4.2rem); }}
        .entry--medium .entry-copy p {{ font-size: clamp(2rem, 9.5vw, 3.5rem); }}
        .entry--long .entry-copy p {{ font-size: clamp(1.65rem, 7.5vw, 2.65rem); }}
        .colophon {{ grid-template-columns: 4.25rem 1fr; }}
        .colophon-copy {{ grid-template-columns: 1fr; padding: 2.5rem 1.25rem; }}
      }}

      @media (prefers-reduced-motion: reduce) {{
        html {{ scroll-behavior: auto; }}
        * {{ transition: none !important; }}
      }}

      @media print {{
        .skip-link, .to-contents, .return {{ display: none; }}
        .page {{ border: 0; }}
        .entry {{ min-height: auto; break-inside: avoid; }}
        .entry-copy {{ padding-block: 2rem; }}
        .entry-copy p, .entry--medium .entry-copy p, .entry--long .entry-copy p {{
          font-size: 1.35rem;
        }}
      }}
    </style>
  </head>
  <body id="top">
    <a class="skip-link" href="#contents">Skip to contents</a>
    <div class="page">
      <header class="masthead">
        <a class="mark" href="#top" aria-label="Return home">AG:NG</a>
        <div class="title-block">
          <h1>
            <span>• AntiGod_ : ⁻⁻NotGod •</span>
            <span>{{Aphorisms, Aporias, &amp; Metas}}.</span>
          </h1>
        </div>
        <div class="edition">Edgar E Delacruz<br />Expanded edition</div>
      </header>

      <main>
        <section class="opening" aria-label="Opening aphorism">
          <div class="vertical-label">A brief form for a living thought</div>
          <div class="opening-copy">
            <blockquote>What appears must not replace what <em>lives.</em></blockquote>
            <div class="opening-meta">
              <span>{total} forms</span>
              <span>{len(collections)} collections</span>
              <span>Aphorisms · Topologies · Aporias · Metas · Koans · Voids</span>
            </div>
          </div>
        </section>

        <section class="contents" id="contents">
          <p class="section-label">Contents · Select a collection</p>
          <nav class="contents-grid" aria-label="Collection contents">{toc}
          </nav>
        </section>

        {body}
      </main>

      <footer class="colophon">
        <div class="colophon-pattern" aria-hidden="true"></div>
        <div class="colophon-copy">
          <div>
            <p class="formula">• AntiGod_ : ⁻⁻NotGod •</p>
            <p class="byline">{{Aphorisms, Aporias, &amp; Metas}}. · Edgar E Delacruz · {total} forms</p>
          </div>
          <a class="return" href="#top">Return to beginning ↑</a>
        </div>
      </footer>
    </div>
  </body>
</html>
"""


OUTPUT.write_text(document, encoding="utf-8")
print(f"Wrote {OUTPUT} with {len(collections)} collections and {total} forms.")
