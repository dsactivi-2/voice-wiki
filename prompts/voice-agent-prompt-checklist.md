# Prompt-Checkliste Voice Agent

Abgeleitet aus den 10 Seiten des Abschnitts **Voice Agents** des Snapshots
(`python3 tools/voicewiki.py list --section "Voice Agents"`).

Das ist **Fachlichkeit für Regeln**, kein Prompt-Text. Formulierung/Ton kommen aus
den Skills `voice-hormones-*` und `telesales-voice-agent-builder`. Jede Zeile nennt
die Quelle zum Nachlesen (`python3 tools/voicewiki.py show <id>`).

## Sprecherwechsel (turn-taking-barge-in)
- [ ] Nicht allein auf Stille reagieren — Pausen sind oft Denkpausen. End-of-Turn erst bei inhaltlicher Vollendung. *(turn-taking-barge-in → „Why silence alone is insufficient")*
- [ ] Backchannels („mm-hm", „ja", „okay") sind **kein** Redeanspruch → nicht unterbrechen/übergeben. *(Backchannels mistaken for turns)*
- [ ] Nachfragen statt raten bei halbfertigen Äußerungen (premature completion). *(Premature turn completion)*
- [ ] Bei Unterbrechung sofort aufhören zu sprechen und zuhören; nicht nach dem halben Satz weitermachen. *(Missed interruptions / False interruption detection)*

## Architektur/Erwartungen (voice-agent-architecture, what-is-a-voice-agent)
- [ ] Klarheit über den Pfad: Transport → Erkennung/Turn-Detection → Orchestrator → LLM → Synthese. *(voice-agent-architecture)*
- [ ] Entscheidung dokumentieren: kaskadiert vs. end-to-end (Steuerbarkeit vs. Natürlichkeit/Latenz). *(speech-to-speech-models-vs-pipelines)*
- [ ] Rückkopplung/Echo berücksichtigen (eigenes Audio im Mikrofon). *(voice-agent-architecture → Interruption and feedback handling)*

## Latenz (voice-agent-latency-budget)
- [ ] Antworten kurz halten — Token-Ausgabe ist Zeit. *(voice-agent-latency-budget)*
- [ ] Latenz je Stufe + überlappende Verarbeitung + Netz einplanen, nicht nur Modellzeit. *(Latency by processing stage / Network latency)*
- [ ] Teil- vs. Endresultate (partial vs final) bewusst nutzen. *(partial-vs-final-results)*

## Tool-Calling (voice-agent-tool-calling)
- [ ] Tools dem Modell **beschreiben** (Zweck + Parameter), nicht nur benennen. *(Describe the tools to the model)*
- [ ] Vor folgenreichen Aktionen **bestätigen lassen**. *(Confirmation before consequential actions)*
- [ ] Fehler-/Parameterfälle im Prompt abfangen (Tool schlägt fehl). *(Parameter errors and tool failures)*
- [ ] Tool-Latenz einkalkulieren (Ansage wie „einen Moment" statt Stille). *(Tool-call latency)*

## Telefonie (voice-agents-telephony)
- [ ] Codec-/Bandbreiteneffekte einplanen (8 kHz-Telefonie klingt anders). *(Effects of telephony codecs)*
- [ ] Signalisierung/Tasten (DTMF) und In-/Outbound getrennt bedenken. *(Telephone signaling and keypad input)*

## Mehrsprachig (multilingual-voice-agents)
- [ ] Sprachpolitik festlegen: feste Sprache vs. Erkennung, und Umgang mit Code-Switching. *(Fixed-language agents / Code-switching within an utterance)*
- [ ] Sprachwechsel und Quality-Unterschiede zwischen Sprachen benennen. *(Quality differences between languages)*

## Testen (testing-voice-agents)
- [ ] Einzelkomponenten testen (**und** ganze Gespräche simulieren). *(Test individual components / Simulate complete conversations)*
- [ ] Mit repräsentativem Audio testen, nicht nur Skript-Text. *(Test with representative audio)*
- [ ] Timing **und** Inhalt prüfen; Task-Completion in Produktion messen. *(Test timing and response content / Measure task completion in production)*
