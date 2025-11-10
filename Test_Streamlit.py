import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("🇨🇭 Meine Data Story: Trends in der Schweiz")

# Beispiel-Daten laden
data = pd.DataFrame({
    "Jahr": [2010, 2015, 2020, 2025],
    "Bevölkerung (Mio)": [7.8, 8.3, 8.7, 9.0]
})

# Interaktive Auswahl
jahr = st.slider("Wähle ein Jahr", 2010, 2025, 2020)

# Daten anzeigen
st.write("Daten bis zum Jahr", jahr)
st.dataframe(data[data["Jahr"] <= jahr])

# Visualisierung
fig, ax = plt.subplots()
ax.plot(data["Jahr"], data["Bevölkerung (Mio)"], marker="o")
ax.set_title("Bevölkerungsentwicklung Schweiz")
st.pyplot(fig)

st.markdown("""
💡 *Dies ist ein Beispiel für eine interaktive Datenstory mit Streamlit.*
""")
