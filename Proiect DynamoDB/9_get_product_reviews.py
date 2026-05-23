import boto3
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def get_product_page(product_id):
    print(f"\n--- Generare pagină produs pentru {product_id} ---")
    
    # Query care aduce tot ce ține de acest PROD#
    response = table.query(
        KeyConditionExpression=Key('PK').eq(product_id)
    )
    
    items = response['Items']
    
    # Separăm datele primite
    produs = next((item for item in items if item['SK'] == 'METADATA'), None)
    recenzii = [item for item in items if item['SK'].startswith('REVIEW#')]
    
    if produs:
        print(f"PRODUS: {produs['NumeProdus']} | Preț: {produs['Pret']} RON")
        print(f"RECENZII ({len(recenzii)}):")
        for r in recenzii:
            # AICI ESTE MODIFICAREA: Folosim int() pentru a converti Decimal-ul
            stele = "★" * int(r['Rating'])
            print(f"  {stele} - \"{r['Comentariu']}\" ({r['DataReview']})")
    else:
        print("Produsul nu a fost găsit.")

if __name__ == '__main__':
    get_product_page('PROD#99')