# Bundestats 🇩🇪⚽

Bundestats is a robust Python-based analytical tool that fetches real-time Bundesliga data and generates professional-grade visualizations. Unlike standard table displays, this application focuses on **data integrity** and **dynamic UI rendering**.

## Key Technical Highlights
* **Modular Architecture:** Built using an Object-Oriented approach, separating API communication, data processing, and visualization logic.
* **Real-Time Data Pipelines:** Connects to the Football-Data.org REST API with secure credential management via `.env`.
* **Complex Graphics Processing:** Implements a custom pipeline to download and convert vector graphics (`SVG`) to raster (`PNG`) in-memory using `svglib` and `ReportLab`.
* **Data Normalization:** Custom mapping system to handle special characters and official naming conventions (e.g., `1. FC Köln`, `M'gladbach`).

## Tech Stack
* **Language:** Python 3.x
* **Data Science:** Pandas (Data Modeling)
* **Visualization:** Matplotlib (Advanced Plotting)
* **Image Processing:** Pillow, svglib, ReportLab
* **Networking:** Requests

## Installation & Setup
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`.
3. Add your API Key to a `.env` file: `API_KEY_BUNDESLIGA=your_key`.
4. Run `main.py`.

## Preview
![Bundesliga Standings Chart](preview.png)

---
**Author:** Andrés Castañeda  