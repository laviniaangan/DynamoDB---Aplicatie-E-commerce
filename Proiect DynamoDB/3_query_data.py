import boto3
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def get_user_data(user_id):
    print(f"\n--- Se caută datele pentru {user_id} ---")
    
    # Query: Căutăm tot ce aparține de acest User (Profil + Comenzi)
    response = table.query(
        KeyConditionExpression=Key('PK').eq(user_id)
    )
    
    for item in response['Items']:
        if item['SK'] == 'METADATA':
            print(f"Profil Utilizator: {item['Nume']} ({item['Email']})")
        elif item['SK'].startswith('ORDER#'):
            print(f"Comandă găsită: ID {item['SK']}, Total: {item['TotalComanda']} RON, Status: {item['Status']}")

if __name__ == '__main__':
    get_user_data('USER#101')