# 🐕 E-commerce Dog T-Shirts

Um e-commerce completo para venda de camisetas com temas de cachorros, desenvolvido com React (frontend) e Flask (backend).

## 🚀 Tecnologias Utilizadas

### Frontend
- **React 18** com Vite
- **Shadcn/UI** para componentes modernos
- **Tailwind CSS** para estilização
- **Axios** para requisições HTTP

### Backend
- **Flask** para API REST
- **PostgreSQL** para banco de dados
- **SQLAlchemy** como ORM
- **Flask-CORS** para permitir requisições cross-origin

## 📋 Funcionalidades

✅ **Catálogo de Produtos**
- Visualização de produtos com imagens e descrições
- Filtros por categoria e preço
- Sistema de pesquisa

✅ **Carrinho de Compras**
- Adicionar/remover produtos
- Atualizar quantidades
- Calcular subtotal

✅ **Sistema de Checkout**
- Formulário de dados do cliente
- Cálculo de frete por região (Brasil)
- Confirmação de pedido

✅ **Cálculo de Frete**
- Sistema de cálculo por regiões do Brasil
- Integração com API de correios (pendente)
- Valores de frete dinâmicos

✅ **Design Responsivo**
- Interface adaptável para mobile e desktop
- Componentes modernos com Shadcn/UI
- Experiência de usuário otimizada

## 🛠️ Instalação e Execução

### Pré-requisitos
- Node.js 16+ 
- Python 3.8+
- PostgreSQL

### Backend (Flask)
```bash
cd backend/dog_tshirts_backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

pip install -r requirements.txt
cd src
python main.py
```

### Frontend (React)
```bash
cd frontend/dog_tshirts_frontend
npm install
npm run dev
```

## 📁 Estrutura do Projeto

```
ecommerce-dog-tshirts/
├── backend/
│   └── dog_tshirts_backend/
│       ├── src/
│       │   ├── main.py          # API Flask
│       │   ├── models.py        # Modelos de dados
│       │   ├── routes/          # Rotas da API
│       │   └── services/        # Lógica de negócio
│       └── requirements.txt
├── frontend/
│   └── dog_tshirts_frontend/
│       ├── src/
│       │   ├── components/      # Componentes React
│       │   ├── pages/           # Páginas da aplicação
│       │   ├── services/        # Serviços de API
│       │   └── hooks/           # Hooks customizados
│       └── package.json
├── design_assets/               # Imagens e mockups
└── docs/                       # Documentação
```

## 🔧 API Endpoints

### Produtos
- `GET /api/products` - Listar todos os produtos
- `GET /api/products/:id` - Obter detalhes de um produto

### Carrinho
- `POST /api/cart/add` - Adicionar item ao carrinho
- `POST /api/cart/remove` - Remover item do carrinho
- `POST /api/cart/calculate` - Calcular frete

### Pedidos
- `POST /api/orders` - Criar novo pedido
- `GET /api/orders/:id` - Obter detalhes do pedido

## 🎯 Próximas Funcionalidades

- [ ] **Autenticação JWT** - Sistema de login/cadastro de usuários
- [ ] **Validação de CEP** - Integração com API dos Correios
- [ ] **Pagamento** - Integração com gateway de pagamento
- [ ] **Painel Admin** - Gerenciamento de produtos e pedidos
- [ ] **Avaliações** - Sistema de avaliação de produtos
- [ ] **Favoritos** - Lista de desejos dos usuários

## 🎨 Design

O projeto inclui:
- Mockups de camisetas com diferentes raças de cachorros
- Design system com cores e tipografia
- Protótipo do dashboard administrativo
- Imagens de produtos em alta qualidade

## 📄 Documentação Completa

- [Guia de Deploy](deployment_guide.md) - Instruções para deploy em produção
- [Guia de Design](design_guide.md) - Especificações visuais e UX
- [Plano de Testes](test_plan.md) - Estratégias de teste
- [Entregáveis](DELIVERABLES.md) - Lista de funcionalidades implementadas

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 📞 Contato

Seu Nome - [@seu_twitter](https://twitter.com/seu_twitter) - email@exemplo.com

Link do Projeto: [https://github.com/seu-usuario/ecommerce-dog-tshirts](https://github.com/seu-usuario/ecommerce-dog-tshirts)

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no GitHub!