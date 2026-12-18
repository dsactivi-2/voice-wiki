# STT-Checkliste — Spracherkennung konfigurieren und prüfen

Abgeleitet aus den 27 Seiten des Abschnitts **Speech-to-Text** des Snapshots
(`python3 tools/voicewiki.py list --section "Speech-to-Text"`).

Ein Arbeitsblatt für Auswahl **und** Konfiguration von STT — und für Prompt-Regeln,
die auf Transkript-Eigenheiten reagieren. Jede Zeile nennt die Quelle zum Nachlesen
(`python3 tools/voicewiki.py show <id>`).

## 1. Ergebnis-Typ und Betriebsmodus
- [ ] Streaming vs. Batch bewusst gewählt (Streaming für Dialog, Batch für Dateien). *(streaming-speech-recognition, real-time-vs-async-transcription)*
- [ ] Umgang mit **Partial vs. Final** festgelegt: reagiert die Logik nur auf Finals? *(partial-vs-final-results → „Safe use of partial results")*
- [ ] Partials nie als endgültigen Text weiterverarbeiten (ändert sich). *(partial-vs-final-results → „Why partial results change")*
- [ ] Turn-Ende sauber gesetzt (Streaming-Modus beenden, nicht hängen lassen). *(streaming-speech-recognition → „End the turn cleanly")*
- [ ] Konfiguration **vor** dem Audiostream senden. *(streaming-speech-recognition → „Send the configuration first")*

## 2. VAD, Endpointing, Turn-Detection
- [ ] Nicht allein auf Stille als Turn-Ende verlassen; linguistischen Kontext mitnehmen. *(endpoint-detection → „Combining silence with linguistic context")*
- [ ] Denkpausen nicht als Satzende werten. *(endpoint-detection → „Pauses mistaken for utterance endings")*
- [ ] Füllwörter/Backchannels („äh", „mm-hm") korrekt behandeln. *(endpoint-detection → „Handling filler words and backchannels")*
- [ ] Unterschied VAD / Endpointing / Turn-Detection klar (nicht verwechseln). *(vad-vs-endpointing-vs-turn-detection)*
- [ ] VAD-Fehlerquellen und Metriken kennen (Falsch-Positiv/Negativ). *(voice-activity-detection → „Sources of VAD error / Evaluation measures")*

## 3. Genauigkeit und Fehlerbilder
- [ ] WER nicht als „Accuracy" lesen; Anzeige-/Zählgrenzen kennen. *(word-error-rate → „WER is not accuracy")*
- [ ] Über WER hinaus bewerten: Namen, Zahlen, Entitäten, Formatierung. *(beyond-wer)*
- [ ] Halluzinationen aktiv adressieren: Stille/Noise/Musik als Wörter, Wiederholungen. *(asr-hallucinations)*
- [ ] Confidence-Scores nur kalibriert verwenden; Schwellen praktisch prüfen. *(confidence-scores)*
- [ ] Referenz-Transkripte selbst prüfen (Fehler in der Referenz verfälschen WER). *(beyond-wer → „Errors in reference transcripts")*

## 4. Domänen-Vokabular und Formatierung
- [ ] Custom Vocabulary / **Context Biasing** gesetzt (Produkt-/Markennamen, Fachbegriffe). *(context-biasing)*
- [ ] Bias nicht überziehen (übermäßige Bias erzeugt Falschtreffer). *(context-biasing → „Avoiding excessive bias")*
- [ ] Alphanumerik gesondert behandeln: Telefonnummern, IDs, E-Mail, Beträge, Datum/Zeit. *(alphanumeric-transcription)*
- [ ] Punktuierung/Groß-/Kleinschreibung und **ITN** (Zahlen → Ziffern) geregelt. *(inverse-text-normalization)*
- [ ] Domänen-Formatierung (z. B. Beträge, Datumsformat) definiert. *(inverse-text-normalization → „Domain formatting")*

## 5. Audio und Kanal
- [ ] Eingabeformat geprüft: Samplerate, Bittiefe, Codec, Kanäle. *(audio-formats-speech-recognition)*
- [ ] Telefonie-Fall: 8 kHz Narrowband, Codec-Verzerrung, Paketverlust, Mono/Split. *(telephony-transcription)*
- [ ] Echo, Wartemusik, Töne (DTMF) ausgefiltert/behandelt. *(telephony-transcription → „Echo, hold music, and tones")*
- [ ] Rauschen/Fernfeld/Überlappung eingeplant (Noise-Robustheit). *(noisy-audio-transcription)*

## 6. Mehrsprachig und Sprecher
- [ ] Language ID: feste Sprache vs. Erkennung; Fehlerquellen kennen. *(language-identification)*
- [ ] Code-Switching innerhalb einer Äußerung unterstützt bzw. benannte Grenze. *(code-switching-speech-recognition)*
- [ ] Per-Token-Sprachkennung und Transliteration/Skript beachtet. *(code-switching-speech-recognition → „Per-token language identification")*
- [ ] Diarisierung vs. Identifikation vs. Verifikation nicht verwechseln. *(diarization-vs-speaker-identification)*
- [ ] Online vs. Offline-Diarisierung passend gewählt. *(speaker-diarization → „Online vs offline")*

## 7. Zeitstempel und Nebenprodukte
- [ ] Word-Timestamps vs. Forced Alignment unterschieden. *(timestamps-forced-alignment)*
- [ ] Captions aus Timestamps (Cue-Länge/Timing) korrekt gebaut. *(captions-subtitles-srt-vtt, timestamps-forced-alignment → „Creating caption cues")*
- [ ] Timing-Fehler in schwierigem Audio eingeplant. *(timestamps-forced-alignment → „Timing errors in difficult audio")*

## 8. Latenz und Betrieb
- [ ] STT-Latenz separat budgetiert (nicht nur LLM/TTS). *(speech-to-text-latency)*
- [ ] Streaming-Rate = Aufnahme-Rate (nicht schneller/langsamer senden). *(streaming-speech-recognition → „Stream at the rate audio is captured")*
- [ ] Wörter verarbeiten, sobald sie final werden (nicht auf Satzende warten). *(streaming-speech-recognition → „Receive words as they finalize")*
