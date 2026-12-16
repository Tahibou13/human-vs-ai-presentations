# Mission Claude — Développer le catalogue Human vs AI Presentations

**Statut :** tâche à exécuter  
**Priorité :** haute  
**Dépôt :** `Tahibou13/human-vs-ai-presentations`

## 1. Objectif

Faire évoluer ce dépôt en une bibliothèque de recherche aussi large, traçable et exploitable que possible de présentations conçues par des humains et de présentations générées par IA. Le but n'est pas d'accumuler des liens sans contrôle : il faut constituer un catalogue structuré, documenté, dédoublonné et reproductible, puis permettre des comparaisons sérieuses entre les deux familles.

Étudier notamment :
- storytelling et progression de l'argumentation ;
- hiérarchie visuelle et clarté du message ;
- typographie, lisibilité, composition, alignement et espaces ;
- couleurs, contrastes, illustrations, images et graphiques ;
- densité d'information, cohérence et originalité ;
- exactitude factuelle, qualité des sources et adéquation au public.

Travaille directement dans le dépôt. Prends les initiatives raisonnables, exécute les scripts et contrôles possibles, corrige les problèmes, documente les limites et publie les changements par commits. Ne te contente pas de proposer un plan.

## 2. Commencer par comprendre l'existant

Lire avant toute modification :
- `README.md` ;
- `CONTRIBUTING.md` ;
- `catalogue/SOURCE_COLLECTIONS.md` ;
- `catalogue/references.csv` ;
- `04_COMPARATIVE_ANALYSIS/METHODOLOGY.md` ;
- `04_COMPARATIVE_ANALYSIS/ANALYSIS_TEMPLATE.md` ;
- les scripts présents dans `scripts/` ;
- les dossiers `01_HUMAN_PRESENTATIONS/`, `02_AI_PRESENTATIONS/`, `03_CANVA_REFERENCES/` et `05_DESIGN_PRINCIPLES/`.

Respecter l'organisation existante et préserver les données déjà collectées. Le README indique actuellement 89 références dans le catalogue curaté et la présence d'un importeur de métadonnées Zenodo10K : recompter les entrées dans l'état actuel du dépôt plutôt que de supposer que ce nombre est encore exact.

## 3. Règles de provenance et de classification

Chaque présentation doit être classée selon des preuves documentées, jamais selon son seul aspect visuel.

Utiliser les catégories suivantes :
- **Human verified** : auteur humain ou origine humaine explicitement documentée ;
- **Human probable** : indices fiables, mais preuve incomplète ; expliquer lesquels ;
- **AI-generated verified** : génération par IA explicitement déclarée ou vérifiable ;
- **AI-assisted / mixed** : intervention substantielle à la fois humaine et IA ;
- **Synthetic** : contenu synthétique créé pour un jeu de données ou un benchmark ;
- **Unknown** : provenance insuffisante.

Pour chaque entrée, renseigner un champ de niveau de preuve et une note expliquant la classification. Une présentation au style très propre, répétitif ou « artificiel » n'est pas, à elle seule, une preuve d'utilisation de l'IA. De même, une présentation trouvée sur un site institutionnel n'est pas automatiquement une création humaine vérifiée.

Ne jamais mélanger les jeux de données synthétiques aux exemples humains réels ou aux exemples IA réels. Les corpus mixtes doivent conserver leur provenance au niveau de chaque élément, quand elle est disponible.

## 4. Sources à exploiter

Les sources déjà répertoriées dans `catalogue/SOURCE_COLLECTIONS.md` sont un point de départ, pas une liste exhaustive. Les revisiter, vérifier leur disponibilité et rechercher d'autres sources de qualité : universités, laboratoires, conférences scientifiques, institutions publiques, organisations internationales, entreprises, cabinets de conseil, concours de pitch, associations professionnelles et archives ouvertes.

Sources et corpus déjà identifiés :

### Présentations humaines et institutionnelles
- MIT OpenCourseWare — https://ocw.mit.edu/
- NASA Technical Reports Server — https://ntrs.nasa.gov/
- NASA GISS seminars — https://www.giss.nasa.gov/events/lunch/
- World Bank Open Knowledge Repository — https://openknowledge.worldbank.org/
- UN conference media — https://research.un.org/conferences/media
- SlideDeck Co — https://slidedeck.co/library/
- SlideScience — https://slidescience.co/consulting-presentations/
- Slideworks — https://slideworks.io/resources/750-real-consulting-presentations-from-mckinsey-deloitte-ey-and-more
- Deck.Gallery — https://deck.gallery/
- Slidebrary — https://slidebrary.cc/
- PPTAgent / Zenodo10K — https://huggingface.co/datasets/Forceless/Zenodo10K
- Visual Index of Teaching Slides — https://zenodo.org/records/23453562
- CDNPDF educational presentations — https://huggingface.co/datasets/nyuuzyou/cdnpdf-presentations-part1

### Présentations IA et exemples déclarés
- Awesome AI Generated Presentations — https://github.com/scraperai/awesome-presentations
- Gamma — https://gamma.app/
- Canva — https://www.canva.com/
- Beautiful.ai — https://www.beautiful.ai/
- Autres outils de génération, uniquement lorsque l'origine IA d'un exemple précis est documentée.

Les exemples marketing publiés par un fournisseur peuvent servir à étudier les productions de cet outil, mais doivent être identifiés comme exemples fournis par le fournisseur et non comme évaluations indépendantes.

### Corpus synthétiques et mixtes
- Sinabis 100K synthetic PPTX — https://huggingface.co/datasets/sinabis-group/sinabis-100k-synthetic-pptx
- SlideAudit — https://pmc.ncbi.nlm.nih.gov/articles/PMC13227769/

Garder les corpus synthétiques et mixtes dans des catégories distinctes. Les chiffres annoncés par une page de dataset sont à vérifier et à qualifier : nombre de présentations, nombre de fichiers, nombre de slides et nombre d'éléments effectivement accessibles sont des mesures différentes.

## 5. Construire un catalogue de qualité

Examiner le schéma de `catalogue/references.csv` et l'améliorer sans casser les usages existants. Prévoir, lorsque les données sont disponibles, les champs suivants :

- identifiant stable ;
- titre ;
- créateur/auteur ;
- organisation ;
- catégorie et sous-catégorie ;
- classe de provenance ;
- niveau de preuve et justification ;
- outil IA et version, si applicable ;
- date de création/publication ;
- URL de la page source ;
- URL directe du fichier ;
- format ;
- nombre de slides ;
- langue ;
- licence et URL de licence ;
- DOI ou identifiant source ;
- taille du fichier ;
- checksum (SHA-256 si le fichier est accessible) ;
- date de collecte/vérification ;
- statut d'accès et de vérification ;
- remarques.

Ne jamais inventer les champs manquants : utiliser une valeur vide ou « unknown » selon la convention documentée. Préserver les identifiants et les colonnes déjà utilisées, ou fournir une migration explicite.

Dédupliquer au minimum par DOI, identifiant de source, URL canonique et nom de fichier ; utiliser les checksums lorsque les fichiers sont légalement et techniquement accessibles. Garder la trace des doublons fusionnés si cela évite de perdre la provenance.

Créer des exports séparés uniquement s'ils apportent une vraie valeur, par exemple :
- `catalogue/human_presentations.csv` ;
- `catalogue/ai_presentations.csv` ;
- `catalogue/synthetic_presentations.csv` ;
- `catalogue/unknown_origin.csv` ;
- `catalogue/datasets_registry.csv` ;
- `catalogue/DATA_DICTIONARY.md` ;
- `catalogue/QUALITY_REPORT.md`.

Éviter les copies redondantes et définir clairement quel fichier est la source canonique. Si des exports sont générés, ajouter un script reproductible pour les régénérer.

## 6. Exploiter les grands jeux de données sans saturer GitHub

Le dépôt doit rester léger et maintenable. Ne pas téléverser des corpus de plusieurs gigaoctets ou des dizaines/centaines de gigaoctets dans Git.

Pour les grandes collections :
1. inspecter la fiche du dataset, son schéma réel, sa version, sa provenance et sa licence ;
2. importer d'abord les métadonnées et manifestes ;
3. conserver les URL et identifiants originaux ;
4. télécharger seulement des exemples sélectionnés si la licence et les conditions d'accès l'autorisent explicitement ;
5. documenter les limites, fichiers manquants et erreurs d'accès.

Une page accessible publiquement ne signifie pas que le fichier peut être redistribué. Ne pas recopier une présentation protégée dans le dépôt sans autorisation. Dans le doute, conserver une référence et un lien vers la source originale.

Pour chaque dataset, distinguer et rapporter séparément :
- nombre de présentations annoncées ;
- nombre de lignes de métadonnées importées ;
- nombre de présentations uniques après déduplication ;
- nombre de fichiers effectivement accessibles ;
- nombre de fichiers effectivement téléchargés et vérifiés ;
- nombre de slides, si cette mesure est disponible.

## 7. Vérifier et améliorer l'importeur Zenodo10K

Inspecter et exécuter `scripts/import_zenodo10k_manifest.py`.

Le script actuel vise le manifeste Parquet de PPTAgent / Zenodo10K et doit importer les métadonnées sans télécharger les fichiers PPTX. Il suppose actuellement l'existence de colonnes telles que `filename`, `size`, `url`, `license`, `title`, `created`, `updated`, `doi` et `checksum`. **Ne pas considérer ces hypothèses comme vérifiées.**

Actions requises :
- inspecter le schéma réel du fichier source et comparer chaque colonne attendue ;
- vérifier que l'URL du Parquet fonctionne ;
- adapter proprement le mapping aux noms de colonnes réellement fournis ;
- gérer les champs facultatifs sans inventer de valeurs ;
- produire une erreur explicite si une colonne indispensable manque ;
- préserver les métadonnées et identifiants d'origine ;
- contrôler les lignes vides, les URL invalides et les doublons ;
- vérifier le nombre réel de lignes importées ;
- tester le script sur un échantillon puis sur le manifeste complet si les ressources le permettent ;
- documenter les dépendances, commandes, sortie et limites.

Ne pas annoncer 10 448 lignes comme résultat effectif avant d'avoir exécuté et vérifié l'import. Le chiffre annoncé par le dataset doit être présenté comme chiffre déclaré tant qu'il n'a pas été contrôlé.

Étudier ensuite, selon la faisabilité, l'import de métadonnées des autres corpus identifiés. Ne pas lancer de téléchargement massif de PPTX.

## 8. Automatisation et scripts

Créer ou améliorer des scripts Python clairs, documentés et reproductibles pour :
- importer les métadonnées des sources retenues ;
- normaliser les champs et catégories ;
- dédupliquer les entrées ;
- vérifier les liens et les métadonnées de licence ;
- générer les exports canoniques ;
- calculer les statistiques ;
- produire un rapport qualité.

Ajouter des tests pour les fonctions critiques et des exemples d'exécution. Les scripts doivent échouer proprement, ne pas écraser silencieusement les données et signaler les erreurs de source.

Évaluer l'intérêt d'une GitHub Action pour mettre à jour périodiquement les manifestes. Ne l'ajouter que si elle est fiable, peu coûteuse, respectueuse des limites de débit et ne génère pas de commits inutiles. Ne pas stocker de secrets dans le code ou les fichiers de configuration.

## 9. Renforcer la méthode de comparaison

Lire et améliorer `04_COMPARATIVE_ANALYSIS/METHODOLOGY.md` et `ANALYSIS_TEMPLATE.md` si nécessaire.

Pour comparer humain et IA de façon crédible :
- apparier autant que possible les présentations par sujet, public, objectif et longueur ;
- lorsque possible, utiliser le même brief et les mêmes documents sources ;
- conserver prompt, modèle/version, outil, date et interventions humaines ;
- séparer qualité visuelle, qualité narrative, exactitude factuelle et adéquation au public ;
- justifier chaque score par des observations et numéros de slides ;
- ne pas généraliser à partir de quelques exemples ;
- signaler les biais de sélection et les limites de l'échantillon.

Conserver une grille de notation explicite, par exemple de 1 à 5, avec définitions cohérentes pour chaque niveau. Ne pas fusionner les dimensions en un score global sans pondérations annoncées à l'avance.

## 10. Rapport de qualité et indicateurs

Créer ou actualiser un rapport qui présente des statistiques réelles, datées et reproductibles :
- nombre d'entrées par classe de provenance ;
- nombre d'entrées par source et domaine ;
- nombre par format, langue et année ;
- nombre avec auteur connu ;
- nombre avec licence vérifiée ;
- nombre avec origine vérifiée ;
- nombre avec lien direct de fichier ;
- nombre de fichiers téléchargés et contrôlés ;
- doublons détectés et supprimés/fusionnés ;
- liens inaccessibles ;
- champs manquants.

Indiquer la date de génération et la méthode de calcul. Toujours séparer les présentations, les slides, les fichiers, les références et les lignes de manifestes. Ne jamais présenter un nombre de slides comme un nombre de présentations.

## 11. Livrables attendus

À la fin de la mission, le dépôt doit contenir, selon les résultats réels :

1. un catalogue central cohérent et documenté ;
2. un registre des datasets et sources ;
3. des manifestes de métadonnées pour les grands corpus techniquement accessibles ;
4. des scripts d'import, de normalisation, de déduplication et de contrôle ;
5. des tests ou vérifications reproductibles ;
6. un dictionnaire des données ;
7. un rapport qualité et statistiques ;
8. une méthodologie de comparaison fiable ;
9. une documentation mise à jour dans le README et les guides concernés.

Tous les livrables doivent être réellement créés et commités. Ne pas laisser des fichiers vides ou des exemples présentés comme des données réelles.

## 12. Compte rendu final obligatoire

Dans ton dernier message, fournir un compte rendu précis avec :
- les fichiers créés/modifiés ;
- les sources consultées ;
- les scripts exécutés et les résultats vérifiés ;
- le nombre exact d'entrées ajoutées, dédupliquées et classées ;
- les volumes de métadonnées importés ;
- les fichiers réellement téléchargés, le cas échéant ;
- les limites techniques, juridiques ou d'accès ;
- les commits et liens GitHub correspondants ;
- les prochaines actions utiles.

Séparer explicitement **réalisé**, **vérifié**, **partiellement réalisé** et **non réalisé**. Si une source est inaccessible ou si une licence est incertaine, le signaler plutôt que de contourner la restriction.

---

## Consigne de travail

Avance de manière autonome, méthodique et transparente. Priorise la qualité, la traçabilité, la diversité des sources et la reproductibilité plutôt qu'un chiffre artificiellement élevé. Préserve le travail existant. N'invente aucune donnée, aucun auteur, aucune licence, aucune provenance et aucun résultat d'exécution.
