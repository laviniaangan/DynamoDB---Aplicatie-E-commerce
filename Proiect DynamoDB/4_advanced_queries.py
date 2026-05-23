import boto3
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def get_only_user_orders(user_id):
    print(f"\n--- Scenariul 1: Se extrage DOAR istoricul de comenzi pentru {user_id} ---")
    
    # Folosim begins_with pentru a ignora 'METADATA' (profilul) și a aduce doar comenzile
    response = table.query(
        KeyConditionExpression=Key('PK').eq(user_id) & Key('SK').begins_with('ORDER#')
    )
    
    if not response['Items']:
        print("Nu s-au găsit comenzi.")
    else:
        for item in response['Items']:
            print(f"-> Comanda {item['SK']} din {item['DataComenzii']}: {item['TotalComanda']} RON ({item['Status']})")

def get_product_details(product_id):
    print(f"\n--- Scenariul 2: Se extrag detaliile produsului {product_id} ---")
    
    # Căutăm exact produsul dorit
    response = table.query(
        KeyConditionExpression=Key('PK').eq(product_id) & Key('SK').eq('METADATA')
    )
    
    for item in response['Items']:
         print(f"-> {item['NumeProdus']} | Categorie: {item['Categorie']} | Preț: {item['Pret']} RON | Stoc: {item['Stoc']} buc.")

if __name__ == '__main__':
    get_only_user_orders('USER#101')
    get_product_details('PROD#99')