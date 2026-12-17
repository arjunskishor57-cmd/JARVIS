# HERMES AGENT — Installation & Integration Plan

**For owner approval. No installation or connection will happen until you approve.**

## 1. Current Status (verified, not claimed)

| Check | Result |
|-------|--------|
| Hermes executable on disk | **Found** — `hermes` v0.23.1 detected |
| ACP dependency check | **Passed** — `hermes acp --check` returned OK |
| Registered in JARVIS catalog | **Yes** — `hermes_agent` row exists |
| Registered in JARVIS runtime | **No** — not connected, not operational |
| Installed into JARVIS `.venv` | **No** — Hermes is standalone, not a Python package |

## 2. What Needs to Happen (installation plan)

Hermes is already installed on disk. No `pip install`, `npm install`, or Docker is needed. The plan is:

1. **Register** `hermes_agent` in JARVIS integration state as `installed` with evidence (`hermes --version`, `hermes acp --check`).
2. **Connect** through ACP — launch the Hermes ACP gateway and perform the ACP initialize handshake.
3. **Verify** a basic ACP task round-trip (e.g., "echo hello") to mark `operational`.
4. **Expose** a JARVIS action tool (`hermes_agent`) so Gemini can delegate tasks to Hermes through ACP.

## 3. Commands That Would Be Run (read-only verification first)

```
hermes --version                    # verify version (already done: v0.23.1)
hermes acp --check                  # verify ACP dependencies (already passed)
```

Connection step (requires your approval):
```
hermes acp --start                  # start the ACP gateway (local only)
hermes acp --handshake              # initialize ACP connection
```

## 4. Safety & Boundaries

- **No packages installed** — Hermes is already on disk.
- **No system settings changed** — ACP runs locally on your machine.
- **No remote accounts connected** — Hermes would use your existing model provider account (Nous Portal or compatible), configured separately.
- **No automatic execution** — Hermes would only be invoked when you explicitly request a task through JARVIS.
- **Owner approval required** — each step (register, connect, invoke) needs your consent.

## 5. What You Get After Approval

- JARVIS can route autonomous task requests to Hermes Agent through ACP.
- Real status tracking: `catalogued → installed → connected → available → invoked → executing → completed`.
- Clear success/failure reporting — never simulated.

---

**To approve:** Reply "Approve Hermes connection" and I'll proceed with registration and ACP connection testing.
