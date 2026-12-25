# TimeCodeSecurity (`timecs`)

<img width="1116" height="760" alt="TimeCodeSecurity terminal scan output" src="https://github.com/user-attachments/assets/7862bd1f-8ca8-4956-b142-fc5cf65a7a22" />

https://github.com/user-attachments/assets/e205c5ac-c443-4ded-8bf0-2b7794ca1c0c

Offline, zero-config Python security scanner combining **Python SAST**, **Cross-File Taint Analysis**, **Secrets Detection**, **Reachable SCA**, and **Container/IaC checks** in a single CLI.

- **Offline & Local:** `timecs scan` runs locally with no cloud uploads, no telemetry, and no external API calls. Verify it with your internet turned off.
- **Cross-File Taint Tracking:** Traces untrusted inputs across functions, class methods, modules, and frameworks (FastAPI, Django, Flask) with step-by-step proof paths.
- **Reachable SCA:** Flags vulnerable dependencies in `pyproject.toml`, `requirements.txt`, `poetry.lock`, and `uv.lock` that are actually imported in production code.
- **Opt-In Local CVE Sync:** Run `timecs update-db` whenever you want to refresh the local offline PyPI OSV advisory cache (~1.7 MB).
- **CI-Ready Outputs:** Terminal tables, JSON, CycloneDX SBOM, and native OASIS SARIF 2.1.0 for the GitHub Security tab.
- **IDE Support:** Companion VS Code extension (`timecs-security-engine`).

## Real-World Proof & Benchmark

- **EasyMLOps (`zhulei227/EasyMLOps`):** Detected a hardcoded API key (`CWE-798`) and an unparameterized SQL query (`CWE-89`). Both findings were confirmed by the maintainer and fixed in `v0.2.21`.
- **Benchmark: `django.nV` (`master`, 50 Python files):**

| Engine | Findings | Distinct CWEs | Tool status |
| --- | --- | --- | --- |
| TimeCodeSecurity | 32 | 7 | ok (exit 1 = vulnerabilities found) |
| Semgrep (`p/python` + `p/django` + `p/owasp-top-ten`) | 21 | 5 | ok (exit 0) |

- Shared by both: `CWE-20`, `CWE-89`, `CWE-601`
- Only TimeCodeSecurity: `CWE-78`, `CWE-117`, `CWE-798`, `CWE-862`
- Only Semgrep: `CWE-79`, `CWE-352`

*(Note: raw tool output counts. Individual findings from Semgrep's extra CWEs have not been manually triaged line by line here.)*

- **Low-Noise Verification:** Benchmarked across major open-source Python repos (`starlette`, `pydantic`, `werkzeug`, `urllib3`, `pip`, `ansible`). A prior `v5.2.5` check across 12 additional Python targets (`click`, `starlette`, `httpx`, `requests`, `full-stack-fastapi-template`, `jinja`, `ai-agent-template`, `fastapi_mcp`, `agent-memory`, `mlop`, `conversational-rag-chatbot`, `rag-fastapi-project`) completed with `0` unparseable files and `~43-72 MB` peak RSS.

## What's New in v5.3.0

- **Cross-File `CWE-94` Wrapper Tracking:** Extends cross-file caller taint tracking beyond bare variable names to wrapped dynamic imports like `__import__(name.strip())` and `importlib.import_module(f"plugins.{name}")`, while skipping constant allowlists and sanitizer helpers.
- **Deterministic `CWE-95` `eval`/`exec` Checks:** Replaces name-based f-string checks with constant/safe-type checks and flags dynamic `.format()` templates, non-constant arguments, or call/import/exec syntax.
- **`ProxyManager` Alias Resolution (`CWE-295`):** Resolves imported and locally aliased `urllib3.ProxyManager` / `proxy_from_url` calls so disabled TLS verification is not suppressed by localhost exemptions.
- **Earlier v5.2.5-to-v5.3.0 Hardening:** Merged false-positive reduction fixes across core CWE checks and expanded regression coverage, including running cleanly against `django.nV` (`32` findings across `7` CWEs).

<details>
<summary><strong>Earlier Release Highlights</strong></summary>

- **Compiled Wheel Reachability Packaging:** Included `sca_reachability` and `manifest_parser` in Cython-compiled wheel builds (keeping `packaging` optional) with an automated packaging import guard in CI.
- **Direct CLI Reachability:** Wired `refine_sca_findings_with_reachability` into `cli.py` so dormant SCA findings stay quiet under the `clean-default` policy.
- **Python 3.14-3.16 Syntax Rescue:** Token-safe normalization for PEP 750 `t-string`s (including native `TSTRING_START` tokens on Python 3.14+), PEP 695 `type` aliases, and lazy imports.
- **Stronger CLI Taint Recall (`CWE-95`):** Recognizes `os.sys.argv` alongside `sys.argv` as an untrusted CLI taint source.
- **Lower SQLi Noise (`CWE-89`):** Hardened SQLAlchemy foreign-key and literal-sequence guards to cut false positives while keeping tainted queries flagged.
- **Cleaner Parser & CLI Output:** Rejects embedded NUL bytes before syntax recovery, reports rescue provenance (`[RESCUED-SYNTAX-COMPAT]` / `[PARSE-SUMMARY]`), and separates analysis time from discovery time.

</details>

## Install & Run

Install or upgrade from [PyPI](https://pypi.org/project/timecs/):

```bash
pip install -U timecs
Run a scan on your repository:Bashtimecs scan .
Optional: sync the local PyPI OSV advisory cache or run full audit mode:Bashtimecs update-db
timecs scan --all .
Export SARIF or JSON output:Bashtimecs scan . --format sarif --output results.sarif
timecs scan . --format json --output results.json
Read the built-in CLI guide anytime:Bashtimecs guide
Full documentation and flags: INSTRUCTIONS_OF_TIMECS.mdGitHub Action SetupAdd this to your .github/workflows/security.yml:- uses: actions/checkout@v4
- uses: kushigaur3103-svg/timecs-action@v5.3.0
  with:
    path: .
Current LimitationsPython-focused right now.Does not model request-level authorization state, so BOLA/IDOR endpoints are out of scope (a common limit of static analysis).Privacy & Distribution NoteThe core analysis engine ships as compiled Cython binary wheels on PyPI for IP protection. Scanning runs locally on your machine or CI runner with no cloud uploads and no source code leaving your environment. (timecs update-db is strictly opt-in.)Feedback & IssuesFound a false positive, missed pattern, or bug?Open an issue in this repository with the CWE ID and a minimal code snippet.Join Discord for fast FP reports and feedback: https://discord.gg/yExkxmC4Ew
*(Benchmark numbers seedha tere `django.nV` showdown screenshot se liye hain[cite: 1].)*

---
