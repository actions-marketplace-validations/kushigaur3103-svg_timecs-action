# TimeCodeSecurity (`timecs`) — Zero-Install GitHub Action

Run deterministic Python SAST, Reachable SCA, Secrets, Container & IaC scanning directly inside your GitHub Actions runner — **zero local `pip install`**, **zero telemetry**, and **zero source code leaving your repository**.

## Quickstart (`.github/workflows/timecs.yml`)

```yaml
name: TimeCodeSecurity Scan
on: [push, pull_request]
permissions:
  security-events: write
  contents: read
jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: kushigaur3103-svg/timecs-action@v4.0.0
        with:
          path: "."
          sarif-file: "timecs.sarif"
