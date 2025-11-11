# 🇨🇭 Data Story Project – HSLU

Ein interaktives **Data Storytelling-Project** built with [Streamlit](https://streamlit.io), created as part of the Data Visualization (DVIZ) module at the Lucerne University of Applied Sciences and Arts.
The project combines **Data Analysis and visualization**, to communicate insights from Swiss data in a clear and engaging way. 

---

##  Project Goal

This project demonstrates how data-driven visualizations can be created using Python and Streamlit.
The data are explored, processed visually, and presented within the context of a story.
The main focus areas are:
- Structured data preparation (e.g., with *pandas* und *numpy*)
- Visualization (e.g., with *matplotlib*, *seaborn*, *plotly*)
- Interactive presentation using *Streamlit*

---

## Project Structure

```plaintext
Data_Story_Project/
├── .venv_data_story/          # Virtuelle Python-Environment (not on GitHub)
├── data/                      # Datas (CSV, XLSX, JSON etc.)
│   └── E8_age_s__all_students.xls
├── Test_Streamlit.py          # Main-App (Streamlit)
├── requirements.txt           # Python-Dependences
├── Makefile                   # Automatisation (Setup, Run)
├── .gitignore                 # Ignore rules for Git
└── README.md                  # Project Documentation



⚙️ Installation & Setup
Python - Version: 3.12.9 and Git.

1️⃣ Repository klonen
git clone https://github.com/spfen/Data_Story_Project.git
cd Data_Story_Project


2️⃣ Create and activate a virtual environment.
python3 -m venv .venv_data_story
source .venv_data_story/bin/activate
(Unter Windows stattdessen: .\.venv_data_story\Scripts\activate)

3️⃣  Installation Dependences
pip install --upgrade pip
pip install -r requirements.txt

4️⃣ Start Streamlit-App 
streamlit run Test_Streamlit.py