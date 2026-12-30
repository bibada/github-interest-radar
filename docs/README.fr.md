# GitHub Interest Radar — Votre veille hebdomadaire

**Vos centres d’intérêt, vos prochaines découvertes open source.**

[English](../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md)

Découvrez des projets GitHub récemment actifs qui correspondent à vos thèmes, puis générez une sélection hebdomadaire en Markdown, HTML et JSON. Exécutez l’outil localement ou laissez GitHub Actions collecter et publier les fichiers dans votre dépôt.

**Python 3.11+ · Aucune dépendance tierce à l’exécution · Windows / macOS / Linux · MIT**

[Lire la dernière sélection réelle](../reports/latest.md) · [Voir la démonstration](../examples/demo-report.md)

## Fonctionnalités

- Filtrer par thème, mots-clés, langage principal, nombre minimal de Stars et activité récente.
- Éliminer les doublons entre thèmes et alterner les thèmes lors de la sélection.
- Conserver les liens sources et les descriptions originales, avec des motifs dans la langue de l’interface.
- Rechercher, filtrer et enregistrer des favoris dans le rapport HTML.
- Afficher la période réellement observée pour chaque variation de Stars, sans estimer de hausse au premier lancement.

## Essayer rapidement

Installez Python 3.11+ et Git, puis exécutez :

```console
git clone https://github.com/bibada/github-interest-radar.git
cd github-interest-radar
python radar.py --demo --open
```

Sous Windows, vous pouvez aussi ouvrir demo.bat. Les Stars, dates et identifiants de la démo sont synthétiques ; les liens pointent vers de vrais projets. La démo utilise un historique séparé et ne représente pas leur popularité actuelle.

**La documentation et le rapport HTML interactif sont disponibles en huit langues.** Le sélecteur en haut de page change aussi les motifs de sélection, les dates et les nombres. Le navigateur mémorise ce choix lorsque le stockage est disponible. Descriptions, titres personnalisés et noms de thèmes personnalisés restent dans leur langue d’origine. Les messages du terminal et les versions Markdown restent actuellement en chinois.

[Sélection réelle en ligne](https://bibada.github.io/github-interest-radar/) · [Démo interactive](https://bibada.github.io/github-interest-radar/demo.html) · [Configuration de publication, en anglais](ONLINE.md)

La page réelle affiche une collecte datée ; la démo indique clairement ses données synthétiques. Recherche, filtres, favoris et changement de langue restent dans le navigateur. Aucun jeton visiteur ni nouvelle recherche GitHub API ne sont nécessaires.

## Créer votre sélection

Remplacez le contenu complet de config.json par cet exemple, ou modifiez les champs correspondants du fichier existant :

```json
{
  "title": "Ma veille GitHub",
  "interests": [
    {
      "name": "Outils IA",
      "query": "topic:ai"
    },
    {
      "name": "Outils de développement",
      "query": "topic:developer-tools"
    },
    {
      "name": "Automatisation",
      "query": "topic:automation"
    }
  ],
  "language": "",
  "min_stars": 100,
  "active_days": 90,
  "max_items": 10,
  "candidates_per_interest": 30,
  "exclude_seen": false,
  "exclude_repos": []
}
```

language filtre le langage de programmation principal, par exemple Python ; ce n’est pas la langue de l’interface. Définissez exclude_seen sur true pour écarter les projets déjà présentés.

```console
python radar.py --open
```

## Fichiers générés

| Fichier | Utilisation |
| --- | --- |
| `reports/latest.md` | Dernière sélection lisible sur GitHub |
| `reports/latest.html` | Rapport à télécharger pour rechercher, filtrer et gérer les favoris |
| `reports/latest.json` | Données structurées réutilisables |
| `data/history.json` | Observations des Stars et identifiants des projets déjà présentés |

Les favoris restent dans le navigateur courant. Ils ne sont synchronisés ni avec les Stars GitHub ni avec d’autres appareils ; l’ouverture de fichiers locaux peut limiter leur persistance.

## Automatiser la veille

1. Créez un fork du dépôt et modifiez config.json.
2. Ouvrez Actions → Weekly Interest Radar ; activez les workflows du fork si nécessaire, puis choisissez Run workflow.
3. Le workflow utilise le GITHUB_TOKEN fourni par GitHub et enregistre les rapports et l’historique dans le dépôt.

Exécution prévue chaque lundi à 01:17 UTC, soit 09:17 UTC+8. GitHub peut retarder les tâches ; les règles du dépôt ou la protection des branches peuvent empêcher les commits automatiques.

Les candidats proviennent de GitHub Search : seule la première page triée par mise à jour est collectée pour chaque thème. Il ne s’agit pas du classement Trending officiel. La sélection utilise les Stars cumulées, les push récents et la correspondance aux thèmes, puis alterne les thèmes. Les variations de Stars indiquent toujours la période réellement comparée.

## En savoir plus et contribuer

[Méthode de sélection détaillée, en anglais](../README.md#how-selection-works) · [Guide complet, en chinois](guide.zh-CN.md)

Les corrections de traduction, les rapports de bugs reproductibles et les petites améliorations sont les bienvenus.

[Guide de contribution](../CONTRIBUTING.md) · [Signaler un problème ou proposer une idée](https://github.com/bibada/github-interest-radar/issues/new/choose)

[MIT](../LICENSE). Le code est sous licence MIT. Les projets référencés et leurs métadonnées restent soumis à leurs licences respectives.
