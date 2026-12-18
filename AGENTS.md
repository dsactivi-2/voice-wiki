# AGENTS.md — voice-ai-wiki

Lokaler Offline-Snapshot der Soniox „Voice AI Wiki" (Konzeptgraph + 65 Seiten).
Zweck: Fachlichkeit und Fehlermodi für Voice-Agent-Entwurf und -Prompting.
Gilt nur in diesem Verzeichnis; übergeordnete Regeln stehen in `/Users/activi/AGENTS.md`.

**Repository:** `dsactivi-2/voice-wiki` (**public**) ist die Heimat dieses Projekts;
`origin` = <https://github.com/dsactivi-2/voice-wiki>. Dieses Repo ist öffentlich —
daher niemals Fremdtext (`data/pages/`) oder Secrets pushen.

Einstieg für Claude Code: `CLAUDE.md`. Übergabe, Stand und Entscheidungen: `HANDOVER.md`.
`main` ist per Ruleset geschützt (PR-Pflicht, lineare Historie) — **kein Direkt-Push**.

## Was das ist (und was nicht)
- **Ist:** nachschlagbarer Konzept-/Fehlermodi-Korpus, offline, mit Konzeptgraph.
- **Ist nicht:** API-, Config- oder Versions-Doku. Für exakte LiveKit-/Provider-Signaturen
  Context7 bzw. die LiveKit-Docs nutzen. Inhalte sind Vendor-Content (Soniox), keine neutrale Spec.

## Befehle
```bash
python3 tools/sync.py                 # Quelle neu ziehen -> data/ (Netz nur hier)
python3 tools/sync.py --dry-run       # nur anzeigen
python3 tools/voicewiki.py sections            # Abschnitte
python3 tools/voicewiki.py list [--section X]  # Konzepte
python3 tools/voicewiki.py show <id>           # Seite
python3 tools/voicewiki.py related <id>        # Graph-Nachbarn
python3 tools/voicewiki.py search "<term>"     # Volltextsuche
```
- Nur Python-3-Stdlib (3.11+). Kein Build. Tests liegen in `tests/` (pytest).
- Konsistenzcheck: `python3 tools/check.py` (Graph ↔ MANIFEST, Seiten-Abdeckung, Anweisungsdateien).

## Checks und CI
Vor jedem PR lokal ausführen (in CI identisch, `.github/workflows/ci.yml`):
```bash
ruff check tools/ tests/              # Lint (CI pinnt ruff==0.17.8)
python -m compileall -q tools/        # Syntax
pytest -q                             # Unit-Tests (check.py, voicewiki.py)
pip-audit                             # Dependencies
gitleaks git . && gitleaks dir .      # Secret-Scan (Historie + Arbeitsverzeichnis)
python3 tools/check.py                # Konsistenz Graph <-> MANIFEST + Anweisungen
python3 tools/voicewiki.py sections   # Smoke-Test (offline)
```

**Regel: Anweisungen bleiben aktuell.** Wer ein **Skript** in `tools/` hinzufügt oder
umbenennt oder die Check-Liste ändert, passt `AGENTS.md` und `CLAUDE.md` im selben PR an.
`tools/check.py` erzwingt das (lokal + CI) und schlägt fehl, wenn
- `CLAUDE.md` die Zeile `@AGENTS.md` nicht enthält (sonst lädt Claude Code diese Datei nicht),
- ein CLI-**Skript** `tools/<name>.py` (mit `__main__`-Guard) in `AGENTS.md` fehlt.
Hilfsmodule ohne `__main__`-Guard sind ausgenommen.

GitHub zusätzlich: CodeQL, Dependabot (Alerts + Updates), Secret Scanning + Push Protection.

## Konventionen
- **Offline-first:** Nur `tools/sync.py` darf ins Netz. Alle Abfragen laufen über den lokalen Snapshot.
- **Generiertes nicht von Hand ändern:** `data/*` und `data/pages/*` sind Sync-Artefakte.
- **Fremdinhalt:** `data/pages/` (Seitenvolltext) bleibt gitignored — nicht committen, nicht weiterveröffentlichen.
  Der Index `data/wiki-graph.json` und die Skripte werden versioniert.
- `data/MANIFEST.json` nur über `sync.py` aktualisieren (hält Quelle + Datum fest).
- Neue abgeleitete Arbeitsmittel (z. B. Checklisten) nach `prompts/`, mit Quellverweis.

## Sicherheit und Grenzen
- Keine Secrets in Dateien oder Commits.
- **`main` ist geschützt:** Änderungen nur über einen Branch + PR (`gh pr merge --squash`),
  kein Direkt-Push, kein Force-Push.
- Fremdtext nie als eigene Doku ausgeben; immer Quelle (`soniox.com/wiki/<id>`) nennen.

## Wofür nutzen (Routing)
- **Reihenfolge:** erst `voicewiki.py related <id>` (engste Nachbarn zuerst), dann gezielt
  `show <id>`. Passende `<id>` via `voicewiki.py list [--section X]`. Nicht pauschal alle Seiten lesen.
- `show`/`search` brauchen `data/pages/` (nach `sync.py`); ohne Seiten meldet `search` nur „0 Treffer“ —
  das heißt nicht, dass der Begriff fehlt.
- Graphify indexiert dieses Repo als **Code**-Graph, nicht die Themenbeziehungen aus `data/wiki-graph.json`
  — für Themen-Nachbarn immer `voicewiki.py related`.
- Voice-Agent-Prompt/Design → `prompts/voice-agent-prompt-checklist.md` + `voicewiki.py show ...`.
- Begriffs-/Architekturfragen (Turn-Taking, Latenz, Telefonie, Tool-Calling) → `voicewiki.py`.
- Exakter Code/API/Version → Context7 / LiveKit-Docs, nicht diese Wiki.
