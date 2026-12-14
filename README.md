# TimeCodeSecurity (`timecs`)

Offline, zero-config Python security scanner combining **Python SAST**, **Cross-File Taint Analysis**, **Secrets Detection**, and **Reachable SCA** in a single CLI.

- **Offline & Fast:** Runs locally with no cloud uploads or external API calls.
- **Cross-File Taint Tracking:** Traces untrusted inputs across functions, modules, and frameworks (FastAPI, Django, Flask) with step-by-step proof graphs.
- **Reachable SCA:** Flags vulnerable dependencies in `pyproject.toml` and `requirements.txt` that are actually imported in production code.
- **CI-Ready Outputs:** Supports terminal tables, JSON, and SARIF 2.1.0.

## Install & Run

Install from PyPI:

```bash
pip install timecs
```

Upgrade to the latest release:

```bash
pip install -U timecs
```

Run a scan on your repository:

```bash
timecs scan .
```

Export JSON or SARIF output:

```bash
timecs scan . --format json --sarif results.sarif
```

## GitHub Action (5-Line Setup)

Add this step to your `.github/workflows/security.yml`:

```yaml
- uses: actions/checkout@v4
- uses: kushigaur3103-svg/timecs-action@main
  with:
    path: .
```

## Real-World Catches

- **EasyMLOps (`zhulei227/EasyMLOps`):** Detected a hardcoded API key (`CWE-798`) and an unparameterized SQL query (`CWE-89`). Both findings were confirmed by the maintainer and fixed in `v0.2.21`.

## Feedback & Issues

Found a false positive, missed pattern, or bug? Open an issue in this repository with the CWE ID and a minimal code snippet.
