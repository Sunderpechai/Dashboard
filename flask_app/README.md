# Flask Dashboard

This directory contains a standalone Flask application that replaces the original Next.js dashboard. It uses basic HTML/CSS (no React) and a SQLite database to store machine data.

## Getting started

1. **Install dependencies:**
   ```bash
   cd flask_app
   python -m pip install -r requirements.txt
   ```

2. **Run the server:**
   ```bash
   python app.py
   ```
   The dashboard will be available at http://localhost:5000/.

3. **API for ESP device**
   Send JSON payloads to `/api/machine`:
   ```bash
   curl -X POST -H "Content-Type: application/json" \
     -d '{"name":"Press A","status":"Running","product":"Widget","customer":"Acme"}' \
     http://localhost:5000/api/machine
   ```
   The endpoint will insert or update a machine record and the dashboard will automatically reflect new values when refreshed.

## Structure

- `app.py` – Flask application with routes and database model
- `templates/dashboard.html` – Jinja2 template for the dashboard
- `static/css/style.css` – Stylesheet for layout and colours
- `requirements.txt` – Python dependencies
- `data.db` – SQLite database created at runtime

## Notes

- The original Next.js code under `src/` is not used by this Flask application. You can remove or archive it if you no longer need it.
- Minimal JavaScript is included only to keep the clock updated; the core dashboard uses HTML and CSS.
