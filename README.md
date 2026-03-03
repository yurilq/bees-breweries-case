BEES Breweries Data Engineering Case
🎯 Objetivo

Implementar uma pipeline de dados baseada na arquitetura Medallion (Bronze → Silver → Gold) consumindo a API pública Open Brewery DB, aplicando boas práticas de engenharia de dados, orquestração, particionamento e validação.

A solução demonstra:

Orquestração de pipeline

Separação de camadas

Armazenamento colunar particionado

Agregação analítica

Testes automatizados

Reprodutibilidade

🏗 Arquitetura da Solução

A pipeline segue o padrão Medallion:

Bronze  →  Silver  →  Gold
(raw)      (curated)   (analytics)
🔹 Bronze (Raw Layer)

Responsável pela ingestão da API.

Fonte: Open Brewery DB

Formato: JSON

Particionamento por data de execução (dt=YYYY-MM-DD)

Armazenamento determinístico (idempotente por run_date)

Exemplo:

data/bronze/breweries/dt=2026-03-03/breweries.json
🔹 Silver (Curated Layer)

Responsável pela padronização e modelagem intermediária.

Conversão para formato colunar (Parquet)

Particionamento por:

country

state

Estrutura otimizada para leitura analítica

Exemplo:

data/silver/breweries/
└── dt=2026-03-03/
    └── country=United States/
        └── state=California/
            └── data.parquet

Arquivo _SUCCESS indica conclusão da partição.

🔹 Gold (Business Layer)

Responsável pela visão agregada solicitada no case.

Geração de:

Quantidade de breweries por:

brewery_type

country

state

Saída:

data/gold/breweries_agg/dt=2026-03-03/breweries_by_type_location.parquet
⚙️ Orquestração

Implementada com Luigi, definindo dependências explícitas entre as camadas:

BuildGold
   └── BuildSilver
           └── IngestBronze

Características:

Encadeamento determinístico por run_date

Retries configurados

Tratamento de falhas

Execução idempotente

Reprocessamento seguro por data

🧪 Testes Automatizados

Testes implementados com pytest, cobrindo:

Ingestão

Transformação Silver

Agregação Gold

Execução:

python -m pytest -q
🚀 Como Executar
1️⃣ Criar ambiente virtual

Windows:

python -m venv venv
venv\Scripts\activate

Linux/macOS:

python3 -m venv venv
source venv/bin/activate
2️⃣ Instalar dependências
pip install -r requirements.txt
3️⃣ Executar pipeline
python -m luigi --module pipelines.breweries BuildGold --run-date 2026-03-03 --local-scheduler
📊 Estratégia de Qualidade de Dados

Validações implementadas:

Dataset não vazio

Validação estrutural

Falha explícita se Silver não existir

Checagem após agregação Gold

Evolução para produção poderia incluir:

Great Expectations

Alertas (Slack/Email)

Logs estruturados

Métricas de execução

Monitoramento centralizado

📦 Estrutura do Projeto
bees-breweries-case/
├── pipelines/
│   └── breweries.py
├── src/
│   ├── ingest.py
│   ├── silver.py
│   ├── gold.py
│   ├── quality.py
│   └── config.py
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
🔎 Decisões Técnicas
Luigi como orquestrador

Escolhido por:

Simplicidade para execução local

Definição explícita de dependências

Retries nativos

Fácil evolução para Airflow em produção

Parquet na Silver e Gold

Formato colunar eficiente

Redução de I/O

Padrão de mercado em Data Lakes

Particionamento por localização

Atende requisito do case

Permite pruning

Escalável para S3 + Athena

📝 Atendimento aos Requisitos do Case

A solução atende integralmente aos requisitos propostos:

Consumo de API pública

Arquitetura Medallion

Orquestração dedicada

Retries e controle de falhas

Particionamento por localização

Agregação analítica solicitada

Testes automatizados

Documentação e reprodutibilidade

O projeto foi estruturado de forma modular e preparada para evolução para ambientes produtivos em cloud.

🔮 Possíveis Evoluções

Containerização com Docker

Deploy em Airflow

Armazenamento em S3

Integração com Data Warehouse

CI/CD com GitHub Actions

Monitoramento com Prometheus/Grafana

✅ Conclusão

A solução demonstra boas práticas de engenharia de dados:

Arquitetura clara

Separação de responsabilidades

Orquestração estruturada

Validação de qualidade

Testabilidade

Reprodutibilidade

Projeto pronto para avaliação técnica.