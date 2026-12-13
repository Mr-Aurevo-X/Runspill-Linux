# Runspill 1.1.1

First release from the standalone `Runspill-Linux` repository. Flatpak only: download
`io.github.mraurevox.runspill.flatpak`, check its SHA-256, then
`flatpak install --user -y ./io.github.mraurevox.runspill.flatpak` (needs `org.gnome.Platform//51` from Flathub).

Same application ID as before (`io.github.mraurevox.runspill`): your settings and data are kept.

## Changes

- Ping accepts only a host name or an IP address; large logs open quickly (end of file only).
- The update check (manual, or at startup if you turn it on; off by default) now looks at the
  releases of `Mr-Aurevo-X/Runspill-Linux`.
- GNOME 51 runtime. Licensed GPL-3.0-or-later; privacy, security and terms documents added.
