# BTC-Projet-P2# BTC-Projet-P2
I) Contexte général et prérequis 

Notre programme (Projet_Loyau_Grymonprez.py) a pour but de lire le fichier csv recueillant les données de l’expérience, les trier, d’en tirer trois schémas : un pour le site fécal, un pour le site caecal, et un pour le site iléal. En sortira ainsi les trois schémas en png et un fichier CSV des données de l’expérience qui ont été trier.
Concernant les prérequis pour l’exécution du code nous en avons plusieurs : un module d’exploitation python, la création d’un dossier contenant : le fichier CSV des données à trier, notre code, un autre dossier nommé : « output », qui recueillera les données triés, autrement dit le fichier CSV créé, ainsi qu’un dernier dossier : « images » qui, lui, recueillera les trois graphiques créés. Si ces quatre éléments (le fichier CSV, le programme, et les 2 dossiers) ne sont pas dans le même dossier, notre code ne fonctionnera pas, car nous avons décidé d’ouvrir notre fichier en chemin relatif.

II) Exécution du code

Pour lancer notre programme, si l’exécution se fait sur spider, il faut appuyer sur F5. La console affichera une demande à l’utilisateur, il faudra entrer le nom du fichier à trier. Nous avons eu l’idée de mettre le nom du fichier dans un input. En effet, cela permet ainsi à l’expérimentateur, dans le cadre de la même expérience et uniquement avec les mêmes données observées, de fournir les mêmes graphiques, et le même tri de fichier. Cela permet ainsi le même tri de données pour de possibles mesures supplémentaires en ajoutant juste le fichier csv dans le dossier dans lequel se trouve notre code. Il faut cependant faire attention en rentrant le nom du fichier, il faut impérativement mettre le nom exact du fichier sans oublier le « .csv ».
Le programme lit ensuite ligne par ligne le fichier csv, en sautant les lignes vides. Nous convertissons par la suite le nombre de bactérie en log10. Pour le colon, nous séparons les groupes en fonction du traitement et nous prenons chaque valeur en fonction des jours, puis pour chaque jour nous calculons les maximums, les minimums et les moyennes de chaque groupe. Pour le caecum et l’iléon, nous récupérons les valeurs au jour 0. Nous traçons ensuite les différents graphiques et enfin nous formons le fichier de sorti des données trier.
Au total nous produisons six fichiers. Dans le dossier « output » nous avons trois fichiers csv : cecal_filtered, ileal_filtered et fecal_filtered. Ces fichiers sont donc les tris de données. Dans le second dossier : « images » nous retrouvons les trois graphiques au format png : cecal, fecal et ileal. Cependant à chaque lancement, ces fichiers sont écrasés, ainsi si l’on veut conserver ces données, puis changer de fichier que l’on souhaite trier, il faut sauvegarder chacun des graphiques, et des CSV, produits dans un autre endroit de l’ordinateur.

III) Limitation fonctionnelle

Premièrement le code est dépendant de l’utilisateur. En effet, lorsque celui-ci entre le nom du fichier, il ne doit commettre aucune erreur, sinon notre programme ne fonctionnera pas. De plus, il faut que le contenu du fichier csv initial soit cohérent. En effet, par exemple si une ligne contient une chaine de caractère au lien d’une valeur numérique, le code ne fonctionnera pas. Toutefois, ces possibles erreurs ont été mise de côté suite à l’hypothèse fait durant ce projet que l’utilisateur ne fera pas d’erreur.
Aussi, le programme repose sur le fait que les colonnes sont dans un certain ordre. Il ne
fonctionnera pas si l’expérimentateur souhaite changer l’ordre des colonnes pour x ou y raison. Dans la
même idée, nous sélectionnons précisément les noms « Placebo » et « Antibiotic ». Ainsi, si jamais
l’utilisateur souhaite changer le nom des données, alors le programme ne fonctionnera pas non plus.
S’il veut également rajouter un groupe, il faudra modifier le programme.
De plus, nous ne sommes pas arrivés à faire en sorte de créer les deux dossiers de sortie des
fichiers à travers notre programme. L’utilisateur est forcé de les créer à la main.
Concernant les diagrammes, ceux de l’ileal et du cecal font apparaitre la fonction random pour
mettre les points (chacun représentant une souris). Ce qui implique donc que nous n’aurons jamais
exactement les mêmes graphiques. Ce n’est cependant pas très important étant donné que ce n’est
pas la donnée principale du graphique.
Enfin, concernant les valeurs logarithmes décimaux, nous avons fait en sorte de trier les
données tel que les valeurs converties en log10 soit strictement supérieur à 0 afin d’éviter des erreurs
de domaine mathématiques.
