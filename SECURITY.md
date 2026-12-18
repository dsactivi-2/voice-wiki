# Security Policy

## Umfang
- **In scope:** das Tooling in `tools/` (`sync.py`, `voicewiki.py`), die Skill
  (`skills/voice-ai-wiki/`), CI-Konfiguration und Paket-Metadaten in diesem Repo.
- **Out of scope:** die Inhalte der „Voice AI Wiki" stammen von Drittanbietern
  (Soniox) und werden hier **nicht** mitgeliefert — siehe `NOTICE`.

## Melden
Bitte **privat** melden über die GitHub Security Advisories:
Repository → **Security** → **Report a vulnerability**.
Keine öffentlichen Issues für noch nicht behobene Schwachstellen.

## Hinweise
- Das Repo enthält **keine Secrets**; der Seiten-Volltext (`data/pages/`) wird
  nicht versioniert.
- Aktiviert auf GitHub: Secret Scanning + Push Protection, Dependabot
  (Alerts + Security Updates + Version Updates), CodeQL-Code-Scanning.
- Laufende Prüfungen in CI (`.github/workflows/ci.yml`): `ruff`,
  `pip-audit`, `gitleaks`, Python-Syntax und ein Offline-Smoke-Test.
