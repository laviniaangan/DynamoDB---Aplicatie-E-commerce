import boto3
from decimal import Decimal

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def populate_database():
    # Definim o listă de utilizatori noi pentru a automatiza procesul
    utilizatori_noi = [
        {'id': '104', 'nume': 'Elena Ionescu', 'email': 'elena.i@email.ro', 'oras': 'Iași'},
        {'id': '105', 'nume': 'Marius Vlad', 'email': 'vlad.m@email.ro', 'oras': 'Timișoara'},
        {'id': '106', 'nume': 'Ana Maria', 'email': 'ana.m@email.ro', 'oras': 'Brașov'},
        {'id': '107', 'nume': 'Cristian Dan', 'email': 'dan.c@email.ro', 'oras': 'Constanța'},
        {'id': '108', 'nume': 'Laura Stan', 'email': 'laura.s@email.ro', 'oras': 'Craiova'}
    ]

    try:
        print("Se pornește procesul de populare în masă...")
        
        with table.batch_writer() as batch:
            for u in utilizatori_noi:
                # Adăugăm Profilul (Metadata)
                batch.put_item(Item={
                    'PK': f'USER#{u["id"]}', 
                    'SK': 'METADATA',
                    'Nume': u['nume'], 
                    'Email': u['email'], 
                    'Oras': u['oras']
                })
                
                # Adăugăm o comandă fictivă pentru fiecare (cu statusuri variate pentru GSI)
                # Folosim ID-uri de comandă diferite (ex: 6001, 6002...)
                order_id = int(u['id']) + 5000 
                statusuri = ['LIVRAT', 'EXPEDIAT', 'IN_ASTEPTARE', 'ANULAT', 'EXPEDIAT']
                idx_status = int(u['id']) % 5 # Alternăm statusurile
                
                batch.put_item(Item={
                    'PK': f'USER#{u["id"]}',
                    'SK': f'ORDER#{order_id}',
                    'TotalComanda': Decimal('150.00') + (int(u['id']) * 2),
                    'Status': statusuri[idx_status],
                    'DataComenzii': '2026-05-10T12:00:00'
                })

        print(f"Succes! Au fost adăugați {len(utilizatori_noi)} utilizatori și comenzile lor.")

    except Exception as e:
        print(f"Eroare la populare: {e}")

if __name__ == '__main__':
    populate_database()