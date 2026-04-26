# 📊 Sales Analytics Dashboard

Dashboard interativo de análise de vendas desenvolvido com **Python**, utilizando o framework **Dash** e a biblioteca **Plotly**. O projeto permite visualizar métricas de desempenho de consultores, equipes e eficácia de propaganda com suporte a temas dinâmicos.

![Dashboard Preview](image_a8c06f.jpg) 
*(Dica: Renomeie sua imagem para 'dashboard.png' e atualize este link se quiser que ela apareça no GitHub)*

## 🚀 Funcionalidades

- **Troca de Tema Dinâmica:** Alternância entre Modo Claro (Flatly) e Modo Escuro (Darkly).
- **Filtros Interativos:** Seleção por Mês e por Equipe que atualiza todos os gráficos em tempo real.
- **Análises Visuais:**
    - **Top Consultores:** Ranking dos melhores vendedores por equipe.
    - **KPIs Financeiros:** Valor total pago e comparação com a média (Delta).
    - **Análise de Chamadas:** Histórico de chamadas realizadas por dia e por mês.
    - **Canais de Marketing:** Distribuição de vendas por meio de propaganda.

## 🛠️ Tecnologias Utilizadas

- [Python](https://www.python.org/) 3.10+
- [Dash](https://dash.plotly.com/) - Framework web para Data Science
- [Plotly](https://plotly.com/python/) - Gráficos interativos
- [Pandas](https://pandas.pydata.org/) - Manipulação de dados
- [Dash Bootstrap Components](https://dash-bootstrap-components.opensource.faculty.ai/) - Layout e estilização
- [Dash Bootstrap Templates](https://pypi.org/project/dash-bootstrap-templates/) - Gestão de temas

## 📋 Pré-requisitos e Instalação

### 1. Clonar o repositório ou baixar os arquivos
Certifique-se de que o arquivo `dataset_asimov.csv` esteja na mesma pasta do script.

### 2. Criar e Ativar Ambiente Virtual (Recomendado)
```bash
# Windows
python -m venv .venv
.\venv\Scripts\activate

# Mac/Linux
python3 -m venv .venv
source .venv/bin/activate