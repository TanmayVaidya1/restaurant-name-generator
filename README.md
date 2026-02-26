# Restaurant Name Generator (Streamlit)

Small Streamlit app that uses an LLM to generate a restaurant name and menu items.

**Prerequisites**
- Python 3.8+
- An OpenAI API key (or other LLM credentials) saved in an environment variable or `.env` file

**Recommended packages**
- streamlit
- python-dotenv
- openai
- langchain

If you have a `requirements.txt`, install with:

```bash
pip install -r requirements.txt
```

Otherwise install suggested packages:

```bash
pip install streamlit python-dotenv openai langchain
```

**Add your API key**
Create a `.env` file in the project root with:

```
OPENAI_API_KEY=sk-...
```

Or set the environment variable in your shell before running.

**Run the app**
From the project folder run:

```bash
streamlit run main.py
```

On Windows using PowerShell or CMD the same command works; Streamlit will open a browser window (or show a local URL).

**Files**
- `main.py`: Streamlit UI and app entrypoint
- `langchain_helper.py`: LLM-related helper that generates the restaurant name and menu items

**Troubleshooting**
- If you see TypeError about string indices, ensure the helper returns a dictionary with keys `restaurant_name` and `menu_items`.
- If Streamlit doesn't start, check Python path and that `streamlit` is installed in the active environment.

If you want, I can also add a `requirements.txt` based on imports in the repo.
