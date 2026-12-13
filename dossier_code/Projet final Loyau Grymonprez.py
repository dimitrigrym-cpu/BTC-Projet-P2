import math
import random
import matplotlib.pyplot as plt


# ----------------------------------------------------------------------
#Reading and sorting data
# ----------------------------------------------------------------------
def reading_files(chemin, mouse_abx, days_abx, bacteria_abx,
                 mouse_pla, days_pla, bacteria_pla,
                 caecum_abx, caecum_pla, ileum_abx, ileum_pla):
    # Conversion in log10
    fd = open(chemin, "r")
    line = fd.readline()  # Saut de l'en-tête
    line = fd.readline()  # Première ligne de données

    while line != '':
        clean_line = line.replace('\n', '')

        if clean_line != '':
            data = clean_line.split(';')

            # On enlève les espaces inutiles
            mouse = data[1].replace(' ', '')
            treatment = data[2].replace(' ', '')
            day = int(data[5])
            site = data[8].replace(' ', '').lower()
            bacteria = float(data[9])

            # Conversion in log10
            if bacteria > 0:
                bacteria = math.log10(bacteria)

                # Fecal Site
                if site == 'colon':
                    if treatment == "Antibiotic":
                        mouse_abx.append(mouse)
                        days_abx.append(day)
                        bacteria_abx.append(bacteria)

                    elif treatment == "Placebo":
                        mouse_pla.append(mouse)
                        days_pla.append(day)
                        bacteria_pla.append(bacteria)

                # caecum and ileum for day 0
                if day == 0:

                    if site == 'caecum':
                        if treatment == "Antibiotic":
                            caecum_abx.append(bacteria)

                        elif treatment == "Placebo":
                            caecum_pla.append(bacteria)

                    elif site == 'ileum':
                        if treatment == "Antibiotic":
                            ileum_abx.append(bacteria)

                        elif treatment == "Placebo":
                            ileum_pla.append(bacteria)

        line = fd.readline()

    fd.close()


# ----------------------------------------------------------------------
# Calculs
# ----------------------------------------------------------------------
def recup_days(days_abx, days_pla):
    # creation of the sorted lists
    unique_days = []

    for d in days_abx:
        if d not in unique_days:
            unique_days.append(d)

    for d in days_pla:
        if d not in unique_days:
            unique_days.append(d)

    unique_days.sort()
    return unique_days


def calcul_stats(days, bacteria, unique_days,
                   days_mean, mean, mini, maxi):
    #Calcs of max, min and average
    for current_day in unique_days:
        valeurs_jour = []

        for i in range(len(days)):
            if days[i] == current_day:
                valeurs_jour.append(bacteria[i])

        if len(valeurs_jour) > 0:
            days_mean.append(current_day)
            mean.append(sum(valeurs_jour) / len(valeurs_jour))
            mini.append(min(valeurs_jour))
            maxi.append(max(valeurs_jour))


# ----------------------------------------------------------------------
# Grafs
# ----------------------------------------------------------------------
def trace_fecal(days_abx, bacteria_abx, days_pla, bacteria_pla,
                 unique_days, chemin_image):
    # Listes use for grafs
    days_mean_abx = []
    mean_abx = []
    min_abx = []
    max_abx = []

    days_mean_pla = []
    mean_pla = []
    min_pla = []
    max_pla = []

    calcul_stats(days_abx, bacteria_abx, unique_days,
                   days_mean_abx, mean_abx, min_abx, max_abx)
    calcul_stats(days_pla, bacteria_pla, unique_days,
                   days_mean_pla, mean_pla, min_pla, max_pla)

    figure, axes = plt.subplots()

    #Antibiotic in red
    axes.plot(days_mean_abx, mean_abx, color='red',
              linestyle='--', linewidth=1, alpha=0.3, label='Antibiotic')

    axes.fill_between(days_mean_abx, min_abx, max_abx,
                      color='red', alpha=0.16)

    #Placebo in blue
    axes.plot(days_mean_pla, mean_pla, color='blue',
              linestyle='--', linewidth=1, alpha=0.3, label='Placebo')

    axes.fill_between(days_mean_pla, min_pla, max_pla,
                      color='blue', alpha=0.16)

    # legend
    axes.set_title('Fecal live bacteria', fontsize=14)
    axes.set_xlabel('Washout day', fontsize=12)
    axes.set_ylabel('log10(live bacteria/wet g)', fontsize=12)

    axes.grid(True, linestyle='--', color='gray')
    axes.legend(loc='center', bbox_to_anchor=(0.95, 0.5))

    plt.savefig(chemin_image, dpi=300)
    plt.show()


def trace_organe(data_pla, data_abx, titre, chemin_image):
    #moustach box
    figure, axes = plt.subplots()

    data_organe = [data_pla, data_abx]

    boites = axes.boxplot(data_organe, positions=[1, 2], widths=0.15,
                          patch_artist=True, showfliers=False,
                          medianprops={'color': 'gray'},
                          whiskerprops={'color': 'gray'},
                          capprops={'color': 'gray'})

    # Couleurs des boîtes : Placebo en bleu, ABX en rouge
    boites['boxes'][0].set_facecolor('blue')
    boites['boxes'][0].set_edgecolor('blue')
    boites['boxes'][0].set_alpha(0.25)

    boites['boxes'][1].set_facecolor('red')
    boites['boxes'][1].set_edgecolor('red')
    boites['boxes'][1].set_alpha(0.25)

    # abciss of points
    x_abx = []
    for i in range(len(data_abx)):
        x_abx.append(2 + random.uniform(-0.1, 0.1))

    x_pla = []
    for i in range(len(data_pla)):
        x_pla.append(1 + random.uniform(-0.1, 0.1))

    # Points representation
    axes.plot(x_abx, data_abx, linestyle='None', marker='o',
              color='red', alpha=0.3, markersize=6, label='ABX')
    axes.plot(x_pla, data_pla, linestyle='None', marker='o',
              color='blue', alpha=0.3, markersize=6, label='Placebo')

    # Legend
    axes.set_xticklabels(['', ''])
    axes.set_title(titre, fontsize=14)
    axes.set_xlabel('Treatment', fontsize=12)
    axes.set_ylabel('log10(live bacteria/wet g)', fontsize=12)

    axes.grid(True, linestyle='--', color='gray')
    axes.legend([boites['boxes'][1], boites['boxes'][0]],
                ['ABX', 'Placebo'], loc='center', bbox_to_anchor=(0.95, 0.5))

    plt.savefig(chemin_image, dpi=300)
    plt.show()


# ----------------------------------------------------------------------
# Writing of CSV files
# ----------------------------------------------------------------------
def write_fecal(mouse_abx, days_abx, bacteria_abx,
                     mouse_pla, days_pla, bacteria_pla, chemin_sortie):
    fd_out = open(chemin_sortie, "w")

    fd_out.write("mouse_id;treatment;experimental_day;counts_live_bacteria\n")

    for i in range(len(days_abx)):
        fd_out.write(
            f"{mouse_abx[i]};Antibiotic;{days_abx[i]};{bacteria_abx[i]}\n")

    for i in range(len(days_pla)):
        fd_out.write(
            f"{mouse_pla[i]};Placebo;{days_pla[i]};{bacteria_pla[i]}\n")

    fd_out.close()


def write_organe(data_abx, data_pla, chemin_sortie):
    # Use for caecum and iléon
    fd_out = open(chemin_sortie, "w")

    fd_out.write("treatment;counts_live_bacteria\n")

    for val in data_abx:
        fd_out.write(f"Antibiotic;{val}\n")

    for val in data_pla:
        fd_out.write(f"Placebo;{val}\n")

    fd_out.close()


# ----------------------------------------------------------------------
# Main program
# ----------------------------------------------------------------------
def analyse():
    chemin = input("entrez votre nom de fichier en mettant le .csv")

    # List to stock each day and bacteria for each days
    mouse_abx = []
    days_abx = []
    bacteria_abx = []
    mouse_pla = []
    days_pla = []
    bacteria_pla = []

    caecum_abx, caecum_pla = [], []
    ileum_abx, ileum_pla = [], []

    # 1. Reading and sorting
    reading_files(chemin, mouse_abx, days_abx, bacteria_abx,
                 mouse_pla, days_pla, bacteria_pla,
                 caecum_abx, caecum_pla, ileum_abx, ileum_pla)
    unique_days = recup_days(days_abx, days_pla)

    # 2. Grafs
    trace_fecal(days_abx, bacteria_abx, days_pla, bacteria_pla,
                 unique_days, 'images/fecal.png')
    trace_organe(caecum_pla, caecum_abx,
                  'Cecal live bacteria', 'images/cecal.png')
    trace_organe(ileum_pla, ileum_abx,
                  'Ileal live bacteria', 'images/ileal.png')

    # 3. CSV files create
    write_fecal(mouse_abx, days_abx, bacteria_abx,
                     mouse_pla, days_pla, bacteria_pla,
                     "output/fecal_filtered.csv")
    write_organe(caecum_abx, caecum_pla, "output/cecal_filtered.csv")
    write_organe(ileum_abx, ileum_pla, "output/ileal_filtered.csv")


analyse()