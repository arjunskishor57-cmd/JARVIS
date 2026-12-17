# Changelog

## [4.0.0] — 2026-12-07

**Release tracking version; `tested_release=false`.** This entry records implemented changes; it does **not** claim `PRODUCTION READY`, `VERIFIED`, a published official release, or a full real-user workflow. No source revision id invented (no git). No external update server. No API keys, secrets, local models, Ollama, paid services, unnecessary reinstalls.

### Added

- `core.version`: central `__version__`, `APP_VERSION`, build id, release date, `CONFIG_SCHEMA_VERSION`, `DATABASE_SCHEMA_VERSION`, honest `SOURCE_REVISION=None`.
- `core.release_manager`: 
  - timestamped verified zip backups + `BackupManifest` + `CHECKSUMS_NAME`
  - source + actions + core + GUI + provider/memory safe structure + docs + assets + config non-secret + integration records where safe
  - secret/credential/key/cache/temp/reproducible-download exclusions; `config/api_keys.json` never copied
  - SQLite read-only `.db` snapshot using `sqlite3.Connection.backup`, `-wal/-shm/-journal` excluded
  - `verify_backup`: CRC, SHA-256, size, required files + dirs, sensitive checks
  - `restore_drill` + `release_restore_drill`: isolated empty temp restore; source compile; focused regression; restored `SQLite PRAGMA integrity_check`; active project unchanged
  - `restore_approved`: explicit `approved=True`; only listed safe files; recovery point; no sensitive restore; no newer user data overwritten w/o approval; no complete-project replacement
  - source-based `create_release_package` + no standalone executable claim
  - `check_local_update` / `check_compatibility` / `apply_local_update`: manual local trusted package only; no remote server; no auto remote code; version checks; migration + breaking change + affected module + disk; `approved=True`; backup + test + rollback attempt
  - `diagnostic_report` + `startup_health`

### Changed

- Failed user commands when no backend handler / no live session now emit user-safe `ERR`, not silent drop. No claim request was delivered.
- **Repair** `Orchestrator.plan`. 
- Shared context + result validation + scrub hardening retained.
- **Do not claim** these are `VERIFIED`; tests are targeted, not full production verification.

### Known limitations

- `PARTIALLY READY`. No on-screen voice/full-GUI full real workflow; no real other provider key; no full semantic verification; no `VERIFIED` teams/workers/integrations; no game engines; no full video verification; no Windows Credential Manager migration; plaintext key at rest not re-encrypted; no memory/user-data migration; no external update source; no standalone exe; no full safe disaster restore of `config/api_keys.json`.
- Backup `config/api_keys.json` **not** included. **No key backup copied.**
- Source revision unknown; no git; no commit created.
- Required config scan finding remains unresolved.
