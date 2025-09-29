#!/usr/bin/env python3
"""
Script para testar a simulação de compra/checkout
"""

import requests
import json

BASE_URL = "http://localhost:5000/api"

def test_checkout_simulation():
    """Testa o processo completo de checkout"""
    
    print("🛒 Testando simulação de checkout...")
    
    # 1. Primeiro, vamos obter alguns produtos para simular um carrinho
    print("\n1. Obtendo produtos disponíveis...")
    try:
        response = requests.get(f"{BASE_URL}/products")
        if response.status_code == 200:
            products = response.json()
            print(f"✅ {len(products)} produtos encontrados")
            
            # Pegar os primeiros 2 produtos para o teste
            if len(products) >= 2:
                test_products = products[:2]
                print(f"📦 Produtos selecionados: {[p['name'] for p in test_products]}")
            else:
                print("❌ Não há produtos suficientes para o teste")
                return
        else:
            print(f"❌ Erro ao obter produtos: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ Erro na requisição de produtos: {e}")
        return
    
    # 2. Simular cálculo do carrinho
    print("\n2. Testando cálculo do carrinho...")
    cart_items = [
        {
            "product_id": test_products[0]["id"],
            "quantity": 2,
            "size": "M",
            "color": "Azul"
        },
        {
            "product_id": test_products[1]["id"],
            "quantity": 1,
            "size": "G",
            "color": "Vermelho"
        }
    ]
    
    try:
        response = requests.post(
            f"{BASE_URL}/cart/calculate",
            headers={"Content-Type": "application/json"},
            json={"items": cart_items, "zipCode": "01310-100"}
        )
        
        if response.status_code == 200:
            cart_calculation = response.json()
            print(f"✅ Cálculo do carrinho realizado com sucesso")
            print(f"   Subtotal: R$ {cart_calculation.get('subtotal', 0):.2f}")
            print(f"   Frete: R$ {cart_calculation.get('shipping_cost', 0):.2f}")
            print(f"   Total: R$ {cart_calculation.get('total', 0):.2f}")
        else:
            print(f"❌ Erro no cálculo do carrinho: {response.status_code}")
            print(f"   Resposta: {response.text}")
            return
    except Exception as e:
        print(f"❌ Erro na requisição de cálculo: {e}")
        return
    
    # 3. Testar criação de pedido
    print("\n3. Testando criação de pedido...")
    
    order_data = {
        "user_id": 1,  # ID do usuário de teste
        "items": cart_items,
        "shipping_address": "Rua Teste, 123 - Centro, São Paulo/SP - 01310-100",
        "payment_method": "credit_card"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/orders",
            headers={"Content-Type": "application/json"},
            json=order_data
        )
        
        if response.status_code == 201:
            order = response.json()
            print(f"✅ Pedido criado com sucesso!")
            print(f"   ID do pedido: {order.get('id')}")
            print(f"   Status: {order.get('status')}")
            print(f"   Total: R$ {order.get('total_amount', 0):.2f}")
            
            # 4. Verificar se o pedido foi salvo corretamente
            print("\n4. Verificando pedido criado...")
            order_id = order.get('id')
            
            response = requests.get(f"{BASE_URL}/orders/{order_id}")
            if response.status_code == 200:
                saved_order = response.json()
                print(f"✅ Pedido {order_id} recuperado com sucesso")
                print(f"   Itens: {len(saved_order.get('items', []))}")
            else:
                print(f"❌ Erro ao recuperar pedido: {response.status_code}")
                
        else:
            print(f"❌ Erro na criação do pedido: {response.status_code}")
            print(f"   Resposta: {response.text}")
            
            # Tentar identificar o problema específico
            try:
                error_data = response.json()
                print(f"   Erro detalhado: {error_data}")
            except:
                pass
                
    except Exception as e:
        print(f"❌ Erro na requisição de criação de pedido: {e}")
    
    print("\n🏁 Teste de checkout concluído!")

if __name__ == "__main__":
    test_checkout_simulation()