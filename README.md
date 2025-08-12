# 🎲 Imersão Dados com Python 🐍

Passo a passo para criar ambiente local e criar um dashboard com [Streamlit](https://streamlit.io/cloud).

## Criar o ambiente virtual:

```shell
python3 -m venv .venv
```

## Ativar o ambiente virtual

- Windows:

```shell
.venv\Scripts\Activate
```

- Mac/Linux:

```shell
source .venv/bin/activate

# Para sair do ambiente virtual usar `deactivate`
```

## Criar arquivo chamado `requirements.txt` com os pacotes necessários

```shell
pandas==2.2.3
streamlit==1.44.1
plotly==5.24.1
```

## Instalar as bibliotecas necessárias

```shell
pip install -r requirements.txt
```

> ⚠️ Alguns erros foram observados nessa etapa usando WSL. Foi necessária a instalação individual dos pacotes sem definição da versão.

## Criar dashboard e rodar localmente

```shell
streamlit run app.py
```

## Realizar o deploy no Streamlit Cloud
