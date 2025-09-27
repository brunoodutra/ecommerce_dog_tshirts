import urllib.request
import json

def test_shipping_simple():
    """Testa o cálculo de frete com urllib"""
    
    # Dados de teste
    test_cases = [
        {"zipCode": "01310-100", "description": "São Paulo (Sudeste)"},
        {"zipCode": "50000-000", "description": "Recife (Nordeste)"},
        {"zipCode": "80000-000", "description": "Curitiba (Sul)"},
    ]
    
    items = [{"product_id": 1, "quantity": 2}]
    
    print("=== Testando Cálculo de Frete ===\n")
    
    for test_case in test_cases:
        try:
            data = json.dumps({"items": items, "zipCode": test_case["zipCode"]}).encode('utf-8')
            
            req = urllib.request.Request(
                "http://localhost:5000/api/cart/calculate",
                data=data,
                headers={'Content-Type': 'application/json'}
            )
            
            with urllib.request.urlopen(req) as response:
                result = json.loads(response.read().decode('utf-8'))
                
                print(f"✅ {test_case['description']} - CEP: {test_case['zipCode']}")
                print(f"   Subtotal: R$ {result.get('subtotal', 0):.2f}")
                print(f"   Frete: R$ {result.get('shipping_cost', 0):.2f}")
                print(f"   Total: R$ {result.get('total', 0):.2f}")
                print()
                
        except Exception as e:
            print(f"❌ Erro ao testar {test_case['description']}: {e}")
            print()

if __name__ == "__main__":
    test_shipping_simple()