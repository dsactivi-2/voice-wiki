# AGENTS.md — voice-ai-wiki

Lokaler Offline-Snapshot der Soniox „Voice AI Wiki" (Konzeptgraph + 65 Seiten).
Zweck: Fachlichkeit und Fehlermodi für Voice-Agent-Entwurf und -Prompting.
Gilt nur in diesem Verzeichnis; übergeordnete Regeln stehen in `/Users/activi/AGENTS.md`.

**Repository:** `dsactivi-2/voice-wiki` (**public**) ist die Heimat dieses Projekts;
`origin` = <https://github.com/dsactivi-2/voice-wiki>. Dieses Repo ist öffentlich —
daher niemals Fremdtext (`data/pages/`) oder Secrets pushen.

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
- Nur Python-3-Stdlib (3.11+). Keine Test-Suite, kein Lint, kein Build definiert.
- Konsistenzcheck: `node_count` und `pages` in `data/MANIFEST.json` gegen `ls data/pages | wc -l`.

## Konventionen
- **Offline-first:** Nur `tools/sync.py` darf ins Netz. Alle Abfragen laufen über den lokalen Snapshot.
- **Generiertes nicht von Hand ändern:** `data/*` und `data/pages/*` sind Sync-Artefakte.
- **Fremdinhalt:** `data/pages/` (Seitenvolltext) bleibt gitignored — nicht committen, nicht weiterveröffentlichen.
  Der Index `data/wiki-graph.json` und die Skripte werden versioniert.
- `data/MANIFEST.json` nur über `sync.py` aktualisieren (hält Quelle + Datum fest).
- Neue abgeleitete Arbeitsmittel (z. B. Checklisten) nach `prompts/`, mit Quellverweis.

## Sicherheit und Grenzen
- Keine Secrets in Dateien oder Commits.
- **Kein `git push`** ohne ausdrückliche Freigabe; Commits bleiben lokal.
- Fremdtext nie als eigene Doku ausgeben; immer Quelle (`soniox.com/wiki/<id>`) nennen.

## Wofür nutzen (Routing)
- Voice-Agent-Prompt/Design → `prompts/voice-agent-prompt-checklist.md` + `voicewiki.py show ...`.
- Begriffs-/Architekturfragen (Turn-Taking, Latenz, Telefonie, Tool-Calling) → `voicewiki.py`.
- Exakter Code/API/Version → Context7 / LiveKit-Docs, nicht diese Wiki.
