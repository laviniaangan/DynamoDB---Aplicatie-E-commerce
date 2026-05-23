import boto3
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def query_catalog(filtru_subcategorie):
    print(f"\n--- Se caută produsele pentru: {filtru_subcategorie if filtru_subcategorie else 'Toate Electronicele'} ---")
    
    if filtru_subcategorie == "":
        # Aducem TOT catalogul de electronice
        conditie = Key('PK').eq('CAT#Electronice')
    else:
        # Aducem doar o ramură (ex: Audio# sau Laptopuri#Gaming#)
        conditie = Key('PK').eq('CAT#Electronice') & Key('SK').begins_with(filtru_subcategorie)
        
    response = table.query(KeyConditionExpression=conditie)
    
    for item in response['Items']:
        # Despărțim SK-ul pentru a afișa frumos ierarhia
        bucati_sk = item['SK'].split('#') 
        categorie = bucati_sk[0]
        subcategorie = bucati_sk[1]
        
        print(f"-> [{categorie} > {subcategorie}] {item['NumeProdus']} - {item['Pret']} RON")

if __name__ == '__main__':
    # Testăm cele 3 niveluri de adâncime:
    
    # Nivel 1: Tot catalogul
    query_catalog("")
    
    # Nivel 2: Doar secțiunea Audio (include și căști și boxe)
    query_catalog("Audio#")
    
    # Nivel 3: Filtrare ultra-specifică (Doar laptopuri de gaming)
    query_catalog("Laptopuri#Gaming#")