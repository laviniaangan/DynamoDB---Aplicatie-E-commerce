import boto3
from decimal import Decimal

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def add_reviews():
    try:
        print("Se adaugă recenziile în sistem...")
        
        with table.batch_writer() as batch:
            # Recenzii pentru Căștile Wireless (PROD#99)
            batch.put_item(Item={
                'PK': 'PROD#99',
                'SK': 'REVIEW#USER#101',
                'Rating': 5,
                'Comentariu': 'Sunet impecabil, recomand!',
                'DataReview': '2026-05-15'
            })
            batch.put_item(Item={
                'PK': 'PROD#99',
                'SK': 'REVIEW#USER#102',
                'Rating': 4,
                'Comentariu': 'Bateria ține mult, dar sunt puțin grele.',
                'DataReview': '2026-05-16'
            })
            
            # Recenzie pentru Tastatură (PROD#101)
            batch.put_item(Item={
                'PK': 'PROD#101',
                'SK': 'REVIEW#USER#103',
                'Rating': 5,
                'Comentariu': 'Switch-uri foarte silențioase.',
                'DataReview': '2026-05-17'
            })

        print("Recenziile au fost adăugate cu succes!")
        
    except Exception as e:
        print(f"Eroare: {e}")

if __name__ == '__main__':
    add_reviews()