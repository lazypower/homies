# Homies

My dotfiles, managed with [chezmoi](https://www.chezmoi.io).

## What's in here

- Shell config (zsh, starship, atuin, direnv, zoxide)
- Neovim (NvChad-based)
- Tmux + TPM (pulled via chezmoiexternal)
- Git config + helpers
- Terminal emulator configs (ghostty, kitty)
- Hyprland/Wayland configs (Linux only, currently dormant)
- Brewfile and flatpak bootstrap scripts
- Topgrade config

## Multi-machine setup

Configs are templated for multiple machines: personal macOS, work macOS, Linux.
On first init, chezmoi prompts for machine role, work email if applicable, and
the capability flags that say what the host is for:

| Flag | Adds |
| --- | --- |
| `creative` | Final Cut Pro, Logic Pro |
| `gamedev` | Unity Hub, Blender, the Unity CLI hook in `.zshrc` |

Flags live in `~/.config/chezmoi/chezmoi.yaml` and are asked once. Adding a flag
to `.chezmoi.yaml.tmpl` means re-running `chezmoi init` on each host to be
prompted; until then that host reads the flag as false.

## Quick start

```
sh -c "$(curl -fsLS get.chezmoi.io)" -- init --apply https://github.com/lazypower/homies.git
```

Re-run `chezmoi init` to update machine-specific settings.

## Notes

These are my configs. Fork freely, but they're shaped for my workflow.
