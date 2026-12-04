conc = float(input())
volume = float(input())
mass_mcg = (conc * volume) / 1000

print(f"{mass_mcg:.3f} мкг")