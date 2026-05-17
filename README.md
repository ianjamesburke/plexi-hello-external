# plexi-hello-external

Proof-of-concept external Plexi app. Tests the full install-from-GitHub flow.

## Install

```
plexi install github:ianjamesburke/plexi-hello-external
```

## What it does

Displays "Hello from an external repo" in a pane. That's it. This validates that:

1. `plexi install github:<owner>/<repo>` clones and installs correctly
2. The manifest is parsed from a standalone repo (not bundled in the main PLEXI repo)
3. The app runs after install
