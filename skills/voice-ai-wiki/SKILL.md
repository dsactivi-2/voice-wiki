---
name: voice-ai-wiki
description: Offline nachschlagen der Soniox „Voice AI Wiki" (65 Konzepte zu Speech-to-Text, Text-to-Speech, Voice Agents, Speech Translation, Audio Intelligence) über einen lokalen Snapshot. Nutze es für Fachlichkeit und Fehlermodi beim Entwurf, Konfigurieren oder Prompten von Voice-Agenten sowie für STT-/TTS-Fragen wie Turn-Taking, Latenz, Endpointing, Halluzinationen, Telefonie, Diarisierung. Nicht für API-, Config- oder Versions-Details — dafür Context7 bzw. die LiveKit-Docs.
---

# Voice AI Wiki (offline)

Konzeptnachschlagewerk für Voice-AI-Entwurf und -Prompting. Quelle ist der lokale
Snapshot dieses Repos (Konzeptgraph + 65 Seiten). Kein Ersatz für API-/Versionsdoku.

## Wann nutzen / wann nicht
- **Nutzen:** Begriffe klären, Fehlermodi sammeln, Design-Entscheidungen untermauern
  (Turn-Taking, Latenz, Endpointing, Tool-Calling, Telefonie, Mehrsprachigkeit).
- **Nicht nutzen:** exakte LiveKit-/Provider-Signaturen, Versionen, Preise — dafür
  Context7 / LiveKit-Docs. Inhalte sind Vendor-Content (Soniox), keine neutrale Spec.

## Voraussetzung
Alle Befehle im **Repo-Root** ausführen (zwei Ebenen über diesem Skill-Verzeichnis).
Die Seiten selbst sind gitignored — bei einem frischen Checkout einmal ziehen:

```bash
python3 tools/sync.py          # einmalig / zum Aktualisieren (einziger Netz-Zugriff)
```

## Befehle
```bash
python3 tools/voicewiki.py sections             # Abschnitte + Anzahl
python3 tools/voicewiki.py list --section "Voice Agents"
python3 tools/voicewiki.py show <id>            # ganze Seite
python3 tools/voicewiki.py related <id>         # Konzeptgraph-Nachbarn
python3 tools/voicewiki.py search "<term>"      # Volltext
```

## Themen → Konzept
| Frage | Konzept-id |
|---|---|
| Wann ist ein Turn zu Ende? | `turn-taking-barge-in`, `endpoint-detection` |
| Latenz verteilen | `voice-agent-latency-budget`, `speech-to-text-latency` |
| VAD vs. Endpointing | `vad-vs-endpointing-vs-turn-detection` |
| Architektur wählen | `voice-agent-architecture`, `speech-to-speech-models-vs-pipelines` |
| Tools im Agenten | `voice-agent-tool-calling` |
| Telefonie | `voice-agents-telephony`, `telephony-transcription` |
| STT-Fehler/Halluzination | `asr-hallucinations`, `word-error-rate`, `confidence-scores` |
| Vokabular/Format | `context-biasing`, `alphanumeric-transcription`, `inverse-text-normalization` |
| Mehrsprachig | `multilingual-voice-agents`, `code-switching-speech-recognition`, `language-identification` |
| Testen | `testing-voice-agents` |

## Arbeitsmittel in diesem Repo
- `prompts/voice-agent-prompt-checklist.md` — Prompt-/Design-Checkliste (Voice Agents).
- `prompts/stt-transcription-checklist.md` — STT-Auswahl- und Konfig-Checkliste.

## Projekt / Herkunft
- Repo (public): <https://github.com/dsactivi-2/voice-wiki>. Für Agenten: `AGENTS.md`
  (Befehle/Regeln), `HANDOVER.md` (Stand/Entscheidungen), `README.md` (Überblick).
- Quelle: Soniox „Voice AI Wiki": <https://soniox.com/wiki> · Graph `https://soniox.com/wiki-graph.json`.
- Stand und Hashes: `data/MANIFEST.json`. Fremdtext (`data/pages/`) wird nicht weitergegeben.
