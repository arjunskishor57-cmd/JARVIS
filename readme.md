# JARVIS / ARJUNA 4.0

A local-first, multi-agent AI desktop assistant built in Python, with 17 specialist teams, 33 internal workers, provider and credential controls, video/audio understanding, educational tools, game-project scaffolding, read-only security diagnostics, and backup/recovery utilities.

> **Verified scope:** Every feature listed below has been exercised by safe local tests. Structural/execution tests are not the same as full semantic verification, and this project is not yet production-ready.

---

## Working Features

### Multi-Agent Coordination and Orchestration

- **17 specialist teams and 17 team leads** with validated mappings to **33 canonical internal workers**.
- **All 33 workers** passed safe execution tests with output-key and type checks. None is claimed to be fully semantically verified.
- Real coordination entry points:
  - `execute_coordinated()`
  - `Orchestrator.plan()`
  - `Orchestrator.execute()`
  - `Orchestrator.progress`
  - Worker router and `WorkerExecutor`
- **Dependency handling**
  - Dependencies survive planning and execution.
  - Invalid dependency IDs, duplicate assignments, self-dependencies, and circular dependencies are rejected.
  - Failed upstream workers block dependent tasks.
  - Independent tasks can still complete.
  - Replanning and bounded retry are supported.
  - Task assignments and results are preserved in the task ledger.
- **Shared task context**
  - Per-worker context with namespaced keys.
  - Original objective, instructions, source material, and relevant dependency results.
  - Recursive secret scrubbing for API keys, passwords, and tokens.
  - Unrelated memory is not injected.
  - Failed dependencies are not treated as successful results.
- **Result validation**
  - Detects missing, invalid, or wrong-type output.
  - Detects empty summaries, failed execution, missing evidence, unsupported claims, contradictions, and self-`VERIFIED` claims.
  - Distinguishes structural checks from semantic verification.
- **Owner approval gate**
  - L2 actions require explicit owner confirmation.
  - `run_l2_without_confirm = false`.
- A real **Team 17 → Team 2 → Team 1 → Team 16** coordination chain was exercised with real worker entry points.

### Provider and Credential Management

- Provider catalog covers:
  **Gemini, OpenAI, Anthropic, Groq, Mistral, OpenRouter, DeepSeek, xAI, Together, Cerebras, and MiniMax.**
- Provider status, key-presence checks, capability reporting, routing candidates, and provider provenance reporting are implemented.
- **99 provider, credential, status-sync, and install-honesty tests passed with 0 failures.**
- **Gemini** is the only configured provider that has been exercised. Other providers remain configuration-ready only and were not live-tested.
- Secret redaction is recursive and preserves non-secret answer-key dictionaries.
- Windows secure credential storage uses `win32cred`; synthetic put/get/delete and redaction round-trips passed.
- Provider provenance is not guessed. Unproven provenance remains `UNKNOWN`.
- No API keys are included in this repository.

### Video and Audio Understanding

Tested with real local MP4 fixtures containing speech and visual content:

- Video metadata and file validation.
- Frame extraction and scene processing.
- Visible text and diagram/equation extraction on tested fixtures.
- Audio extraction and local Whisper transcription.
- Transcript timestamps.
- Video question answering grounded in extracted evidence.
- Educational content generated from analyzed video.
- Permitted local HTTP URL ingestion through `yt-dlp`.
- SQLite video-Q&A database integration.

Validated examples included equations such as `F = m * a`, `F = 6N`, and `4x + 2 = 18 → x = 4`.

Not claimed: arbitrary video formats, DRM/paywall/login-protected content, or complete visual understanding from frames alone.

### Education and Mathematics

- Study support including lesson/topic explanations and revision material.
- Question formats:
  - Multiple choice
  - Short answer
  - Long answer
  - Fill in the blank
  - True/false
  - Mathematical problems
  - Application questions
- Generated questions are labeled as study suggestions, not guaranteed exam questions.
- `answer_key` remains a dictionary and is preserved through validation.
- Independent mathematics verification with SymPy passed for:
  - `4x + 2 = 18 → 4`
  - `2x + 3 = 11 → 4`
  - `x² - 5x + 6 → 2, 3`
  - `3x - 7 = 14 → 7`
- Tested with Class 8–9 material, including a photosynthesis lesson fixture.
- Not claimed: complete Class 1–12 coverage.

### Game Development Support

- Worker roles exercised:
  - `game_director`
  - `game_programmer`
  - `game_3d`
  - `game_character`
  - `game_environment`
  - `game_physics`
  - `game_testing`
- Working game-project actions:
  - `game.create`
  - `game.validate`
  - `game.status`
  - `game.list`
- Generated and validated a real scaffold containing:
  - `project.godot`
  - `main.tscn`
  - `main.gd`
  - `player.gd`
  - `npc.gd`
- Scaffold validation returned `STRUCTURAL_OK`.

Not claimed: finished games, rendering, engine builds, exports, or executable artifacts. Godot, Blender, GIMP, Krita, and Audacity were not available as verified runtimes.

### Desktop Application Shell

- The real `JarvisUI` and `MainWindow` passed an **offscreen Qt runtime smoke test**.
- Verified behaviors:
  - Application startup and window construction
  - Main text input handling
  - Provider panel integration
  - Activity log transcript widget
  - 32 discovered action modules
  - Disconnected-backend error feedback
  - Graceful shutdown
- The displayed chat transcript is in-memory only. Saved session history is stored separately in `memory/long_term.json` and is excluded from this repository.

Not claimed: full on-screen visual acceptance or a complete real-voice user journey.

### Read-Only Security Diagnostics

Working read-only checks include:

- Project integrity check
- Secret scanning with synthetic test data
- Recursive secret redaction
- Dependency inspection
- Permission audit
- Microsoft Defender status check
- Firewall profile status check
- Backup checks
- Static code review
- Security report generation

These checks report findings rather than suppressing them. The current tree is **not a clean security audit**: unresolved integrity, dependency-advisory, secret-scan, and code-review findings remain. No Defender/Firewall settings or dependencies were changed during verification.

### Backup, Recovery, Versioning, and Safe Updates

- Version reporting for **ARJUNA 4.0.0** (`phase6-local`), config schema `1`, database schema `1`.
- Verified backup archive with:
  - Manifest
  - SHA-256 file hashes
  - CRC/archive integrity validation
- Isolated restore drill passed:
  - Restored files verified
  - Python compilation passed
  - Local tests passed
  - SQLite snapshot restored and checked
  - Active project remained unchanged
- Source-only release archive produced and verified.
- Update compatibility checks and approval gates implemented.
- A synthetic approved update and rollback drill passed using temporary fixture data.

Not claimed: production restore, production update, standalone executable packaging, or recovery of unrelated OS/user data.

### Database Integrity

- SQLite video-Q&A database path exercised.
- SQLite safe snapshot and isolated restore check passed as part of the backup drill.

---

## Verification Snapshot

| Area | Result |
|---|---|
| Teams / workers | 17 teams mapped; 33/33 workers passed structural execution checks |
| Provider, secret, status, install tests | 99 passed, 0 failed |
| Orchestration dependencies | Invalid, duplicate, circular, failed-upstream, retry, replan, and ledger tests passed |
| Real coordinated chain | Team 17 → Team 2 → Team 1 → Team 16 exercised |
| Video/audio | Real MP4 speech, scenes, frames, transcript timestamps, Q&A passed |
| Education/math | Question formats and independent SymPy checks passed |
| Game scaffolding | Project creation, validation, status, and listing passed |
| GUI | Offscreen startup, input, provider panel, error feedback, shutdown passed |
| Backup/restore | Verified backup and isolated restore drill passed |
| Update rollback | Synthetic approved update/rollback passed |

---

## Running the Application

Tested environment: Windows with Python 3.13.

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
C:\Users\user\Downloads\JARVIS\
│
├── README.md                 ← new GitHub README
├── .gitignore
├── LICENSE
├── AGENTS.md
├── CHANGELOG.md
├── requirements.txt
├── setup.py
├── main.py
├── ui.py
├── video_editor_app.py
├── AI_VERIFICATION_REPORT.md
├── NEW_INTEGRATIONS_REPORT.md
├── VIDEO_UNDERSTANDING_REPORT.md
├── HERMES_INSTALLATION_PLAN.md
│
├── actions/                  ← 37 action modules
├── agents/                   ← agent instruction files
├── config/
│   ├── __init__.py
│   └── jarvis.ico            ← no API keys
├── core/                     ← teams, workers, orchestrator, security, release tools
├── dashboard/                ← dashboard server and static files
├── games/                    ← empty, app creates projects here
├── gui/                      ← PyQt GUI modules
├── integrations/
│   └── whisper/
│       └── transcribe_wav.py
├── memory/
│   ├── __init__.py
│   ├── config_manager.py
│   ├── memory_manager.py
│   └── secret_store.py       ← code only, no user memory
├── plugins/                  ← plugin template and package init
├── providers/                ← provider and audio pipeline modules
├── reports/                  ← empty, ignored by Git
└── tests/
    └── playwright_test_page.html
