# Historique des versions

## Non publiée

- Les messages MQTT JSON qui ne sont pas des objets sont ignorés au lieu de provoquer des erreurs.
- Déclaration de `mqtt` dans `after_dependencies` du manifeste.
- Ajout d'une suite de tests (`pytest-homeassistant`) et de son exécution en intégration continue.

## 0.0.1 — 2026-10-13

- Première version destinée à publication.
- Conservation des capteurs REST et MQTT de la version 1.0.45.
- Conservation de la fusion native injection/soutirage et de sa prévisualisation.
- Retrait des deux services redondants `import_history` et `merge_native_consumption_history`.
- Ajout de la documentation d’installation et des avertissements sur Recorder.
- Nettoyage des caches Python et des fichiers de développement.
