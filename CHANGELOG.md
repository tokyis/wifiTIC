# Historique des versions

## Non publiée

- **Puissance souscrite au contrat** disponible en mode historique, déduite de l'intensité souscrite (`isous`) : la jauge et la ligne d'utilisation de la carte fonctionnent aussi dans ce mode.
- Carte : la puissance apparente est retrouvée même quand les entités n'ont pas leur identifiant par défaut et que les capteurs par phase sont activés (elle affichait « — »).
- Carte, affichage tuiles : l'utilisation de la puissance souscrite est indiquée sous la puissance soutirée (par phase sur un compteur triphasé), avec la même signalisation des dépassements que la jauge.
- Carte : affiche la puissance soutirée mesurée lorsqu'elle est disponible, et ne répète plus le coefficient 0,95 dans les tuiles : l'origine de la valeur est indiquée une fois, en pied de carte. L'aiguille de la jauge suit la puissance apparente rapportée à l'abonnement.
- Carte : les jauges occupent toute la largeur de leur tuile, avec les textes en dessous, pour rester lisibles sur deux colonnes ; le texte orange est assombri pour rester lisible en thème clair.
- Carte, compteurs triphasés : le dépassement signalé par la jauge de soutirage est celui de la phase la plus chargée, et un anneau numéroté par phase montre la charge de chacune.
- Carte : la jauge de soutirage est graduée d'après la puissance souscrite (jusqu'à 150 %) au lieu d'un maximum fixe de 6 000 W, avec un repère, une zone de dépassement toléré jusqu'à 130 % et une zone de coupure possible au-delà.
- **Puissance soutirée mesurée** (W) et **facteur de puissance**, calculés à partir de la progression de l'index d'énergie sur 2 minutes, en complément de la puissance estimée (`VA × 0,95`).
- **Utilisation de la puissance souscrite** (%) sur les compteurs triphasés : charge de la phase la plus chargée par rapport à sa part de l'abonnement, avec la zone (normale, dépassement toléré jusqu'à 130 %, coupure possible au-delà). Activé par défaut.
- **Déséquilibre entre phases** (%) sur les compteurs triphasés : écart maximal d'une phase à la moyenne, calculé sur la puissance apparente, ou sur l'intensité en mode historique (attribut `basis`). Activé par défaut.
- **Capteurs par phase** sur les compteurs triphasés : puissance apparente, intensité et tension de chaque phase, selon ce que le compteur transmet (intensité seule en mode historique). Ils sont créés désactivés : les activer dans les paramètres de l'entité pour suivre l'équilibre des phases.
- **Compteurs triphasés** : la puissance apparente, la puissance soutirée estimée, l'intensité et la tension couvrent désormais les trois phases (somme des puissances, intensité de la phase la plus chargée, tension moyenne) au lieu de la seule phase 1. Rien ne change pour un compteur monophasé.
- **Énergie soutirée aujourd'hui** fonctionne quel que soit le nombre d'index du contrat (Base, HP/HC, EJP, Zen…) ; elle restait indisponible avec moins de 4 index.
- Un changement du nombre d'index (changement de contrat) repart d'une nouvelle référence au lieu de compter le saut d'index comme une consommation.
- Les capteurs d'énergie du jour utilisent la classe d'état `total_increasing` : la remise à zéro de minuit n'est plus enregistrée comme une énergie négative dans les statistiques long terme.
- Après un redémarrage à cheval sur minuit, la consommation de la veille n'est plus attribuée au jour courant.
- Le changement de jour suit le fuseau horaire de Home Assistant et non celui du système (conteneurs en UTC).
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
