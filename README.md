# TimeCodeSecurity (`timecs`)

Offline, zero-config Python security scanner combining **Python SAST**, **Cross-File Taint Analysis**, **Secrets Detection**, and **Reachable SCA** in a single CLI.


https://github.com/user-attachments/assets/91d708d5-1300-441a-8aac-7283fb6f2d4c


- **Offline & Fast:** Runs locally with no cloud uploads, no telemetry, and no external API calls. You can verify it with your internet turned off.
- **Cross-File Taint Tracking:** Traces untrusted inputs across functions, modules, and frameworks (FastAPI, Django, Flask) with step-by-step proof paths.
- **Reachable SCA:** Flags vulnerable dependencies in `pyproject.toml` and `requirements.txt` that are actually imported in production code.
- **CI-Ready Outputs:** Supports terminal tables, JSON, CycloneDX SBOM, and native OASIS SARIF 2.1.0 for the GitHub Security tab.

## Install & Run

Install from PyPI:

```bash
pip install timecs==5.1.0
Upgrade to the latest release:

Bash
pip install -U timecs
Run a scan on your repository:

Bash
timecs scan .
Export SARIF or JSON output:

Bash
timecs scan . --format sarif -o results.sarif
timecs scan . --format json -o results.json
GitHub Action (5-Line Setup)
Add this step to your .github/workflows/security.yml:

YAML
- uses: actions/checkout@v4
- uses: kushigaur3103-svg/timecs-action@v5.1.0
  with:
    path: .
Real-World Proof & Low Noise
EasyMLOps (zhulei227/EasyMLOps): Detected a hardcoded API key (CWE-798) and an unparameterized SQL query (CWE-89). Both findings were confirmed by the maintainer and fixed in v0.2.21.

False-Positive Hardening: Continuously benchmarked against major open-source Python repos (starlette, pydantic, werkzeug, urllib3, pip, ansible) to keep noise low in real codebases.

Privacy & Distribution Note
The core analysis engine is distributed as compiled Cython binary wheels on PyPI for IP protection. It runs strictly offline on your local machine or CI runner, so your source code never leaves your environment.

Feedback & Issues
Found a false positive, missed pattern, or bug? Open an issue in this repository with the CWE ID and a minimal code snippet.  
