import boto3

dynamodb = boto3.client('dynamodb', region_name='eu-north-1')

def create_inverted_index():
    try:
        print("Se adaugă Indexul Inversat (InvertedIndex)...")
        
        response = dynamodb.update_table(
            TableName='ECommerceStore',
            # AICI ESTE REZOLVAREA EROAREI: Re-declarăm tipul atributelor
            AttributeDefinitions=[
                {'AttributeName': 'SK', 'AttributeType': 'S'},
                {'AttributeName': 'PK', 'AttributeType': 'S'}
            ],
            GlobalSecondaryIndexUpdates=[
                {
                    'Create': {
                        'IndexName': 'InvertedIndex',
                        'KeySchema': [
                            {'AttributeName': 'SK', 'KeyType': 'HASH'}, # SK devine PK în Index
                            {'AttributeName': 'PK', 'KeyType': 'RANGE'} # PK devine SK în Index
                        ],
                        'Projection': {'ProjectionType': 'ALL'}
                    }
                }
            ]
        )
        print("Cererea a fost trimisă cu succes!")
        print("Așteaptă câteva minute și verifică statusul în AWS Console (trebuie să fie 'Active').")
        
    except Exception as e:
        print(f"Eroare: {e}")

if __name__ == '__main__':
    create_inverted_index()