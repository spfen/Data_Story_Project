setup:
	python3 -m venv .venv_data_story
	source .venv_data_story/bin/activate && pip install --upgrade pip && pip install -r requirements.txt

run:
	source .venv_data_story/bin/activate && streamlit run Test_Streamlit.py
