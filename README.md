# Read me

**Auteurs :** Loyau, Grymonprez

---

## I) Contexte général et prérequis

Notre programme (`Projet_Loyau_Grymonprez.py`) a pour but de lire le fichier CSV recueillant les données de l'expérience, de les trier, et d'en tirer trois schémas : un pour le site fécal, un pour le site caecal et un pour le site iléal. Il en sortira ainsi les trois schémas au format PNG et trois fichiers CSV contenant les données de l'expérience qui ont été triées.

Concernant les prérequis pour l'exécution du code, nous en avons plusieurs : un environnement d'exploitation Python (par exemple Spyder) avec la bibliothèque `matplotlib` installée (`pip install matplotlib`), ainsi que la création d'un dossier contenant :

```
mon_projet/
├── Projet_Loyau_Grymonprez.py   # notre programme
├── donnees.csv                  # le fichier CSV des données à trier
├── images/                      # recueillera les trois graphiques créés
└── output/                      # recueillera les données triées (fichiers CSV créés)
```

Si ces quatre éléments (le fichier CSV, le programme et les deux dossiers `output` et `images`) ne sont pas dans le même dossier, notre code ne fonctionnera pas, car nous avons décidé d'ouvrir notre fichier en chemin relatif.

Le fichier CSV doit utiliser le point-virgule (`;`) comme séparateur. Sa première ligne est un en-tête, elle est donc ignorée par le programme. Les colonnes utilisées sont les suivantes (la numérotation commence à 0) :

| Colonne | Contenu                            | Exemple                    |
|:-------:|------------------------------------|----------------------------|
| 1       | Identifiant de la souris           | `M1`                       |
| 2       | Traitement                         | `Antibiotic` / `Placebo`   |
| 5       | Jour de l'expérience (entier)      | `3`                        |
| 8       | Site de prélèvement                | `colon`, `caecum`, `ileum` |
| 9       | Nombre de bactéries vivantes par g | `1250000`                  |

---

Vous trouverez dans le github : le read me; le code seul; ainsi qu'un fichier contenant : le code, le csv data_real et les dossiers output et images (ainsi que les résultats que nous avons eu avec).

## II) Exécution du code

Pour lancer notre programme, si l'exécution se fait sur Spyder, il faut appuyer sur F5 (dans un terminal : `python Projet_Loyau_Grymonprez.py`). La console affichera une demande à l'utilisateur : il faudra entrer le nom du fichier à trier. Nous avons eu l'idée de mettre le nom du fichier dans un `input`. En effet, cela permet à l'expérimentateur, dans le cadre de la même expérience et uniquement avec les mêmes données observées, de fournir les mêmes graphiques et le même tri de fichier. Cela permet ainsi le même tri de données pour de possibles mesures supplémentaires, en ajoutant juste le fichier CSV dans le dossier dans lequel se trouve notre code. Il faut cependant faire attention en rentrant le nom du fichier : il faut impérativement mettre le nom exact du fichier, sans oublier le « .csv ».

Le programme lit ensuite ligne par ligne le fichier CSV, en sautant les lignes vides. Nous convertissons par la suite le nombre de bactéries en log10. Pour le colon, nous séparons les groupes en fonction du traitement et nous prenons chaque valeur en fonction des jours, puis pour chaque jour nous calculons les maximums, les minimums et les moyennes de chaque groupe. Les jours ne sont pas écrits en dur dans le code : ils sont déduits des données, ce qui permet de traiter une expérience dont la durée est quelconque. Pour le caecum et l'iléon, nous récupérons les valeurs au jour 0. Nous traçons ensuite les différents graphiques (une courbe des moyennes avec une zone minimum/maximum pour le site fécal, et des boîtes à moustaches avec les points individuels pour le caecum et l'iléon) et enfin nous formons les fichiers de sortie des données triées.

Pour cela, le programme est découpé en plusieurs fonctions, présentées ici dans l'ordre où elles apparaissent dans le code : `reading_files` (lecture et tri des données), `recup_days` (récupération de la liste triée des jours) et `calcul_stats` (calcul des moyennes, minimums et maximums pour chaque jour), `trace_fecal` (graphique fécal, qui utilise `calcul_stats`) et `trace_organe` (graphiques du caecum et de l'iléon), `write_fecal` et `write_organe` (fichiers CSV de sortie), le tout étant enchaîné par la fonction `analyse`, appelée à la dernière ligne du programme.

Au total, nous produisons six fichiers. Dans le dossier `output`, nous avons trois fichiers CSV, qui sont les tris de données :

| Fichier              | Colonnes                                                   |
|----------------------|------------------------------------------------------------|
| `fecal_filtered.csv` | `mouse_id;treatment;experimental_day;counts_live_bacteria` |
| `cecal_filtered.csv` | `treatment;counts_live_bacteria`                           |
| `ileal_filtered.csv` | `treatment;counts_live_bacteria`                           |

Dans le second dossier, `images`, nous retrouvons les trois graphiques au format PNG : `fecal.png`, `cecal.png` et `ileal.png`.

Cependant, à chaque lancement, ces fichiers sont écrasés. Ainsi, si l'on veut conserver ces données, puis changer le fichier que l'on souhaite trier, il faut sauvegarder chacun des graphiques et des CSV produits dans un autre endroit de l'ordinateur.

---

## III) Limitation fonctionnelle

Premièrement, le code est dépendant de l'utilisateur. En effet, lorsque celui-ci entre le nom du fichier, il ne doit commettre aucune erreur, sinon notre programme ne fonctionnera pas. De plus, il faut que le contenu du fichier CSV initial soit cohérent. En effet, par exemple, si une ligne contient une chaîne de caractères au lieu d'une valeur numérique, le code ne fonctionnera pas. Toutefois, ces possibles erreurs ont été mises de côté suite à l'hypothèse faite durant ce projet que l'utilisateur ne fera pas d'erreur.

Aussi, le programme repose sur le fait que les colonnes sont dans un certain ordre. Il ne fonctionnera pas si l'expérimentateur souhaite changer l'ordre des colonnes pour x ou y raison. Dans la même idée, nous sélectionnons précisément les noms « Placebo » et « Antibiotic ». Ainsi, si jamais l'utilisateur souhaite changer le nom des données, alors le programme ne fonctionnera pas non plus. S'il veut également rajouter un groupe, il faudra modifier le programme.

De plus, nous ne sommes pas arrivés à faire en sorte de créer les deux dossiers de sortie des fichiers à travers notre programme. L'utilisateur est forcé de les créer à la main.

Concernant les diagrammes, ceux de l'iléon et du caecum font apparaître la fonction `random` pour placer les points (chacun représentant une souris). Cela implique donc que nous n'aurons jamais exactement les mêmes graphiques. Ce n'est cependant pas très important, étant donné que ce n'est pas la donnée principale du graphique.

Enfin, concernant les logarithmes décimaux, nous avons fait en sorte de ne conserver que les valeurs strictement supérieures à 0 avant de les convertir en log10, afin d'éviter des erreurs de domaine mathématique. Les mesures égales à 0 ne sont donc ni tracées, ni écrites dans les fichiers CSV de sortie.
