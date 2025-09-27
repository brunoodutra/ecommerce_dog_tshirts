import requests
import json

def test_shipping_calculation():
    """Testa o cálculo de frete com diferentes CEPs"""
    
    # Dados de teste
    test_cases = [
        {"zipCode": "01310-100", "description": "São Paulo (Sudeste)"},
        {"zipCode": "20000-000", "description": "Rio de Janeiro (Sudeste)"},
        {"zipCode": "50000-000", "description": "Recife (Nordeste)"},
        {"zipCode": "80000-000", "description": "Curitiba (Sul)"},
        {"zipCode": "70000-000", "description": "Brasília (Centro-Oeste)"},
        {"zipCode": "69000-000", "description": "Manaus (Norte)"},
    ]
    
    items = [{"product_id": 1, "quantity": 2}]
    
    print("=== Testando Cálculo de Frete ===\n")
    
    for test_case in test_cases:
        try:
            response = requests.post(
                "http://localhost:5000/api/cart/calculate",
                headers={"Content-Type": "application/json"},
                json={"items": items, "zipCode": test_case["zipCode"]}
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ {test_case['description']} - CEP: {test_case['zipCode']}")
                print(f"   Subtotal: R$ {data.get('subtotal', 0):.2f}")
                print(f"   Frete: R$ {data.get('shipping_cost', 0):.2f}")
                print(f"   Total: R$ {data.get('total', 0):.2f}")
                print()
            else:
                print(f"❌ Erro {response.status_code} para {test_case['description']}")
                print()
                
        except Exception as e:
            print(f"❌ Erro ao testar {test_case['description']}: {e}")
            print()

if __name__ == "__main__":
    test_shipping_calculation()