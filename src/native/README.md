# Native Rust engine

The [engine/](engine/) Rust source was imported from the exact baseline used by the first Windows developer preview: DeskDive upstream commit `d05fa9a9a4c071d33da37b86f848d7123b40ce1e` plus the reviewed [Pulsar patch](pulsar-native.patch).

Original imported tree Git object: `a7419c06fa25983c7f97c8552d3aaeeaaa1b4a47`.

Subsequent public branding changes are recorded in Git history. This tree contains the source itself (including Cargo manifests, assets and tests), not a binary or a placeholder. The native desktop and Island implementation is Rust; the MCP bridge currently remains Python and the launcher is Go. The copy retains upstream license files and attribution. See [root NOTICE](../../NOTICE), [licenses](../../licenses/) and the original [DeskDive project](https://github.com/lymvista/DeskDive). The source is imported independently of the user's installed Pulse system.
