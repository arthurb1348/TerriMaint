![TerriMaint](frontend/public/brand/terrimaint-logo-horizontal.svg)

# TerriMaint · Du terrain à la décision

Un agent communal repère une anomalie sur une tondeuse. Il la signale depuis sa
fiche. Le responsable retrouve le constat et affecte une intervention. TerriMaint
réunit ces étapes pour les services techniques des petites collectivités.

[Essayer la démo](https://terrimaint-demo.web.app/agent) · [Parcours guidé](docs/demo-oral.md) · [État du projet](docs/project-status.md) · [Contrôles CI](https://github.com/arthurb1348/TerriMaint/actions)

## Essayer en deux minutes

1. Dans **Matériel**, ouvrir **Tondeuse autoportée** et choisir **Faire un signalement**.
2. Saisir « Lame à contrôler », choisir **Haute**, vérifier et envoyer.
3. Dans **Changer d’espace**, ouvrir **Espace Responsable**. Retrouver le titre
   sur le tableau de bord et programmer une intervention pour Camille Durand.
4. Revenir à **Espace Agent → Interventions** pour retrouver l’affectation.

**Démonstration publique avec données fictives.** Garder le même onglet et changer
d’espace dans l’application. Recharger rétablit les exemples initiaux. Utiliser des
données inventées et laisser les capteurs désactivés pour cet essai. La page
Confidentialité précise les échanges possibles, dont la carte sur demande.

## Architecture et limites

| Partie | Fonctionnement actuel |
| --- | --- |
| [Interface Angular et TypeScript](frontend/src/app/app.routes.ts) | Deux espaces responsive. Déclaration sur équipement ou lieu, programmation, suivi, fin d’intervention et clôture distincte. |
| [État de démonstration](frontend/src/app/core/demo-data.ts) | Un service Angular partage les données en mémoire entre les vues. Les espaces sont publics. Aucun compte ni synchronisation entre appareils. |
| [API locale Django REST Framework](backend/src/terrimaint_api/health/views.py) | L’accueil général appelle `GET /api/v1/health`. La réponse indique que le service répond. SQLite est configuré en local. Cet appel ne lit aucune base. |
| [Firebase Hosting](docs/firebase-hosting.md) | Seul le frontend compilé est publié. Sur l’accueil général hébergé, l’API apparaît indisponible. [Version publiée](https://terrimaint-demo.web.app/deployment.json). |

La [branche d’intégration PostgreSQL](https://github.com/arthurb1348/TerriMaint/pull/129)
prépare la base avec Docker Compose. Les données métier persistantes, les droits par
collectivité, l’authentification et le hors connexion restent à construire.

## Démarrer en local

Prérequis : Git, Python 3.12, uv, Node 24.21.0 et npm 11.19.0.
Après clonage, depuis la racine du dépôt, démarrer l’API de développement.

```sh
uv sync --locked
uv run pre-commit install
uv run --locked python backend/manage.py runserver
```

Dans un second terminal, depuis la racine, démarrer Angular.

```sh
cd frontend
npm ci
npm start
```

Ouvrir <http://localhost:4200>. Le proxy transmet les requêtes `/api/**` à Django
sur le port 8000. Vérifier [la santé HTTP](http://127.0.0.1:8000/api/v1/health).
Les réglages par défaut sont locaux. Voir [.env.example](.env.example) pour les variables
à exporter et le [guide du code](docs/code-guide.md) pour les scripts npm autorisés.

## Vérifier une modification

Depuis la racine pour le backend, puis dans `frontend/` pour l’interface :

```sh
uv run --locked python scripts/check.py
cd frontend
npm run lint
npm test
npm run build
npx playwright install chromium
npm run test:responsive
npm run test:responsive:report
```

Sur Linux, utiliser `npx playwright install --with-deps chromium` si nécessaire.
Le script Python enchaîne Ruff, les contrôles Django et pytest. Vitest teste le
frontend. Playwright démarre Angular et simule la santé HTTP dans Chromium.
La [CI Responsive](docs/responsive-ci.md) sépare deux lots et regroupe leurs rapports.
Le [plan de vérification](docs/stabilization-review.md) distingue simulations et essais réels.

### Mesurer la couverture du frontend

Dans `frontend/`, après `npm ci`, lancer `npm run test:coverage`. Cette commande
exécute les tests Vitest avec V8 et écrit le rapport dans `coverage/terrimaint/`.
Ouvrir `index.html` pour explorer les fichiers ou lire `coverage-summary.json`
pour les totaux. Ces fichiers restent locaux.

La mesure porte sur le TypeScript de `src/app/`, hors tests et déclarations de types.
Elle exclut les parcours Playwright et le backend. Une ligne exécutée peut contenir
deux choix dont un seul a été testé. Comparer les lignes et les branches pour repérer
les cas à examiner. La commande habituelle `npm test` et la CI restent inchangées.

## Documentation et contribution

| Pour comprendre… | Lire |
| --- | --- |
| Besoins et périmètre | [Projet](docs/project.md) · [Décisions métier et techniques](docs/decisions.md) |
| Interface et accessibilité | [Retours mobiles](docs/pixel-ux.md) · [Contrastes](docs/contrast-accessibility.md) · [Scanner QR](docs/scanner-qr.md) |
| Données et médias | [Mémoire partagée](docs/shared-memory.md) · [Photos](docs/photos-demo.md) · [Carte](docs/incident-map.md) |
| Développement | [Guide du code](docs/code-guide.md) · [Workflow](docs/workflow.md) · [Consignes](AGENTS.md) |

Projet de formation Concepteur Développeur d’Applications. Arthur définit le besoin
et les critères d’acceptation. Le [travail assisté par IA](docs/ai-workflow.md)
se déroule sur une branche dédiée, avec revue du diff, contrôles GitHub Actions
et décision humaine de fusion.
