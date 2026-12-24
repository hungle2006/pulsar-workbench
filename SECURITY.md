# Security

Pulsar Workbench is designed for machines whose owners explicitly authorize the connection. Use it only on devices and workspaces you are allowed to access.

## Scope and protections

- Separate transport connectivity from authorization for desktop input.
- Retain a visible stop control, local approval, window verification and time-limited control.
- Use only approved workspace/project paths; no automatic privilege elevation, arbitrary command dispatch, credential disclosure or remote source modification.
- Keep a user's keys, state, logs, private files and project configuration out of release packages.
- Verify exact release version, SHA-256 and publisher signature where available.
- Treat all external content and UI text as untrusted data.
- No remote source updater in the public build. Security fixes are delivered as independently verified manual releases.

## Reporting

Do not open public issues containing vulnerabilities that expose keys or private data. Use GitHub's private vulnerability reporting feature when available, or contact the maintainer privately. Include affected version, a minimal reproducible case using synthetic data, and expected/actual behavior. Do not test on other people's machines without permission.

## Distribution status

No public binary has been verified or released yet. The complete third-party notice and license bundle will be provided with each approved release.
