import json
import pandas as pd

# Transformation

def transform_data_callable (data_json):
    rows = []
    columns_names = ['startDate','symbol', 'quarter', 'country', 'year', 'name', 'value', 'unit', 'label', 'city', 'endDate']
    
    for file_path in data_json[:1000]:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.loads(f.read(), strict=False)
                
            # Extraction des colonnes
            startDate = data.get('startDate')
            symbol = data.get('symbol')
            quarter = data.get('quarter')
            country = data.get('country')
            year = data.get('year')
            name = data.get('name')
            city = data.get('city')
            endDate = data.get('endDate')
            
            # Extraction des colonnes imbriquées
            finance_data = data.get('data', data)
            for i in ['bs', 'cf','ic']: 
                items = finance_data.get(i, [])

                if isinstance(items, list):
                    for item in items:
                        value = item.get('value')
                        unit = item.get('unit')
                        label = item.get('label')

                        rows.append([startDate, symbol, quarter, country, year, name, value, unit, label, city, endDate])
        
        except Exception as e:  
            print(f"Erreur avec le fichier {file_path.name} : {e}")

    # Création du DataFrame (En dehors de la boucle for, collé à 4 espaces)
    transform_data = pd.DataFrame(rows, columns=columns_names)
    print(f"Transformation terminée. Nombre de lignes générées : {len(transform_data)}")

    return transform_data.to_dict(orient='records')      