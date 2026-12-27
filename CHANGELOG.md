# Changelog — Runspill

## Unreleased

- Settings: changing page or language no longer overwrites what a page has just saved.

## 1.2.0 — 2026-12-13

First release from the standalone `Runspill-Linux` repository.

- Temperatures tab: reads `/sys/class/hwmon` (CPU, disks, motherboard), thermal zones as a fallback, and NVIDIA GPUs through `nvidia-smi`; clear message when no sensor exists.
- New app icon (SVG, with 128/256/512 px PNG).
- Sidebar: rows are always repainted (avoids drawing trails with GTK 4.24 GPU renderers).
- README: the app is marked as beta.
- Ping accepts only a host name or an IP address; large logs open quickly (end of file only).
- The update check (manual, or at startup if you turn it on; off by default) now looks at the
  releases of `Mr-Aurevo-X/Runspill-Linux`.
- GNOME 51 runtime. Licensed GPL-3.0-or-later; privacy, security and terms documents added.

## 1.1.1

Part of the former `linux-flatpak-suite` monorepo (not released separately).
