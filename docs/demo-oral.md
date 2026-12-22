# Démonstration de TerriMaint · 5 min 30

## Préparer l’essai

- Ouvrir [l’accueil Agent](https://terrimaint-demo.web.app/agent) dans un seul onglet.
  Comparer le commit du [déploiement](https://terrimaint-demo.web.app/deployment.json)
  au commit attendu sur le canal live. Pour une PR, comparer la preview à sa tête.
- Utiliser des exemples fictifs, sans capteur ni média personnel. Dans le navigateur
  sur PC, commencer à 390 px de large puis élargir pour le Responsable. Utiliser
  le mode responsive sans changer d’appareil ni recharger entre les rôles.
- Recharger **avant** de commencer réinitialise les exemples. Garder les captures
  de secours disponibles. En local, suivre le [README](../README.md) et ouvrir
  `http://localhost:4200/agent`. Firebase sert uniquement le frontend. Django local
  expose la santé HTTP, indépendamment des données métier.
- Pour préparer les preuves, voir la [revue de stabilisation](stabilization-review.md)
  et conserver le rapport commun Responsive avant son expiration au bout de sept jours.

## Fil conducteur

| Temps | Action | Point à expliquer |
| --- | --- | --- |
| 0:00–0:40 | Agent → Matériel → Tondeuse autoportée (`EQ-OUT-0001`). | La recherche et le QR conduisent à la fiche. Une référence identifie le matériel, sans accorder de droit. |
| 0:40–1:35 | Faire un signalement → « Lame à contrôler » → Haute → Vérifier le signalement → Envoyer le signalement → Accueil. | Le titre apparaît dans les deux derniers signalements. Le récapitulatif permet une correction. Un lieu écrit suffit pour un incident sans équipement. |
| 1:35–2:10 | Élargir la vue. Changer d’espace → Espace Responsable → cliquer sur « Lame à contrôler » ou le rechercher dans Signalements. | Montrer « Signalé par Camille Durand ». Le déclarant reste le même quel que soit l’agent affecté. Une urgence peut apparaître avant ce signalement. |
| 2:10–3:10 | Programmer une intervention → « Contrôler la lame » → Camille Durand → date du jour → Vérifier l’intervention → Programmer l’intervention. | La date est locale. La tâche est Planifiée et le signalement reste Ouvert. |
| 3:10–3:45 | Espace Agent → Interventions → repérer « Contrôler la lame ». | Camille retrouve sa tâche. Le démarrage d’une intervention planifiée reste à développer. |
| 3:45–4:35 | Annoncer le changement d’exemple. Ouvrir « Vérification du plateau de coupe » (`INT-2026-035`) → Intervention terminée → Voir le signalement. | Exemple déjà En cours et affecté à Camille. Le signalement « Vibration du plateau de coupe » (`INC-2026-048`) reste En cours. |
| 4:35–5:30 | Espace Responsable → Signalements → « Vibration du plateau de coupe » → Clôturer le signalement → confirmer. | Plus de programmation possible depuis cette fiche. Distinguer exécution du travail et décision de clôture. |

## Repli sans caméra, micro ou GPS

Utiliser la référence manuelle du Scanner ou la recherche Matériel. Ne joindre ni photo,
ni note vocale, ni position : intitulé/priorité et, sans équipement, lieu écrit suffisent.
Un refus de permission ne bloque pas cette déclaration. Les photos peuvent aussi venir
du sélecteur de fichiers. Ne pas passer du temps à changer les réglages de l’appareil
pendant l’oral ; expliquer le repli et poursuivre.

## Code à savoir expliquer au jury

- **Routes et composants** : `app.routes.ts` partage formulaires et fiches entre espaces.
  La route `incidents/nouveau` précède `incidents/:id`. Une URL publique n’accorde aucun droit.
- **État réactif** : `DemoData` expose des signals en lecture seule ; ses méthodes créent
  ou remplacent les objets. Les `computed` des accueils, listes et Agents recalculent sans
  rechargement. Les sources `DEMO_*` typées amorcent l’état, elles ne sont pas une base.
- **Relations et filtres** : les identifiants relient matériel, signalement, intervention
  et agent. Un lieu d’intervention est résolu depuis son signalement. Les paramètres d’URL
  conservent recherche/filtres et contexte de retour, sans ajouter une seconde copie du lieu.
- **Validation** : formulaires et service refusent les origines invalides, les titres vides,
  les agents inconnus et les dates passées. Ces contrôles facilitent la démo ; le futur serveur
  devra revalider les entrées et appliquer authentification, rôles et isolation des collectivités.
- **Ressources** : demandes de capteurs au clic, arrêt des pistes caméra/micro, invalidation
  des réponses tardives et révocation des URL temporaires au départ/retrait. Les médias confirmés
  suivent le signalement jusqu’au rechargement. Voir les guides [photos](photos-demo.md),
  [Scanner](scanner-qr.md) et [carte](incident-map.md).

Deux tests à montrer : `core/demo-data.spec.ts`, cas **« programme un lieu depuis son
signalement puis refuse la programmation après clôture ou avec un matériel de repli »**
(invariant avant mutation), et
`e2e/place-planning.pw.ts`, **« Lieu écrit seul… »** (navigation réelle Chromium dans les
deux espaces, retours filtrés et affectation). Vérifier les intitulés dans la version présentée.

Questions possibles : pourquoi un `computed` évite-t-il des compteurs désynchronisés ?
Pourquoi la validation Angular ne remplace-t-elle pas l’autorisation serveur ? Pourquoi
changer d’espace dans l’onglet conserve-t-il les créations, contrairement à recharger ?

## Suite du projet

Django/DRF/PostgreSQL reste la cible. La [PR #129](https://github.com/arthurb1348/TerriMaint/pull/129)
prépare PostgreSQL hors de la démo. API métier, persistance,
authentification, permissions et isolation des collectivités, notifications, synchronisation,
PWA/hors connexion restent à réaliser. Profil reste une page d’attente. Aucun succès de test
ou de santé HTTP n’établit ces capacités. La relecture et la fusion appartiennent à Arthur.
