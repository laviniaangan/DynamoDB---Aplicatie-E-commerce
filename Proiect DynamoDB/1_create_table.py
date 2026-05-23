import boto3

# Inițializăm conexiunea cu DynamoDB (asigură-te că regiunea e corectă)
dynamodb = boto3.client('dynamodb', region_name='eu-north-1')

def create_ecommerce_table():
    try:
        print("Se trimite cererea către AWS pentru crearea tabelei ECommerceStore...")
        
        # Definim structura tabelei
        response = dynamodb.create_table(
            TableName='ECommerceStore',
            KeySchema=[
                {'AttributeName': 'PK', 'KeyType': 'HASH'},  # Cheia de Partiție
                {'AttributeName': 'SK', 'KeyType': 'RANGE'}  # Cheia de Sortare
            ],
            AttributeDefinitions=[
                {'AttributeName': 'PK', 'AttributeType': 'S'}, # S înseamnă String
                {'AttributeName': 'SK', 'AttributeType': 'S'}  # S înseamnă String
            ],
            BillingMode='PAY_PER_REQUEST' # Scalare automată, ideal pentru Free Tier
        )
        
        print("Comanda a fost acceptată!")
        print("Statusul curent al tabelei:", response['TableDescription']['TableStatus'])
        print("Așteaptă câteva secunde ca AWS să o aloce fizic pe servere.")
        
    except Exception as e:
        print("A apărut o eroare la crearea tabelei:")
        print(e)

if __name__ == '__main__':
    create_ecommerce_table()