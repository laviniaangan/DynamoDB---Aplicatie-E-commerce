import boto3
from boto3.dynamodb.conditions import Key
import time

dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

def simulate_pagination(user_id):
    print(f"\n--- Se încarcă istoricul de comenzi pentru {user_id} (Câte 2 pe pagină) ---")
    
    # Parametrii inițiali ai interogării
    query_kwargs = {
        'KeyConditionExpression': Key('PK').eq(user_id) & Key('SK').begins_with('ORDER#'),
        'Limit': 2 # Cerem strict 2 rânduri per pagină
    }
    
    pagina = 1
    mai_sunt_date = True
    
    while mai_sunt_date:
        print(f"\n[ Se apasă butonul: Încarcă Pagina {pagina} ]")
        
        # Executăm interogarea
        response = table.query(**query_kwargs)
        
        # Afișăm rezultatele de pe pagina curentă
        for item in response.get('Items', []):
            print(f"  -> Comanda {item['SK']} | Total: {item['TotalComanda']} RON | Status: {item['Status']}")
            
        # Verificăm dacă DynamoDB ne-a dat un "semn de carte" (LastEvaluatedKey)
        if 'LastEvaluatedKey' in response:
            print("  [!] Mai sunt date pe server. Am primit token-ul (LastEvaluatedKey).")
            # Setăm semnul de carte pentru URMĂTOAREA interogare
            query_kwargs['ExclusiveStartKey'] = response['LastEvaluatedKey']
            pagina += 1
            
            # Pauză de 2 secunde pentru a simula timpul în care utilizatorul citește pagina
            time.sleep(2) 
        else:
            print("  [!] Nu mai sunt date. Am ajuns la finalul istoricului.")
            mai_sunt_date = False

if __name__ == '__main__':
    # USER#103 are 3 comenzi în baza noastră de date.
    # Ne așteptăm la Pagina 1 (2 comenzi) și Pagina 2 (1 comandă).
    simulate_pagination('USER#101')