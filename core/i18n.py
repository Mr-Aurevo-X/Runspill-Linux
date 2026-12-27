# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations
from suite_common.i18n_base import set_language as _set, language as _lang, t as _t

_STRINGS: dict[str, dict[str, str]] = {
    "page_logs": {"fr": "Journaux", "en": "Logs"},
    "page_temps": {"fr": "Températures", "en": "Temperatures"},
    "page_network": {"fr": "Réseau", "en": "Network"},
    "logs_intro": {
        "fr": "Fichiers logs Steam et traces Proton (compatdata), toutes bibliothèques.",
        "en": "Steam log files and Proton traces (compatdata), all libraries.",
    },
    "logs_howto": {
        "fr": "Si la liste est vide : monte le SSD, lance un jeu Proton une fois, ou vérifie le bandeau Steam ci-dessous.",
        "en": "If empty: mount SSD, run a Proton game once, or check Steam status below.",
    },
    "temps_intro": {
        "fr": "Températures de la machine (CPU, GPU, disques, carte mère), lues dans /sys/class/hwmon et /sys/class/thermal, et via nvidia-smi pour un GPU NVIDIA. Lecture seule.",
        "en": "Machine temperatures (CPU, GPU, disks, motherboard), read from /sys/class/hwmon and /sys/class/thermal, and through nvidia-smi for an NVIDIA GPU. Read-only.",
    },
    "network_intro": {
        "fr": "Ping ICMP vers un hôte depuis la machine hôte (pas depuis le sandbox Flatpak).",
        "en": "ICMP ping to a host from the real machine (not from the Flatpak sandbox).",
    },
    "host_probe_hint": {
        "fr": "Ces onglets exécutent des commandes sur l'hôte via flatpak-spawn. En dev hors Flatpak, elles s'exécutent directement.",
        "en": "These tabs run host commands via flatpak-spawn. Outside Flatpak dev mode, commands run directly.",
    },
    "probe_failed": {"fr": "Échec de la sonde hôte.", "en": "Host probe failed."},
    "no_sensor": {"fr": "Aucun capteur de température trouvé.", "en": "No temperature sensor found."},
    "no_sensor_detail": {
        "fr": "Vérifiés : /sys/class/hwmon (processeur, disques, carte mère, carte graphique AMD/Intel), /sys/class/thermal (zones thermiques) et nvidia-smi (carte graphique NVIDIA).\nSur certaines cartes mères, les capteurs demandent un module du noyau (par exemple nct6683/nct6687 ou it87).",
        "en": "Checked: /sys/class/hwmon (CPU, disks, motherboard, AMD/Intel GPU), /sys/class/thermal (thermal zones) and nvidia-smi (NVIDIA GPU).\nOn some boards the motherboard sensors need a kernel module (for example nct6683/nct6687 or it87).",
    },
    "loading": {"fr": "Chargement…", "en": "Loading…"},
    "refresh": {"fr": "Actualiser", "en": "Refresh"},
    "ping": {"fr": "Ping", "en": "Ping"},
    "pinging": {"fr": "Ping en cours…", "en": "Pinging…"},
    "ping_failed": {"fr": "Échec du ping.", "en": "Ping failed."},
}


def set_language(lang: str) -> None:
    _set(lang)


def language() -> str:
    return _lang()


def t(key: str, **kwargs: object) -> str:
    code = _lang()
    entry = _STRINGS.get(key, {})
    if entry:
        text = entry.get(code) or entry.get("fr") or key
        return text.format(**kwargs) if kwargs else text
    return _t(key, **kwargs)
