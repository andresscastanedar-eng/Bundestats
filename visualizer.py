import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import requests
from io import BytesIO
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPM
from PIL import Image

class ChartVisualizer:
    def __init__(self):
        # Colors dictionary
        self.colores_equipos = {
            'Leverkusen': '#E32221', 'München': '#DC052D', 'Dortmund': '#FDE100',
            'Stuttgart': '#E32221', 'Leipzig': '#001D4B', 'Frankfurt': '#E32221',
            'Hoffenheim': '#005CA9', 'Freiburg': '#D3010C', 'Heidenheim': '#E32221',
            'Bremen': '#008E58', 'Augsburg': '#BA1A3E', 'Wolfsburg': '#65B32E',
            "M'gladbach": '#221F1F', 'Bochum': '#005CA9', '1. FC Köln': '#D3010C',
            'Mainz': '#ED1C24', 'St. Pauli': '#4D3625', 'Holstein Kiel': '#0054A6'
        }

    def _get_crest_image(self, url, zoom=0.15):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            # Bytes buffer for download content
            input_data = BytesIO(response.content)
            
            if url.lower().endswith('.svg'):
                drawing = svg2rlg(input_data)
                png_buffer = BytesIO()
                renderPM.drawToFile(drawing, png_buffer, fmt="PNG")
                
                # 3. Buffer reverb
                png_buffer.seek(0)
                img = Image.open(png_buffer)
            else:
                img = Image.open(input_data)
            
            return OffsetImage(img, zoom=zoom)
            
        except Exception as e:
            print(f"Error técnico con el escudo {url}: {e}")
            return None

    def render_bar_chart(self, df):
        # Aesthetic configuration
        plt.style.use('seaborn-v0_8-whitegrid')
        fig, ax = plt.subplots(figsize=(15, 8))
        
        # Colors generation
        colores = [self.colores_equipos.get(e, '#BDBDBD') for e in df['Equipo']]
        
        bars = ax.bar(df['Equipo'], df['Puntos'], color=colores, edgecolor='#333333', linewidth=1)
        
        print("Descargando y posicionando escudos... esto tomará un momento.")
        
        for i, bar in enumerate(bars):
            equipo_nombre = df.iloc[i]['Equipo']
            url_escudo = df.iloc[i]['EscudoUrl']
            
            # Bars position
            x_pos = bar.get_x() + bar.get_width() / 2
            y_pos = bar.get_height()

            off_img = self._get_crest_image(url_escudo)
            if off_img:
                ab = AnnotationBbox(off_img, (x_pos, y_pos),
                                    xybox=(0, 30), # Distancia sobre la barra
                                    xycoords='data',
                                    boxcoords="offset points",
                                    frameon=False)
                ax.add_artist(ab)

            ax.text(x_pos, y_pos + 6, f"{int(y_pos)} pts", 
                    ha='center', va='bottom', fontsize=10, fontweight='bold', color='#444444')

        # Titles customization
        ax.set_title('Bundesliga: Aktuelle Tabelle (Echtzeit)', fontsize=18, fontweight='bold', pad=40)
        ax.set_ylabel('Punkte (Puntos)', fontsize=12, fontweight='bold')
        
        # Badgets limits
        ax.set_ylim(0, df['Puntos'].max() + 15)
        
        plt.xticks(rotation=45, ha='right', fontsize=11)
        plt.tight_layout()
        
        print("¡Gráfica generada con éxito!")
        plt.show()