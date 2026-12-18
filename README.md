# voice-ai-wiki

Lokaler, offline abfragbarer Snapshot der **Soniox „Voice AI Wiki"** — Konzeptgraph
plus 65 Konzeptseiten zu Speech-to-Text, Text-to-Speech, Voice Agents, Speech
Translation, Audio Intelligence und Grundlagen.

**Zweck:** Fachlichkeit und Fehlermodi für den Entwurf und das Prompting von
Voice-Agenten — nachschlagen und zitieren ohne Netz.

**Nicht Zweck:** keine API- oder Versions-Doku. Für exakte LiveKit-/Provider-Signaturen
Context7 bzw. die LiveKit-Docs nutzen.

## Repository

Dieses Projekt gehört zu **diesem Repo**: <https://github.com/dsactivi-2/voice-wiki>
(`dsactivi-2/voice-wiki`, **public**). Der lokale Ordner `~/voice-ai-wiki` ist das
Arbeitsverzeichnis, `origin` zeigt auf das Repo.

Weil das Repo öffentlich ist, wird der Seiten-Volltext (`data/pages/`, Fremdinhalt
von Soniox) **bewusst nicht versioniert** — nur Index, Tooling und abgeleitete
Arbeitsmittel werden gepusht.

## Quelle und Attribution

- Wiki: <https://soniox.com/wiki> · Graph: <https://soniox.com/wiki/graph>
- Daten: <https://soniox.com/wiki-graph.json>, Seiten unter `https://soniox.com/wiki/<id>`
- Inhalte stammen von Soniox („By the Soniox team"). Kein Lizenzhinweis gefunden;
  Maßstab ist `robots.txt` (`Allow: /`, außer `/preview/`). **Der Volltext wird
  deshalb nicht versioniert** (`data/pages/` ist in `.gitignore`).

## Aufbau

```
tools/sync.py        Snapshot ziehen: Graph + alle Seiten -> data/pages/<id>.md
tools/voicewiki.py   Offline-Abfrage (list/sections/show/related/search)
data/wiki-graph.json Index (65 Knoten, 446 Kanten) - versioniert
data/MANIFEST.json   Quelle, Abrufdatum, Zähler, Hashes
data/pages/          Seiten-Volltext (lokal, gitignored)
prompts/             abgeleitete Arbeitsmittel (z. B. Prompt-Checkliste)
skills/voice-ai-wiki/  die Skill (Pi-Paket, package.json)
tests/                Unit-Tests (pytest) fuer tools/check.py und voicewiki.py
.github/             CI (ci.yml) und Dependabot
```

## Nutzung

```bash
python3 tools/sync.py                 # Snapshot holen/aktualisieren (--force, --dry-run)
python3 tools/voicewiki.py sections   # Abschnitte + Anzahl
python3 tools/voicewiki.py list --section "Voice Agents"
python3 tools/voicewiki.py show turn-taking-barge-in
python3 tools/voicewiki.py related voice-agent-latency-budget
python3 tools/voicewiki.py search "barge-in" --limit 5
```

Nach einem frischen `git clone` fehlt `data/pages/` (gitignored) — einmal
`python3 tools/sync.py` laufen lassen.

## Für Agenten und Übergabe
- `AGENTS.md` — verbindliche Anweisungen (Befehle, Konventionen, Grenzen).
- `CLAUDE.md` — Einstieg für Claude Code (verweist auf `AGENTS.md`).
- `HANDOVER.md` — Stand, Entscheidungen und wie man weitermacht.
- `skills/voice-ai-wiki/SKILL.md` — die Skill (als Pi-Paket, `package.json`).
- `SECURITY.md` — Meldeweg.

**Prüfungen** (lokal und in CI, `.github/workflows/ci.yml`): `ruff` (Lint),
`pytest` (Unit-Tests), `pip-audit` (Dependencies), `gitleaks` (Secret-Scan),
`tools/check.py` (Konsistenz Graph ↔ MANIFEST), Python-Syntax + Offline-Smoke-Test.
Auf GitHub zusätzlich aktiv: CodeQL, Dependabot, Secret Scanning + Push Protection.
`main` ist per Ruleset geschützt (nur über PR).

## Stand

Abrufdatum und Zähler stehen in `data/MANIFEST.json`. Die Wiki-Seiten sind mit
„Updated July 2, 2026" datiert; die Quelle kann sich jederzeit ändern.
