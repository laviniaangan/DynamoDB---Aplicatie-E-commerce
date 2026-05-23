import boto3
import time
from decimal import Decimal

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def add_cart_item(user_id, produs_id):
    # Calculăm timestamp-ul pentru expirare (acum + 24 ore)
    # 24 ore = 24 * 60 * 60 = 86400 secunde
    timp_acum = int(time.time())
    timp_expirare = timp_acum + 86400 
    
    try:
        print(f"Se adaugă produsul {produs_id} în coșul utilizatorului {user_id}...")
        
        table.put_item(
            Item={
                'PK': f'USER#{user_id}',
                'SK': f'CART#{produs_id}',
                'NumeProdus': 'Monitor Gaming 4K',
                'Cantitate': 1,
                'ExpiraLa': timp_expirare  # Acesta este atributul pe care îl va urmări AWS
            }
        )
        
        print(f"Succes! Produsul va fi șters automat din DB la timestamp-ul: {timp_expirare}")
        print("Asta corespunde datei de mâine la aceeași oră.")
        
    except Exception as e:
        print(f"Eroare: {e}")

if __name__ == '__main__':
    add_cart_item('101', 'PROD#200')