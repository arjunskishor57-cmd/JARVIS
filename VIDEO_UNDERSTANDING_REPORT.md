# VIDEO_UNDERSTANDING_REPORT.md

**Mark-LVII JARVIS — Human-like Video Understanding System**

Generated: 2026-12-03
No Hermes Agent used. Gemini is the primary AI coordinator. All 33 internal workers preserved (IDs unchanged). GUI/HUD preserved. Gemini configuration & API keys preserved. No packages installed. No access-control / DRM / login bypass.

---

## 1. Objective

Build an advanced multimodal video understanding system reusing existing JARVIS architecture (not replacing it).

## 2. What is implemented

### New files
| File | Purpose |
|------|---------|
| `core/workers/video_understanding.py` | `VideoUnderstandingEngine` + `VideoUnderstanding`/`Scene`/`VideoEvent`; source detection; permitted acquisition; scene detection; adaptive frame sampling; audio extraction; transcript; Gemini multimodal; observed-vs-uncertain; chronological timeline; timestamped Q&A; worker collaboration mapping; `combine_with_workers`. |
| `actions/video_understanding.py` | Auto-discovered `video_understanding` tool (analyze/ask/timeline/scenes/workers); thread-safe `player` usage; honest outcome. |
| `gui/video_analysis_panel.py` | Self-contained Qt `VideoAnalysisPanel` section: URL input, local selection, Analyse, progress, timeline, timestamped findings, chat-with-video, export. Worker thread + signals. **Not wired into `window.py`** to avoid breaking the working layout; not visually verified. |
| `VIDEO_UNDERSTANDING_REPORT.md` | this file |

### Reused (no replacement, no duplicates)
`core.video_tools` (FFmpeg probe/extract_frames/extract_audio/trim/convert), `core.video_qa` (SQLite), `core.gemini` + `google.genai`, `actions.video_analyzer` (`_client`, `_file_part`, `_generate_json`, existing `analyze_video`, `ask`, `list`), `core.workers.orchestrator`/`executor`, `core.workers.router`, `core.workers.registry` (33 workers).

## 3. Capabilities implemented

**Video input**
- YouTube URLs + other supported video URLs (permitted download via `yt-dlp`; **no DRM/login/access bypass**; honest if blocked).
- Local video uploads; MP4, MOV, WebM, MKV, AVI, M4V, FLV, WMV, TS.
- Respects platform permissions/access restrictions; no paywall bypass.

**Human-like watching**
- Processes video frames **throughout** the video (not only a few screenshots).
- Detects scene changes (FFmpeg `scene` filter + OpenCV frame-difference).
- Samples additional frames at important events (motion peaks).
- Maintains chronological ordering; sorted timeline.
- Tracks visible objects/actions across scenes **where possible** (Gemini `visible_objects`/`actions_seen` + scene context).
- Analyses **audio alongside visual frames** (FFmpeg audio extraction + Gemini multimodal + transcript).
- Combines visual evidence + audio + transcript.
- Preserves timestamps for important events (mm:ss).
- **Distinguishes observed facts from uncertain interpretations** (`observed`, `confidence`, `uncertain_interpretations`).

**Human-like understanding** (via Gemini multimodal + evidence)
- What is happening; who/what is visible; actions; changes between scenes; what is said; relationship between events; important details visible but not spoken; before/after context (scene before/after).

**Video conversation** (`answer`)
- "Explain what happens at 02:35." (timestamp extraction `mm:ss`)
- "What happened before this scene?"
- "Describe the entire video."
- "Identify important events."
- "Explain the speaker's argument." (`speaker_argument`)
- "Compare two scenes."
- "Find where a particular event happens."
- Answers include timestamps + supporting evidence; honest if not in evidence.

**Worker collaboration** (existing workers; no duplicates; no Hermes; Gemini coordinator)
- `media_video_analysis` Video Analysis Worker — visual+audio analysis, scene detection, object/action tracking
- `edu_video_learning` Video Learning Worker — explanation, learning notes, chapters
- `intel_web_research` Web Research Worker — permitted supporting research
- `edu_notes` Notes Worker — structured notes/glossary/revision
- `media_subtitles` Subtitle & Translation Worker — translation (no separate Translation Worker ID in the 33; `media_subtitles`)
- `intel_data_analyst` Data Analyst — quantitative info when relevant
- `intel_verification` Verification & Quality Worker — verify conclusions against evidence; cannot self-approve
- `combine_with_workers()` invokes `core.workers.orchestrator` + combines results honestly.

**Technical**
- FFmpeg (`imageio_ffmpeg`/`core.video_tools.ffmpeg_exe`) for video/audio processing.
- OpenCV (`cv2`) for frame analysis + scene diff.
- Gemini multimodal via Gemini Files API (`client.files.upload`, `types.Part.from_uri`, `types.GenerateContentConfig(response_mime_type=application/json)`).
- Speech transcript via `youtube_transcript_api` (YouTube, when permitted) + Gemini transcript; speech-recognition-ready.
- Existing Playwright integration available for permitted browser interaction (not required).
- Performance: sequential processing, temp workspace, configurable `frame_budget`, `scene_sensitivity`, `max_duration_seconds`, `sequential`, memory caps for 8 GB; prefers cloud AI over large local models.
- Caches Gemini upload via `video_qa` (`_file_part`); `core.video_qa` stores video + Q&A.

**GUI/HUD**
- Self-contained `VideoAnalysisPanel`. Preserves existing interface; nothing removed. **Not wired into `window.py`; not visually verified.** Analysis results can also reach existing chat/content via `player.show_content`/`player.show_video` (thread-safe).

## 4. Worker registry verification

- Total workers: **33** (unchanged). Counts: Development 8, Game Development 7, Education 5, Media 5, Intelligence 8.
- Unique IDs: 33. All existing IDs preserved.
- No Hermes worker. No Hermes routing. No duplicate workers. No 34th worker added.
- Routing spot-checks: `analyze this video`→`media_video_analysis`, `edit my video`→`media_video_editing`, `teach me this chapter`→`edu_study_teacher`, `find information about this topic`→`intel_web_research`, `check this output`→`intel_verification`, `translate subtitles`→`media_subtitles`, `use hermes agent to analyze this video`→`media_video_analysis` (no hermes).
- `worker_ops` + `analyze_video` + `video_understanding` + `edit_video` + `video_player` all present (25 actions active).

## 5. Testing performed

**Synthetic permitted sample video** (no DRM/login; self-generated): 4s, two scenes (red 0–2s, blue 2–4s) + sine audio (440Hz), MP4. Created with bundled FFmpeg. Not a real human-scene video.

### Local pipeline (use_gemini=False) — PASSED
- duration=4.0s
- frames_processed=48, frames_sampled=9
- audio_processed=True (audio track extracted)
- scenes=2: `00:00-00:02`, `00:02-00:04`
- **scene change detected at 00:02**
- event `scene_change` at 00:02
- worker_assignments mapped to 7 existing worker IDs
- honest `gemini disabled`

### Full pipeline WITH real Gemini multimodal — PASSED (on synthetic sample)
- title="Color Display with Audio Tones"
- summary with timestamps
- **observed_facts**: `00:00` red screen + continuous tone; `00:02` transition to solid blue + different continuous tone
- **uncertain_interpretations**: "might be testing display colors or audio frequencies" (observed vs uncertain distinguished)
- audio_summary: continuous electronic tones varying in pitch between red/blue segments
- transcript_source=none (no speech in synthetic)
- 7 chronological events incl. scene_change at 00:02
- **Video Q&A** `What changes at 00:02?` → answered with observed facts + uncertain, timestamps `00:02`, evidence; ok=True
- no errors

### Compilation / integration — PASSED
- `core/workers/video_understanding.py`, `actions/video_understanding.py`, `gui/video_analysis_panel.py`, `main.py` all `py_compile` OK.
- `video_understanding` auto-discovered (25 actions).
- main.py imports unchanged; no GUI/HUD breakage; no Hermes.

## 6. Honest limitations

- **Not human-level understanding.** Demonstrated only on a **synthetic permitted test video**, not real-world complex scenes. No claim of human-level video understanding.
- "Track visible objects/actions across scenes **where possible**" — best-effort via Gemini + scene context, not guaranteed persistent object tracking.
- Audio analysis depends on audio track presence + Gemini multimodal + available transcript; no local Whisper installed (and none added).
- YouTube/URL access requires permitted access; `yt-dlp` used only for permitted downloads; DRM/login/paywall restrictions not bypassed; blocked content reported honestly.
- `transcript_source=none` when no clear speech / no permitted transcript.
- `combine_with_workers` invokes orchestrator but individual worker Gemini calls were not exhaustively verified in this run; base understanding still returned honestly.
- GUI panel created but **not visually verified** in a running Qt session; not wired into `window.py`. Action path verified.
- Real-world complex videos, non-English, long-form, large files need additional testing; `max_duration_seconds` + `frame_budget` recommended on 8 GB.
- `core.video_qa` persistence + Gemini 48h upload cache reused but not exhaustively tested.

## 7. Not changed / not done

- No Hermes install/uninstall; no use. No Hermes routing.
- No packages installed. No Windows/system changes. No GUI/HUD removal. No Gemini config change. No API keys exposed/printed/copied. No access-control/DRM/login bypass. No unrelated changes. Existing 33 workers + IDs preserved.

## 8. Recommended next

Embed `VideoAnalysisPanel` into `gui/window.py` in a verified Qt session; wire `video_understanding` results to `video_qa`; test a real permitted short video; verify worker collaboration end-to-end; add local Whisper only if separately approved.
