# Audit — Runspill-Linux

Dépôt autonome tiré de `apps/runspill` du monorepo `linux-flatpak-suite` (branche
`verif/linux-audit`, 2026-12-13) avec son historique (`git subtree split`). Le code partagé
(`infra/suite_common`) et le kit Uni-UI (`ui_kit/`) sont copiés dans le dépôt.

## Changements à la séparation

- `suite_common/` copié depuis `infra/suite_common` ; le manifest ne référence plus `../../infra`.
- Vérification des mises à jour (opt-in, désactivée par défaut) : cible `Mr-Aurevo-X/Runspill-Linux` (au lieu de
  `linux-flatpak-releases`). Tant que le dépôt est privé ou sans release, le bouton affiche
  « Aucune release publiée pour le moment » ; la vérification au démarrage reste silencieuse.
- Tests de `suite_common` (mises à jour, VDF Steam) copiés dans `tests/`.
- Fichiers légaux GPL-3.0-or-later (LICENSE, LICENSE.fr.md, NOTICE, PRIVACY, SECURITY, TERMS,
  THIRD_PARTY_NOTICES, TRADEMARK) adaptés à l'app ; README en anglais.
- `packaging/build-flatpak.sh` produit `dist/io.github.mraurevox.runspill.flatpak` ;
  `packaging/RELEASE_NOTES.md` : notes de la release en anglais.
- App-id inchangé (`io.github.mraurevox.runspill`), chemins de configuration inchangés
  (`~/.var/app/…/config/Mr-Aurevo-X/linux-flatpak-suite/runspill/`) : les données existantes restent.
- Publié le 2026-12-13 avec l'accord de l'utilisateur : dépôt public `Mr-Aurevo-X/Runspill-Linux`, release `v1.2.0` (bundle Flatpak GNOME 51 uniquement). Aucun autre réglage GitHub modifié.

## Audit de la suite — Runspill — journaux Proton, températures, réseau

**Vérifié** : 3 pages s'ouvrent ; logs listés depuis la fixture.

**Corrigé**
- **Build Flatpak cassé** (même chemin `../../infra` que Primer).
- `read_log` chargeait le fichier entier (logs Steam de plusieurs Go) et affichait le **début** → lit les 512 derniers Ko.
- Ping : la saisie partait telle quelle vers `ping` sur l'hôte (`-f`, `--help`… interprétés comme options) → validation hostname/IP + `--`.

**Reste** : les logs `PROTON_LOG=1` (`~/steam-<appid>.log`) ne sont pas recherchés ; « CPU/GPU » ne lit que `thermal_zone` (pas `hwmon`) ; onglets Températures/Réseau absents du metainfo.
