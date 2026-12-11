# Analyse des bactéries vivantes (site fécal, caecal et iléal)

Programme Python qui lit un fichier CSV de données expérimentales, trie les mesures, produit trois graphiques (site fécal, caecal et iléal) et exporte les données triées dans des fichiers CSV.

**Auteurs :** Loyau, Grymonprez

---

## Sommaire

1. [Fonctionnalités](#fonctionnalités)
2. [Prérequis](#prérequis)
3. [Organisation des fichiers](#organisation-des-fichiers)
4. [Format du fichier CSV attendu](#format-du-fichier-csv-attendu)
5. [Utilisation](#utilisation)
6. [Fonctionnement du programme](#fonctionnement-du-programme)
7. [Fichiers produits](#fichiers-produits)
8. [Limites connues](#limites-connues)

---

## Fonctionnalités

- Lecture ligne par ligne d'un fichier CSV (les lignes vides sont ignorées).
- Conversion du nombre de bactéries vivantes en `log10`.
- Séparation des données selon le traitement : **Antibiotic** et **Placebo**.
- **Site fécal (colon)** : calcul de la moyenne, du minimum et du maximum pour chaque jour de l'expérience. Le nombre de jours n'est pas fixé dans le code : il est déduit des données, donc l'expérience peut durer 5, 14 ou 60 jours sans modification.
- **Sites caecal et iléal** : récupération des valeurs au jour 0.
- Production de trois graphiques au format PNG.
- Production de trois fichiers CSV contenant les données triées.

---

## Prérequis

- Python 3
- La bibliothèque [matplotlib](https://matplotlib.org/) :

```bash
pip install matplotlib
```

Les modules `math` et `random` font partie de la bibliothèque standard de Python et n'ont pas besoin d'être installés.

Le programme peut être lancé depuis n'importe quel environnement Python (Spyder, terminal, etc.).

---

## Organisation des fichiers

Le fichier est ouvert avec un **chemin relatif** : les éléments suivants doivent donc se trouver **dans le même dossier**, sinon le programme ne fonctionnera pas.

```
mon_projet/
├── Projet_Loyau_Grymonprez.py   # le programme
├── donnees.csv                  # votre fichier de données
├── images/                      # dossier (vide) qui recevra les 3 graphiques
└── output/                      # dossier (vide) qui recevra les 3 CSV triés
```

> **Important :** les dossiers `images` et `output` doivent être créés **à la main** avant l'exécution. Le programme ne les crée pas.

---

## Format du fichier CSV attendu

- Séparateur : point-virgule (`;`)
- La première ligne est un en-tête (elle est ignorée).
- L'ordre des colonnes est imposé. Le programme utilise les colonnes suivantes (la numérotation commence à 0) :

| Colonne | Contenu                            | Exemple                    |
|:-------:|------------------------------------|----------------------------|
| 1       | Identifiant de la souris           | `M1`                       |
| 2       | Traitement                         | `Antibiotic` / `Placebo`   |
| 5       | Jour de l'expérience (entier)      | `3`                        |
| 8       | Site de prélèvement                | `colon`, `caecum`, `ileum` |
| 9       | Nombre de bactéries vivantes par g | `1250000`                  |

Les noms de traitements (`Antibiotic`, `Placebo`) doivent être écrits exactement ainsi. Les noms de sites ne sont pas sensibles à la casse.

---

## Utilisation

1. Placez le fichier CSV, le programme et les dossiers `images` et `output` dans le même dossier.
2. Lancez le programme :
   - **Spyder** : ouvrez le fichier et appuyez sur **F5**.
   - **Terminal** : `python Projet_Loyau_Grymonprez.py`
3. La console demande le nom du fichier à trier. Saisissez le **nom exact, extension comprise** :

   ```
   entrez votre nom de fichier en mettant le .csv
   donnees.csv
   ```

4. Les graphiques s'affichent à l'écran et les fichiers sont enregistrés dans `images/` et `output/`.

**Pourquoi demander le nom du fichier ?** Cela permet à l'expérimentateur de reproduire exactement les mêmes graphiques et le même tri sur de nouvelles mesures de la même expérience : il suffit d'ajouter le nouveau CSV dans le dossier.

---

## Fonctionnement du programme

1. **Lecture** : le fichier est parcouru ligne par ligne. Chaque ligne est découpée selon le séparateur `;` et les espaces inutiles sont supprimés.
2. **Conversion** : le nombre de bactéries est converti en `log10`. Seules les valeurs strictement positives sont conservées, afin d'éviter une erreur de domaine mathématique.
3. **Tri par site** :
   - `colon` : toutes les mesures sont conservées, séparées par traitement.
   - `caecum` et `ileum` : seules les mesures du jour 0 sont conservées.
4. **Calculs (colon)** : pour chaque jour et chaque groupe, calcul de la moyenne, du minimum et du maximum.
5. **Graphiques** :
   - Fécal : courbe des moyennes avec zone min/max, un groupe par couleur (rouge = Antibiotic, bleu = Placebo).
   - Caecal et iléal : boîtes à moustaches avec les points individuels (un point par souris).
6. **Export** : écriture des trois fichiers CSV triés.

---

## Fichiers produits

Six fichiers sont générés à chaque exécution.

**Dossier `images/`**

| Fichier     | Contenu                                      |
|-------------|----------------------------------------------|
| `fecal.png` | Bactéries vivantes fécales au cours du temps |
| `cecal.png` | Bactéries vivantes caecales (jour 0)         |
| `ileal.png` | Bactéries vivantes iléales (jour 0)          |

**Dossier `output/`**

| Fichier              | Colonnes                                                   |
|----------------------|------------------------------------------------------------|
| `fecal_filtered.csv` | `mouse_id;treatment;experimental_day;counts_live_bacteria` |
| `cecal_filtered.csv` | `treatment;counts_live_bacteria`                           |
| `ileal_filtered.csv` | `treatment;counts_live_bacteria`                           |

> **Attention :** ces fichiers sont **écrasés à chaque lancement**. Pour conserver les résultats d'une analyse avant d'en lancer une autre, copiez les graphiques et les CSV ailleurs sur votre ordinateur.

---

## Limites connues

- **Dépendance à l'utilisateur** : le nom du fichier doit être saisi sans erreur. Le contenu du CSV doit aussi être cohérent (par exemple, du texte à la place d'une valeur numérique provoque une erreur). Le programme a été conçu en supposant que l'utilisateur ne commet pas d'erreur.
- **Ordre des colonnes fixe** : changer l'ordre des colonnes du CSV empêche le programme de fonctionner.
- **Noms de groupes fixes** : les noms `Placebo` et `Antibiotic` sont écrits dans le code. Les renommer ou ajouter un groupe nécessite de modifier le programme.
- **Dossiers de sortie** : `images` et `output` doivent être créés manuellement.
- **Points aléatoires** : sur les graphiques caecal et iléal, la position horizontale des points (un par souris) est tirée au hasard avec `random`. Deux exécutions ne donnent donc jamais exactement la même figure. Cela ne modifie pas les valeurs, seulement l'étalement horizontal des points.
- **Valeurs nulles ou négatives** : les mesures dont la valeur est inférieure ou égale à 0 sont ignorées. Elles ne sont ni tracées ni écrites dans les CSV de sortie.
