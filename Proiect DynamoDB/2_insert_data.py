import boto3
from decimal import Decimal

# Ne conectăm la tabela pe care tocmai ai creat-o
dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def insert_sample_data():
    try:
        print("Se inserează datele în DynamoDB...")

        # 1. Inserăm un UTILIZATOR (Aici adăugăm atributele Nume, Email, Telefon)
        table.put_item(
            Item={
                'PK': 'USER#101',
                'SK': 'METADATA',
                'Nume': 'Popescu Andrei',
                'Email': 'andrei.popescu@exemplu.ro',
                'Telefon': '0722123456',
                'DataInregistrare': '2026-04-28'
            }
        )
        print("- Utilizator inserat cu succes.")

        # 2. Inserăm o COMANDĂ pentru utilizatorul de mai sus (Alte atribute: Total, Adresa, Status)
        table.put_item(
            Item={
                'PK': 'USER#101',
                'SK': 'ORDER#5001',
                'TotalComanda': Decimal('245.50'), # În DynamoDB numerele cu zecimale folosesc Decimal
                'Status': 'EXPEDIAT',
                'AdresaLivrare': 'Strada Academiei nr 14, Bucuresti',
                'DataComenzii': '2026-04-28T10:30:00'
            }
        )
        print("- Comanda inserată cu succes.")

        # 3. Inserăm un PRODUS (Alte atribute: NumeProdus, Categorie, Stoc)
        table.put_item(
            Item={
                'PK': 'PROD#99',
                'SK': 'METADATA',
                'NumeProdus': 'Căști Wireless',
                'Categorie': 'Electronice',
                'Stoc': 15,
                'Pret': Decimal('245.50')
            }
        )
        print("- Produs inserat cu succes.")
        
        print("\nToate datele au fost adăugate! Verifică butonul 'Explore items' din consola AWS.")

    except Exception as e:
        print("Eroare la inserare:", e)

if __name__ == '__main__':
    insert_sample_data()