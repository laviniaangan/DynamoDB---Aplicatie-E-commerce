import boto3
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def get_orders_by_status(status_value):
    print(f"\n--- Raport GSI: Se caută toate comenzile globale cu statusul [{status_value}] ---")
    
    # Observă parametrul IndexName! Acum căutăm în index, nu în tabela principală.
    response = table.query(
        IndexName='StatusIndex',
        KeyConditionExpression=Key('Status').eq(status_value)
    )
    
    if not response['Items']:
        print("Nu s-au găsit comenzi cu acest status.")
    else:
        for item in response['Items']:
            # Deși căutăm după Status, avem acces la cine a făcut comanda (PK) și ID-ul ei (SK)
            print(f"-> Comanda {item['SK']} apartinând lui {item['PK']} | Total: {item['TotalComanda']} RON | Data: {item['DataComenzii']}")

if __name__ == '__main__':
    get_orders_by_status('EXPEDIAT')