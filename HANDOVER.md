# HANDOVER — voice-ai-wiki

Übergabe für Menschen und andere Agenten. Was das Projekt ist, was gebaut ist,
welche Entscheidungen gelten und wie man weitermacht.

## In einem Satz
Offline-Snapshot der **Soniox „Voice AI Wiki"** (Konzeptgraph + 65 Konzeptseiten)
mit Abfrage-Tooling, eigener Pi-Skill und zwei Checklisten — zur Fachlichkeit und
zu Fehlermodi beim Entwurf und **Prompting** von Voice-Agenten.

## Repo und Schutz
- **`dsactivi-2/voice-wiki`** (public), `origin` im lokalen Ordner `~/voice-ai-wiki`.
- **Ruleset „protect-main"** (`id 29924331`): kein Direkt-Push, PR-Pflicht,
  lineare Historie, kein Force-Push, kein Löschen. **Kein Bypass.**
- Aktiv: **CodeQL**, **Dependabot** (Alerts + Security Updates + Version Updates),
  **Secret Scanning + Push Protection**.

## Was gebaut ist (Stand)
| Pfad | Inhalt |
|---|---|
| `tools/sync.py` | einziger Netz-Zugriff: Graph + 65 Seiten → `data/pages/` |
| `tools/voicewiki.py` | Offline-Abfrage: `sections/list/show/related/search` |
| `data/wiki-graph.json`, `data/MANIFEST.json` | Index + Quelle/Datum/Hashes (versioniert) |
| `data/pages/*.md` | Seiten-Volltext — **lokal, gitignored** |
| `skills/voice-ai-wiki/SKILL.md` + `package.json` | eigene Pi-Skill + Paket |
| `prompts/voice-agent-prompt-checklist.md`, `prompts/stt-transcription-checklist.md` | abgeleitete Checklisten |
| `.github/workflows/ci.yml`, `.github/dependabot.yml`, `SECURITY.md` | CI/Sicherheit |
| `AGENTS.md`, `CLAUDE.md`, `HANDOVER.md`, `README.md`, `SECURITY.md`, `LICENSE`, `NOTICE` | Anweisungen/Doku/Recht |

## Wichtige Entscheidungen
1. **Fremdtext wird nicht versioniert** — `data/pages/` ist gitignored (Copyright/
   Weiterverbreitung offen). Nur Index + Tooling gehen auf GitHub.
2. **Offline-first:** Netz nur in `sync.py`; alle Abfragen laufen aus dem Snapshot.
3. **Eigene Skill statt fremde bearbeiten** — die konsumierenden Skills
   (`telesales-voice-agent-builder`, `voice-hormones-*`) werden **nicht** editiert.
4. **Keine Sperren im Home-Repo** (bewusst, außerhalb dieses Projekts).

## Wie man weitermacht
```bash
python3 tools/sync.py                 # Quelle aktualisieren (dann data/* committen)
ruff check tools/ && pip-audit                        # Lint + Dependencies
gitleaks git . && gitleaks dir .                      # Secret-Scan (Historie + Arbeitsverzeichnis)
git switch -c meine-aenderung && git commit && git push -u origin HEAD
gh pr create --fill && gh pr merge --squash         # main ist geschützt
```
Frischer Clone: **erst** `python3 tools/sync.py` (die Seiten fehlen sonst).

## Offene Punkte / Ideen
- Optionaler Retrieval-Layer über die Skill (teils vorhanden via `voicewiki.py`).
- STT-Checkliste (27 Seiten) könnte weiter verdichtet werden.
- Code-Graph (`graphify update .`) ist lokal, nicht in CI — bei Bedarf ergänzen.
- `data/wiki-graph.json` periodisch aktualisieren (Quelle ändert sich).
