import pandas as pd

class DataManager:
    def __init__(self, raw_data):
        self.raw_data = raw_data

    def process_standings(self):
        tabla = self.raw_data['standings'][0]['table']
        lista_equipos = []
        for entrada in tabla:
            lista_equipos.append({
                'Equipo': entrada['team']['shortName'],
                'Puntos': entrada['points'],
                'EscudoUrl': entrada['team']['crest'] # Save URL
            })
        
        df = pd.DataFrame(lista_equipos)
        return df.sort_values(by='Puntos', ascending=False)