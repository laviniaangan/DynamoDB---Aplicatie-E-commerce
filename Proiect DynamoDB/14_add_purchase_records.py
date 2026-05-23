import boto3

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def add_purchases():
    print("Se înregistrează achizițiile...")
    with table.batch_writer() as batch:
        # User 101 cumpără Produsul 99
        batch.put_item(Item={'PK': 'USER#101', 'SK': 'PROD#99', 'DataAchizitie': '2026-05-20'})
        # User 102 cumpără tot Produsul 99
        batch.put_item(Item={'PK': 'USER#102', 'SK': 'PROD#99', 'DataAchizitie': '2026-05-21'})
        # User 103 cumpără Produsul 101
        batch.put_item(Item={'PK': 'USER#103', 'SK': 'PROD#101', 'DataAchizitie': '2026-05-22'})

    print("Achiziții salvate!")

if __name__ == '__main__':
    add_purchases()