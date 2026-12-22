# TimeCodeSecurity (`timecs`)

<img width="1116" height="760" alt="Screenshot 2026-12-22 093550" src="https://github.com/user-attachments/assets/7862bd1f-8ca8-4956-b142-fc5cf65a7a22" />


https://github.com/user-attachments/assets/e205c5ac-c443-4ded-8bf0-2b7794ca1c0c



Offline, zero-config Python security scanner combining **Python SAST**, **Cross-File Taint Analysis**, **Secrets Detection**, **Reachable SCA**, and **Container/IaC checks** in a single CLI.

https://github.com/user-attachments/assets/91d708d5-1300-441a-8aac-7283fb6f2d4c

- **Offline & Fast:** `timecs scan` runs strictly locally with no cloud uploads, no telemetry, and no external API calls. You can verify it with your internet turned off.
- **Cross-File Taint Tracking:** Traces untrusted inputs across functions, class methods, modules, and frameworks (FastAPI, Django, Flask) with step-by-step proof paths.
- **Reachable SCA:** Flags vulnerable dependencies in `pyproject.toml`, `requirements.txt`, `poetry.lock`, and `uv.lock` that are actually imported in production code.
- **Opt-In Local CVE Sync:** Run `timecs update-db` whenever you want to refresh the local offline PyPI OSV advisory cache (~1.7 MB).
- **CI-Ready Outputs:** Supports terminal tables, JSON, CycloneDX SBOM, and native OASIS SARIF 2.1.0 for the GitHub Security tab.

## What's New in v5.2.4

- **Python 3.14-3.16 Syntax Rescue:** Token-safe normalization for PEP 750 `t-string`s (including native `TSTRING_START` tokens on Python 3.14+), PEP 695 `type` aliases, and lazy imports, with verified rescued ASTs included in cross-file analysis.
- **Stronger CLI Taint Recall (`CWE-95`):** Recognizes `os.sys.argv` alongside `sys.argv` as an untrusted CLI taint source, closing missed `eval()` and command/code execution paths.
- **Lower SQLi Noise (`CWE-89`):** Hardened SQLAlchemy foreign-key and literal-sequence guards to eliminate real-world false positives while keeping tainted queries loud.
- **Cleaner Parser & CLI Output:** Rejects embedded NUL bytes cleanly before syntax recovery, reports truthful rescue provenance (`[RESCUED-SYNTAX-COMPAT]` / `[PARSE-SUMMARY]`), clarifies import-level SCA reachability, and separates analysis time from discovery time.

## Install & Run

Install from PyPI:

```bash
pip install timecs
Upgrade to the latest release:Bashpip install -U timecs
Run a scan on your repository:Bashtimecs scan .
Optional: sync the latest offline PyPI OSV advisory cache or run full audit mode:Bashtimecs update-db
timecs scan --all .
Export SARIF or JSON output:Bashtimecs scan . --format sarif --output results.sarif
timecs scan . --format json --output results.json
Read the built-in CLI guide anytime in your terminal:Bashtimecs guide
Full documentation and flags: INSTRUCTIONS_OF_TIMECS.mdGitHub Action SetupAdd this to your .github/workflows/security.yml:- uses: actions/checkout@v4
- uses: kushigaur3103-svg/timecs-action@v5.2.4
  with:
    path: .
Real-World Proof & Low NoiseEasyMLOps (zhulei227/EasyMLOps): Detected a hardcoded API key (CWE-798) and an unparameterized SQL query (CWE-89). Both findings were confirmed by the maintainer and fixed in v0.2.21.False-Positive Hardening: Continuously benchmarked against major open-source Python repos (starlette, pydantic, werkzeug, urllib3, pip, ansible) to keep noise low in real codebases.Privacy & Distribution NoteThe core analysis engine is distributed as compiled Cython binary wheels on PyPI for IP protection. Scanning runs strictly offline on your local machine or CI runner, so your source code never leaves your environment.Feedback & IssuesFound a false positive, missed pattern, or bug? Open an issue in this repository with the CWE ID and a minimal code snippet.
---
