import matplotlib.pyplot as plt
import math
import random
chemin = input ("entrez votre nom de fichier en mettant le .csv")
#list to stock days and bacterias for each groups

mouse_abx = []
days_abx = []
bacteria_abx = []
mouse_pla = []
days_pla = []
bacteria_pla = []

caecum_abx, caecum_pla = [], []
ileum_abx, ileum_pla = [], []




# read files CSV
fd = open(chemin, "r")
line = fd.readline()  # Saut de l'en-tête
line = fd.readline()  # Première ligne de données

while line != '':
    clean_line = line.replace('\n', '')

    if clean_line != '':
        data = clean_line.split(';')

        mouse = data[1]
        treatment = data[2]
        day = int(data[5])
        site = data[8].lower()
        bacteria = float(data[9])

        # Conversion bacteria in log10
        if bacteria > 0:
            bacteria = math.log10(bacteria)

            # Filter on the fecal site (Colon)
            if site == 'colon':
                if treatment == "Antibiotic":
                    mouse_abx.append(mouse)
                    days_abx.append(day)
                    bacteria_abx.append(bacteria)

                elif treatment == "Placebo":
                    mouse_pla.append(mouse)
                    days_pla.append(day)
                    bacteria_pla.append(bacteria)

            # Retrieval of organ data at day 0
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





# 1.Recover every day from the experience
unique_days = []

for d in days_abx:
    if d not in unique_days:
        unique_days.append(d)

for d in days_pla:
    if d not in unique_days:
        unique_days.append(d)

unique_days.sort()


# 2. Lists used for graf
days_mean_abx = []
mean_abx = []
min_abx = []
max_abx = []
days_mean_pla = []
mean_pla = []
min_pla = []
max_pla = []


# 3. Calculate the average, minimum and maximum for each day
for current_day in unique_days:

    # Groupe Antibiotic
    valeurs_jour_abx = []

    for i in range(len(days_abx)):
        if days_abx[i] == current_day:
            valeurs_jour_abx.append(bacteria_abx[i])

    if len(valeurs_jour_abx) > 0:
        days_mean_abx.append(current_day)
        mean_abx.append(sum(valeurs_jour_abx) / len(valeurs_jour_abx))
        min_abx.append(min(valeurs_jour_abx))
        max_abx.append(max(valeurs_jour_abx))

    # Group Placebo
    valeurs_jour_pla = []

    for i in range(len(days_pla)):
        if days_pla[i] == current_day:
            valeurs_jour_pla.append(bacteria_pla[i])

    if len(valeurs_jour_pla) > 0:
        days_mean_pla.append(current_day)
        mean_pla.append(sum(valeurs_jour_pla) / len(valeurs_jour_pla))
        min_pla.append(min(valeurs_jour_pla))
        max_pla.append(max(valeurs_jour_pla))


# 4. Creation of the faecal bacteria graph
figure, axes = plt.subplots()

# Group Antibiotic in red
axes.plot(days_mean_abx, mean_abx, color='red',
          linestyle='--', linewidth=1, alpha=0.3, label='Antibiotic')

axes.fill_between(days_mean_abx, min_abx, max_abx,
                  color='red', alpha=0.16)

# Group Placebo in blue
axes.plot(days_mean_pla, mean_pla, color='blue',
          linestyle='--', linewidth=1, alpha=0.3, label='Placebo')

axes.fill_between(days_mean_pla, min_pla, max_pla,
                  color='blue', alpha=0.16)

# Title, unities and legend
axes.set_title('Fecal live bacteria', fontsize=14)
axes.set_xlabel('Washout day', fontsize=12)
axes.set_ylabel('log10(live bacteria/wet g)', fontsize=12)

axes.grid(True, linestyle='--', color='gray')
axes.legend(loc='center', bbox_to_anchor=(0.95, 0.5))

plt.savefig('images/fecal.png', dpi=300)
plt.show()


# 5. Diagram of the cecum whisker
fig_caecum, ax_caecum = plt.subplots()

data_caecum = [caecum_pla, caecum_abx]

box_caecum = ax_caecum.boxplot(data_caecum, positions=[1, 2], widths=0.15,
                               patch_artist=True, showfliers=False,
                               medianprops={'color': 'gray'},
                               whiskerprops={'color': 'gray'},
                               capprops={'color': 'gray'})

# Colors of the boxes: Placebo in blue, ABX in red
box_caecum['boxes'][0].set_facecolor('blue')
box_caecum['boxes'][0].set_edgecolor('blue')
box_caecum['boxes'][0].set_alpha(0.25)

box_caecum['boxes'][1].set_facecolor('red')
box_caecum['boxes'][1].set_edgecolor('red')
box_caecum['boxes'][1].set_alpha(0.25)

#Abscissa of points: position of the box +/- 10% maximum (random)
x_caecum_abx = []
for i in range(len(caecum_abx)):
    x_caecum_abx.append(2 + random.uniform(-0.1, 0.1))

x_caecum_pla = []
for i in range(len(caecum_pla)):
    x_caecum_pla.append(1 + random.uniform(-0.1, 0.1))

# Representation of each point
ax_caecum.plot(x_caecum_abx, caecum_abx, linestyle='None', marker='o',
               color='red', alpha=0.3, markersize=6, label='ABX')
ax_caecum.plot(x_caecum_pla, caecum_pla, linestyle='None', marker='o',
               color='blue', alpha=0.3, markersize=6, label='Placebo')

# Title, unities et legend
ax_caecum.set_xticklabels(['', ''])
ax_caecum.set_title('Cecal live bacteria', fontsize=14)
ax_caecum.set_xlabel('Treatment', fontsize=12)
ax_caecum.set_ylabel('log10(live bacteria/wet g)', fontsize=12)

ax_caecum.grid(True, linestyle='--', color='gray')
ax_caecum.legend([box_caecum['boxes'][1], box_caecum['boxes'][0]],
                 ['ABX', 'Placebo'], loc='center', bbox_to_anchor=(0.95, 0.5))

plt.savefig('images/cecal.png', dpi=300)
plt.show()


# 6. Moutach Diagram of the ileum
fig_ileum, ax_ileum = plt.subplots()

data_ileum = [ileum_pla, ileum_abx]

#random point

x_ileum_abx = []
for i in range(len(ileum_abx)):
    x_ileum_abx.append(2 + random.uniform(-0.1, 0.1))

x_ileum_pla = []
for i in range(len(ileum_pla)):
    x_ileum_pla.append(1 + random.uniform(-0.1, 0.1))

ax_ileum.plot(x_ileum_abx, ileum_abx, linestyle='None', marker='o',
              color='red', alpha=0.3, markersize=6, label='ABX')
ax_ileum.plot(x_ileum_pla, ileum_pla, linestyle='None', marker='o',
              color='blue', alpha=0.3, markersize=6, label='Placebo')
box_ileum = ax_ileum.boxplot(data_ileum, positions=[1, 2], widths=0.15,
                             patch_artist=True, showfliers=False,
                             medianprops={'color': 'gray'},
                             whiskerprops={'color': 'gray'},
                             capprops={'color': 'gray'})

# Colors of the boxes: Placebo in blue, ABX in red
box_ileum['boxes'][0].set_facecolor('blue')
box_ileum['boxes'][0].set_edgecolor('blue')
box_ileum['boxes'][0].set_alpha(0.25)

box_ileum['boxes'][1].set_facecolor('red')
box_ileum['boxes'][1].set_edgecolor('red')
box_ileum['boxes'][1].set_alpha(0.25)

# Tit;e, unities et legend
ax_ileum.set_xticklabels(['', ''])
ax_ileum.set_title('Ileal live bacteria', fontsize=14)
ax_ileum.set_xlabel('Treatment', fontsize=12)
ax_ileum.set_ylabel('log10(live bacteria/wet g)', fontsize=12)

ax_ileum.grid(True, linestyle='--', color='gray')
ax_ileum.legend([box_ileum['boxes'][1], box_ileum['boxes'][0]],
                ['ABX', 'Placebo'], loc='center', bbox_to_anchor=(0.95, 0.5))

plt.savefig('images/ileal.png', dpi=300)
plt.show()


# 7. Creation of CSV files 

# CSV files for fecal bacteria
fd_out_fecal = open("output/fecal_filtered.csv", "w")

fd_out_fecal.write("mouse_id;treatment;experimental_day;counts_live_bacteria\n")

for i in range(len(days_abx)):
    fd_out_fecal.write(
        f"{mouse_abx[i]};Antibiotic;{days_abx[i]};{bacteria_abx[i]}\n")

for i in range(len(days_pla)):
    fd_out_fecal.write(
        f"{mouse_pla[i]};Placebo;{days_pla[i]};{bacteria_pla[i]}\n")

fd_out_fecal.close()


# CSV file for the cecum
fd_out_caecum = open("output/cecal_filtered.csv", "w")

fd_out_caecum.write("treatment;counts_live_bacteria\n")

for val in caecum_abx:
    fd_out_caecum.write(f"Antibiotic;{val}\n")

for val in caecum_pla:
    fd_out_caecum.write(f"Placebo;{val}\n")

fd_out_caecum.close()


#CSV file for the ileum
fd_out_ileum = open("output/ileal_filtered.csv", "w")

fd_out_ileum.write("treatment;counts_live_bacteria\n")

for val in ileum_abx:
    fd_out_ileum.write(f"Antibiotic;{val}\n")

for val in ileum_pla:
    fd_out_ileum.write(f"Placebo;{val}\n")

fd_out_ileum.close()