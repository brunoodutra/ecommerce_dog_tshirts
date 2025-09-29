#!/usr/bin/env python3
"""
Script para testar a criação de categorias via API
"""

import requests
import json

def test_create_category():
    """Testa a criação de uma nova categoria"""
    
    # URL da API
    url = "http://localhost:5000/api/categories"
    
    # Dados da categoria
    category_data = {
        "name": "Categoria Teste API"
    }
    
    # Headers
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        # Fazer requisição POST
        response = requests.post(url, json=category_data, headers=headers)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 201:
            print("✅ Categoria criada com sucesso!")
        elif response.status_code == 409:
            print("⚠️ Categoria já existe")
        else:
            print("❌ Erro ao criar categoria")
            
    except Exception as e:
        print(f"❌ Erro na requisição: {e}")

def test_get_categories():
    """Testa a listagem de categorias"""
    
    url = "http://localhost:5000/api/categories"
    
    try:
        response = requests.get(url)
        
        print(f"\nListagem de categorias:")
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            categories = response.json()
            print(f"Categorias encontradas: {len(categories)}")
            for i, category in enumerate(categories, 1):
                print(f"  {i}. {category}")
        else:
            print("❌ Erro ao listar categorias")
            
    except Exception as e:
        print(f"❌ Erro na requisição: {e}")

if __name__ == "__main__":
    print("🧪 Testando API de Categorias")
    print("=" * 40)
    
    # Testar listagem atual
    test_get_categories()
    
    # Testar criação
    print("\n" + "=" * 40)
    test_create_category()
    
    # Testar listagem após criação
    print("\n" + "=" * 40)
    test_get_categories()