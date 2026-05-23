import streamlit as st
import boto3
import time
from boto3.dynamodb.conditions import Key
from decimal import Decimal

# --- CONFIGURARE PAGINĂ ---
st.set_page_config(page_title="E-Commerce DynamoDB", layout="wide")

# --- CONEXIUNE DYNAMODB ---
dynamodb = boto3.resource('dynamodb', region_name='eu-north-1')
table = dynamodb.Table('ECommerceStore')

# --- FUNCȚII HELPER ---
def get_catalog(filtru):
    conditie = Key('PK').eq('CAT#Electronice')
    if filtru != "Toate":
        prefix = "Audio#" if filtru == "Audio" else "Laptopuri#Gaming#"
        conditie = conditie & Key('SK').begins_with(prefix)
    return table.query(KeyConditionExpression=conditie)['Items']

def get_comenzi_expediate():
    return table.query(
        IndexName='StatusIndex', 
        KeyConditionExpression=Key('Status').eq('EXPEDIAT')
    )['Items']

def get_cumparatori(prod_id):
    return table.query(
        IndexName='InvertedIndex', 
        KeyConditionExpression=Key('SK').eq(f"PROD#{prod_id}")
    )['Items']

# --- INTERFAȚA WEB ---
st.title("🚀 Dashboard E-Commerce: AWS DynamoDB")
st.markdown("---")

# Meniu Lateral (Sidebar)
st.sidebar.header("Navigare")
optiune = st.sidebar.radio(
    "Alege funcționalitatea:",
    ("Catalog Produse", "Raport Logistic (GSI)", "Analiză Clienți (Inverted Index)", "Coș Temporar (TTL)", "Paginare Istoric")
)

# --- 1. CATALOG PRODUSE (Composite Keys) ---
if optiune == "Catalog Produse":
    st.header("📦 Catalog Produse (Ierarhie & Composite Keys)")
    filtru = st.selectbox("Filtrează categoria:", ["Toate", "Audio", "Laptopuri Gaming"])
    
    with st.spinner('Se încarcă datele...'):
        produse = get_catalog(filtru)
        if produse:
            st.table(produse)
        else:
            st.warning("Nu există produse în această categorie.")

# --- 2. RAPORT LOGISTIC (GSI) ---
elif optiune == "Raport Logistic (GSI)":
    st.header("🚚 Raport Comenzi Expediate")
    st.info("Această secțiune utilizează StatusIndex (GSI) pentru a filtra comenzi indiferent de utilizator.")
    
    if st.button("Generează Raport"):
        comenzi = get_comenzi_expediate()
        st.dataframe(comenzi)

# --- 3. ANALIZĂ CLIENȚI (Inverted Index) ---
elif optiune == "Analiză Clienți (Inverted Index)":
    st.header("🔍 Cine a cumpărat produsul?")
    st.write("Demonstrează relația Many-to-Many folosind Inverted Index.")
    
    prod_id = st.text_input("Introdu ID Produs (ex: 99, 101, 200):", "99")
    if st.button("Caută Cumpărători"):
        rezultate = get_cumparatori(prod_id)
        if rezultate:
            st.success(f"S-au găsit {len(rezultate)} clienți.")
            st.table(rezultate)
        else:
            st.error("Nu s-au găsit achiziții pentru acest produs.")

# --- 4. COȘ TEMPORAR (TTL) ---
elif optiune == "Coș Temporar (TTL)":
    st.header("⏳ Gestionare Sesiuni (Time-To-Live)")
    st.write("Adaugă un item în coș care va fi șters automat de AWS după 24 de ore.")
    
    u_id = st.text_input("ID Utilizator:", "103")
    p_id = st.text_input("ID Produs:", "PROD#200")
    
    if st.button("Adaugă în Coș"):
        exp_time = int(time.time()) + 86400
        table.put_item(Item={
            'PK': f'USER#{u_id}',
            'SK': f'CART#{p_id}',
            'ExpiraLa': exp_time,
            'Status': 'TEMPORAR'
        })
        st.success(f"Produs adăugat! Va expira la timestamp: {exp_time}")

# --- 5. PAGINARE ISTORIC ---
elif optiune == "Paginare Istoric":
    st.header("📑 Paginare Rezultate (Token-based)")
    user_id = st.text_input("ID Utilizator pentru istoric:", "USER#103")
    
    if 'next_key' not in st.session_state:
        st.session_state.next_key = None

    query_params = {
        'KeyConditionExpression': Key('PK').eq(user_id) & Key('SK').begins_with('ORDER#'),
        'Limit': 2
    }
    if st.session_state.next_key:
        query_params['ExclusiveStartKey'] = st.session_state.next_key

    if st.button("Încarcă Pagina Următoare"):
        res = table.query(**query_params)
        st.write(f"Se afișează comenzile pentru {user_id}:")
        st.table(res['Items'])
        
        if 'LastEvaluatedKey' in res:
            st.session_state.next_key = res['LastEvaluatedKey']
            st.info("Mai sunt date. Apasă butonul din nou pentru pagina următoare.")
        else:
            st.session_state.next_key = None
            st.warning("Sfârșit de date.")