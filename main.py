import os
from dotenv import load_dotenv
from api_client import fetch_bundesliga_data
from data_manager import DataManager
from visualizer import ChartVisualizer

def main():
    load_dotenv()
    api_key = os.getenv('API_KEY_BUNDESLIGA')

    raw_json = fetch_bundesliga_data(api_key)

    manager = DataManager(raw_json)
    df_clean = manager.process_standings()

    viz = ChartVisualizer()
    viz.render_bar_chart(df_clean)

if __name__ == "__main__":
    main()