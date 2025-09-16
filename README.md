# Automação de Cadastro de Produtos

## 📌 Descrição
Projeto em Python que simula o **cadastro automatizado de produtos** a partir de um arquivo CSV, utilizando a biblioteca `pyautogui` para digitar os dados em um formulário HTML de testes.

Esse projeto é um exemplo prático de **automação de processos repetitivos**, onde o Python substitui o trabalho manual de digitar centenas de informações em um sistema.

---

## 📂 Estrutura do Projeto

automacao-cadastro-produtos/
├── data/
│ └── produtos.csv # base fictícia de produtos
├── src/
│ └── cadastro.py # script de automação
├── formulario.html # formulário simples para testes
├── requirements.txt # dependências
└── README.md # documentação

---

## 🛠️ Tecnologias Utilizadas
- [Python 3.x](https://www.python.org/)
- [pandas](https://pandas.pydata.org/) → manipulação de dados CSV  
- [pyautogui](https://pyautogui.readthedocs.io/en/latest/) → automação de mouse e teclado  

---

## ▶️ Como Executar

### 1. Clonar o repositório

git clone https://github.com/seu-usuario/automacao-cadastro-produtos.git
cd automacao-cadastro-produtos

### 2. Instalar dependencias
pip install -r requirements.txt

### 3. Abrir o formulário de testes
Localize o arquivo formulario.html na raiz do projeto
Abra no navegador (duplo clique no arquivo)
O formulário contém os campos:

Código
Marca
Tipo
Preço Unitário
Custo
Observação

### 4. Executar a automação
python src/cadastro.py

Será exibida uma mensagem para posicionar o mouse no primeiro campo do formulário ("Código").

Após 5 segundos, o script começará a preencher os dados do CSV automaticamente.

Cada produto é cadastrado e enviado antes de passar para o próximo.

### ⚠️ Observações Importantes

Os cliques e teclas simulados pelo pyautogui dependem do seu monitor.

Ajuste a variável PAUSA_ENTRE_ACAO no script para adaptar o tempo entre as ações.

Este projeto é apenas para fins educacionais. Não utilize para automatizar cadastros em sistemas reais sem autorização.



👨‍💻 Autor: Daniel Tobias
📅 Ano: 2025
🔗 LinkedIn: www.linkedin.com/in/danieltbsilva