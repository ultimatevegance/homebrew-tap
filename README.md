# Homebrew tap for LidOn

[LidOn](https://ultimatevegance.github.io/lidon/) keeps your Mac awake from the menu bar.
Requires macOS 14 or later on Apple silicon or Intel.

```sh
brew install --cask ultimatevegance/tap/lidon
```

If Homebrew asks for trust, review [the cask](Casks/lidon.rb), run
`brew trust --cask ultimatevegance/tap/lidon`, then retry the install.

Homebrew installs only `LidOn.app` from the [official releases](https://github.com/ultimatevegance/lidon/releases).
The universal app is Developer ID signed and notarized by Apple. Installation runs no
custom hooks and makes no power setting changes. The optional `lidon` command is
available in the app’s settings.

## Update

```sh
brew update
brew upgrade --cask ultimatevegance/tap/lidon
```

## Uninstall

Turn off Closed-Lid Awake, confirm normal sleep, and revoke any saved authorization
in LidOn’s settings before quitting. If you installed the optional command, remove
`~/.local/bin/lidon` only after checking that it is a symlink to LidOn’s CLI.

```sh
brew uninstall --cask ultimatevegance/tap/lidon
```

To remove LidOn’s saved preferences as well, add `--zap` to the uninstall
command. A normal upgrade preserves your settings.
