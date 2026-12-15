# Smart Study Planner — Web App Upgrade

This upgrade keeps your existing Python algorithms and Streamlit dashboard. It adds a separate HTML/CSS/JavaScript frontend served by Flask.

## Run the new web-app interface

1. Extract this ZIP.
2. Open the `Smart-Study-Planner` folder in VS Code.
3. Open Terminal in VS Code.
4. Install dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

5. Start the web app:

   ```powershell
   py web_app.py
   ```

6. Open this address in your browser:

   `http://127.0.0.1:5000`

## Existing Streamlit dashboard

Your original Streamlit dashboard is preserved. To run it instead:

```powershell
py -m streamlit run dashboard/app.py
```

## What was added

- `web_app.py`: Flask backend and API; imports the existing algorithms.
- `templates/index.html`: page structure.
- `static/style.css`: responsive app styling.
- `static/app.js`: dynamic subject form, validation, API call, result table and charts.
- `requirements.txt`: dependencies.

The sample subjects are prefilled from your original `data/subjects.csv`. You can edit or remove them in the browser. The web version accepts up to 20 subjects because the Brute Force method checks every combination.

Execution time is measured during each run and will vary by computer.
