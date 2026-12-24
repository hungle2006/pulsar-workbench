# Build and verify Pulsar Workbench

The source is licensed under Apache-2.0, with third-party licenses preserved. Pulsar Workbench is a separate distribution, not an in-place update of any existing Pulse or DeskDive installation.

## Repository layout

| Path | Purpose |
| --- | --- |
| `src/bridge/` | Scoped Python MCP engine and approved operations |
| `src/native/engine/` | Complete native Rust engine (Cargo, source, tests, assets, upstream licenses) |
| `src/native/pulsar-native.patch` | Provenance: native changes against the pinned DeskDive source used to import the engine |
| `src/launcher/` | Windows GUI-subsystem launcher (Go, standard library only) |
| `src/plugin-template/` | Template for owner-local private plugin export |
| `build/` | Dependency pins, installer script and package license inventory |
| `tests/` | Source and compiled-runtime smoke tests |

## Windows build

Use the [Windows preview workflow](https://github.com/hungle2006/pulsar-workbench/actions/workflows/windows-preview.yml). It builds on a disposable GitHub-hosted Windows runner, not on a user's device. The source build is intentionally not run from inside the installed MCP engine.

The workflow builds from the checked-in native Rust engine. The original imported native tree was byte-for-byte identical at Git tree level to the pinned DeskDive commit plus the public patch; subsequent changes are in Git history; see [native source provenance](../src/native/README.md). It runs focused native tests, builds the Rust controller, pins the resulting executable hash into the bridge, packages Python with PyInstaller, builds the GUI launcher, verifies the official OpenAI Tunnel runtime archive and executable, builds an Inno Setup installer, and runs synthetic Windows smoke tests. Tool and dependency versions are documented in the workflow and requirements file.

The `BUILD_NATIVE_SHA256_REQUIRED` placeholder in the source is intentional: the native controller must not run with an unverified hash. The build fills this value from the new executable. Do not bypass the check.

## Release gate and limits

A successful build makes a candidate installer available to the maintainer as an Actions artifact. It does not automatically publish a release. The first unsigned developer preview was separately approved and published following package and checksum verification, with the interactive desktop and private tunnel limitations disclosed. Production readiness requires review of Windows controller behavior, permissions, private tunnel connection, and third-party license materials. The hosted smoke test does not use a real OpenAI account or exercise live desktop control. It is not a full security audit.

A preview installer may be unsigned until a verified publisher signing process exists. Do not disable SmartScreen, antivirus or local authorization controls for installation. Only an explicitly approved public release should be linked in the quick start.
