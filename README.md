# 📧 Sistema de Leitura de E-mails e Geração Automática de Planilha

Automação desenvolvida em Python que simula uma rotina administrativa real: leitura de pedidos recebidos por e-mail e registro automático em planilha Excel.

O objetivo do projeto é eliminar tarefas manuais repetitivas, reduzir erros operacionais e demonstrar aplicação prática de automação de processos (RPA simples).
----------
## 🚀 Funcionalidades

Conecta automaticamente a uma caixa de e-mail (IMAP)

Procura mensagens contendo pedidos

Interpreta o conteúdo do e-mail

Extrai dados relevantes (cliente, produto, data, etc.)

Evita registros duplicados

Salva automaticamente em planilha Excel

Atualiza a planilha a cada execução
------------------
## 🧩 Tecnologias Utilizadas
Tecnologia	Função

Python	Linguagem principal

IMAP	Leitura de e-mails

Regex	Extração de dados do texto

Pandas	Manipulação de dados

OpenPyXL	Escrita em Excel
----------------
## 🗂️ Estrutura do Projeto

email_reader/


├── main.py            -> Orquestra o fluxo do programa

├── config.py          -> Configurações de acesso ao e-mail

├── email_service.py   -> Conexão e leitura dos e-mails

├── parser.py          -> Extração de dados do texto

├── excel_service.py   -> Escrita e atualização da planilha

├── requirements.txt   -> Dependências

└── pedidos.xlsx       -> Planilha gerada automaticamente

-----------------

## ⚙️ Configuração

1) Criar senha de aplicativo do Gmail

Ative verificação em duas etapas e gere uma senha de app:
Google Conta → Segurança → Senhas de App


2) Configurar credenciais

No arquivo config.py:

EMAIL = "seu_email@gmail.com"

PASSWORD = "senha_de_app"

IMAP_SERVER = "imap.gmail.com"



3) Instalar dependências
pip install -r requirements.txt


4) Executar
python main.py
--------------
## 📄 Formato esperado do e-mail

Exemplo de pedido:

Pedido

Nome: João Silva
Produto: Mouse Gamer
Data: 12/02/2026


O sistema identificará automaticamente e adicionará na planilha.
---------------------
## 🎯 Objetivo do Projeto

Demonstrar aplicação prática de automação em tarefas administrativas, simulando cenários comuns em empresas:

Lançamento manual de pedidos

Conferência operacional

Registro em planilhas

Redução de erros humanos
-----------------------
## 💡 Possíveis melhorias futuras

Interface gráfica

Integração com banco de dados

Dashboard de pedidos

Execução automática agendada

Integração com ERP
