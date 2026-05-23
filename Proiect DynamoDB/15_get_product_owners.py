import boto3
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def who_bought_this(product_id):
    print(f"\n--- Clienți care au achiziționat {product_id} ---")
    
    # Interogăm Indexul Inversat folosind SK-ul ca și cheie de căutare!
    response = table.query(
        IndexName='InvertedIndex',
        KeyConditionExpression=Key('SK').eq(product_id)
    )
    
    for item in response['Items']:
        print(f"-> Utilizatorul: {item['PK']} (Data: {item['DataAchizitie']})")

if __name__ == '__main__':
    who_bought_this('PROD#99')