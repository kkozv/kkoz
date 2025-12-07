import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(layout="wide")
st.title("Święty Mikołaj w Streamlit")

# Ustawienia wykresu
fig, ax = plt.subplots(figsize=(12, 8))
ax.set_xlim(0, 12)
ax.set_ylim(0, 10)
ax.axis('off') # Ukryj osie

# --- Rysowanie Świętego Mikołaja (Lewa Strona) ---

# Głowa (Kolor skóry)
ax.scatter(2.5, 6.0, s=4000, color='#FFDBAC', edgecolors='black', linewidth=1)

# Czapka Mikołaja (Czerwony)
# Główna część czapki
hat_x = [1.8, 3.2, 3.0, 2.0, 1.8]
hat_y = [6.8, 6.8, 8.0, 8.0, 6.8]
ax.fill(hat_x, hat_y, color='#CC0000', edgecolor='black')

# Białe futerko na dole czapki
ax.plot([1.6, 3.4], [6.8, 6.8], linewidth=15, color='white', solid_capstyle='round')

# Pompon na czapce (Biały)
ax.scatter(2.5, 8.0, s=600, color='white', edgecolors='black', linewidth=1)

# Oczy
ax.scatter([2.2, 2.8], [6.2, 6.2], s=40, color='black')

# Nos
ax.scatter(2.5, 5.8, s=150, color='red', edgecolors='black', linewidth=1)


# Broda (Biały)
beard_x = [1.5, 3.5, 3.5, 2.5, 1.5]
beard_y = [5.5, 5.5, 4.0, 3.0, 4.0]
beard_curve_x = np.linspace(1.5, 3.5, 50)
beard_curve_y = 0.5 * np.sin(beard_curve_x * 2 - 5) + 4.5 # Delikatna krzywa na brodzie
ax.fill(np.concatenate([beard_x[:2], beard_curve_x, beard_x[2:]]),
         np.concatenate([beard_y[:2], beard_curve_y, beard_y[2:]]),
         color='white', edgecolor='black')


# Korpus (Czerwony Strój)
body_x = [1.5, 3.5, 4.0, 1.0, 1.5]
body_y = [4.0, 4.0, 0.5, 0.5, 4.0]
ax.fill(body_x, body_y, color='#CC0000', edgecolor='black')

# Biały pasek na stroju
ax.plot([1.8, 3.2], [3.5, 3.5], linewidth=12, color='white', solid_capstyle='round')

# Ręce (Czerwony Strój i białe mankiety)
# Lewa ręka
ax.plot([1.2, 0.8], [3.0, 2.0], color='#CC0000', linewidth=15, solid_capstyle='round', zorder=1)
ax.plot([0.7, 0.9], [2.1, 1.9], color='white', linewidth=8, solid_capstyle='round', zorder=2) # Mankiet

# Prawa ręka
ax.plot([3.8, 4.2], [3.0, 2.0], color='#CC0000', linewidth=15, solid_capstyle='round', zorder=1)
ax.plot([4.1, 4.3], [1.9, 2.1], color='white', linewidth=8, solid_capstyle='round', zorder=2) # Mankiet

# Dodatkowo usunąłem `plt.show()` i użyłem `st.pyplot(fig)` by wyświetlić wykres w Streamlit
st.pyplot(fig)
