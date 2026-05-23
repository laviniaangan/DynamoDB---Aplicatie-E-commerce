import boto3
from decimal import Decimal

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def add_hierarchical_data():
    try:
        print("Se adaugă catalogul ierarhic de produse...")
        
        with table.batch_writer() as batch:
            # Observă cum construim Sort Key-ul ierarhic: Categorie#Subcategorie#ID
            
            # 1. Categoria Audio -> Căști
            batch.put_item(Item={
                'PK': 'CAT#Electronice',
                'SK': 'Audio#Casti#PROD#200',
                'NumeProdus': 'Căști Sony WH-1000XM5',
                'Pret': Decimal('1500.00')
            })
            
            # 2. Categoria Audio -> Boxe
            batch.put_item(Item={
                'PK': 'CAT#Electronice',
                'SK': 'Audio#Boxe#PROD#201',
                'NumeProdus': 'Boxă JBL Charge 5',
                'Pret': Decimal('750.00')
            })
            
            # 3. Categoria Laptopuri -> Gaming
            batch.put_item(Item={
                'PK': 'CAT#Electronice',
                'SK': 'Laptopuri#Gaming#PROD#202',
                'NumeProdus': 'Laptop ASUS ROG',
                'Pret': Decimal('6500.00')
            })
            
            # 4. Categoria Laptopuri -> Office
            batch.put_item(Item={
                'PK': 'CAT#Electronice',
                'SK': 'Laptopuri#Office#PROD#203',
                'NumeProdus': 'MacBook Air M2',
                'Pret': Decimal('5500.00')
            })

        print("Catalogul a fost adăugat cu succes!")
        
    except Exception as e:
        print(f"Eroare: {e}")

if __name__ == '__main__':
    add_hierarchical_data()
    