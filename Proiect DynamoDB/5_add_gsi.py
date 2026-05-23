import boto3

dynamodb = boto3.client('dynamodb', region_name='eu-north-1')

def create_status_index():
    try:
        print("Se trimite cererea pentru crearea indexului GSI 'StatusIndex'...")
        
        # Actualizăm tabela adăugând un nou index
        response = dynamodb.update_table(
            TableName='ECommerceStore',
            AttributeDefinitions=[
                {'AttributeName': 'Status', 'AttributeType': 'S'} # Definim noul atribut cheie
            ],
            GlobalSecondaryIndexUpdates=[
                {
                    'Create': {
                        'IndexName': 'StatusIndex',
                        'KeySchema': [
                            {'AttributeName': 'Status', 'KeyType': 'HASH'} # Status devine cheia de partiție pentru index
                        ],
                        'Projection': {
                            'ProjectionType': 'ALL' # Vrem să aducă toate detaliile comenzii în index
                        }
                    }
                }
            ]
        )
        print("Comanda a fost acceptată!")
        print("ATENȚIE: AWS construiește acum indexul pe fundal.")
        print("Mergi în AWS Console -> DynamoDB -> Tables -> ECommerceStore -> tab-ul 'Indexes'.")
        print("Așteaptă până când statusul indexului se schimbă din 'Creating' în 'Active' (durează 2-3 minute).")
        
    except Exception as e:
        print("A apărut o eroare:", e)

if __name__ == '__main__':
    create_status_index()