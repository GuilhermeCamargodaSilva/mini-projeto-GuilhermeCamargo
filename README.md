# Mini-Projeto Avaliativo – Pipeline de Sanitização de Dados da Olist

## Descrição do Projeto

Este projeto foi desenvolvido como parte da disciplina de Inteligência Artificial e Visão Computacional, com o objetivo de realizar a limpeza e sanitização dos datasets da Olist utilizando apenas bibliotecas nativas do Python.

Durante o processamento dos dados foram aplicadas técnicas de tratamento de valores ausentes, padronização de textos, utilização de expressões regulares, conversão de datas e validação de regras de negócio.

O objetivo é garantir que os dados estejam organizados, consistentes e preparados para futuras análises estatísticas, relatórios gerenciais e aplicações de Machine Learning.

---

## Objetivos do Projeto

* Realizar a leitura de arquivos CSV utilizando recursos nativos do Python;
* Identificar e tratar valores ausentes;
* Padronizar informações textuais;
* Utilizar Expressões Regulares (Regex) para limpeza de dados;
* Converter datas para o padrão brasileiro;
* Validar regras de negócio definidas pela empresa;
* Gerar relatórios estatísticos sobre o processamento realizado.

---

## Funcionalidades Implementadas

### Tratamento de Dados Ausentes

* Preenchimento de categorias vazias com o valor **"Sem Categoria"**;
* Tratamento dos campos de dimensões físicas:

  * product_weight_g
  * product_length_cm
  * product_height_cm
  * product_width_cm
* Valores nulos foram substituídos por **0**, evitando a perda de registros durante o processamento.

### Padronização de Strings

Aplicação de técnicas de limpeza na coluna **product_category_name**:

* Remoção de espaços excedentes utilizando `.strip()`;
* Conversão para letras minúsculas utilizando `.lower()`;
* Remoção de caracteres especiais utilizando Expressões Regulares (`re`).

### Conversão de Datas

Conversão da coluna **order_approved_at** do formato original:

```text
2017-05-16 15:05:35
```

para o formato brasileiro:

```text
16/05/2017
```

utilizando o módulo nativo `datetime`.

### Validação de Regra de Negócio

Foi realizada uma análise dos registros que possuem a coluna **order_delivered_customer_date** vazia para verificar a hipótese proposta pela Olist:

> Todos os pedidos sem data de entrega possuem status de cancelado?

O resultado dessa validação é apresentado no relatório final do programa.

---

## Relatório Gerado

Ao final da execução o sistema apresenta:

* Total de produtos processados;
* Total de categorias corrigidas;
* Total de dimensões corrigidas;
* Total de pedidos processados;
* Total de datas convertidas para o formato brasileiro;
* Total de pedidos cancelados;
* Total de registros com data de entrega vazia;
* Total de pedidos cancelados com data de entrega vazia;
* Resultado da validação da regra de negócio.

---

## Tecnologias e Bibliotecas Utilizadas

O projeto foi desenvolvido exclusivamente com bibliotecas nativas do Python:

* csv
* re
* datetime

**Observação:** A biblioteca Pandas não foi utilizada, conforme solicitado no enunciado da atividade.

---

## Pré-requisitos

Antes de executar o projeto, é necessário possuir os seguintes softwares instalados:

### Python

Verifique se o Python está instalado executando:

```bash
python --version
```

ou

```bash
py --version
```

Caso não esteja instalado, faça o download em:

https://www.python.org/downloads/

### Visual Studio Code (Opcional)

Recomendado para edição e execução do projeto.

Download:

https://code.visualstudio.com/

### Git (Opcional)

Utilizado para versionamento e publicação do projeto no GitHub.

Verifique a instalação:

```bash
git --version
```

Download:

https://git-scm.com/downloads

---

## Estrutura do Projeto

```text
mini-projeto-GuilhermeCamargo/
│
├── main.py
├── funcoes.py
├── README.md
└── .gitignore
```

---

## Instalação do Projeto

### 1. Clonar ou Baixar o Repositório

Para clonar o projeto:

```bash
git clone https://github.com/GuilhermeCamargodaSilva/mini-projeto-GuilhermeCamargo.git
```

Ou faça o download do arquivo ZIP diretamente pelo GitHub.

---

### 2. Obter os Datasets

Os arquivos utilizados neste projeto podem ser obtidos no repositório disponibilizado para a atividade:

https://github.com/fiesc-junior-prado/mine_projeto_bloco_1

Baixe os seguintes arquivos:

* olist_products_dataset.csv
* olist_orders_dataset.csv

---

### 3. Organizar os Arquivos

Coloque os datasets na mesma pasta dos arquivos Python:

```text
mini-projeto-GuilhermeCamargo/
│
├── main.py
├── funcoes.py
├── README.md
├── olist_products_dataset.csv
└── olist_orders_dataset.csv
```

---

## Como Executar o Projeto

Abra o terminal na pasta do projeto e execute:

```bash
python main.py
```

ou

```bash
py main.py
```

---

## Resultado

Após a execução serão gerados automaticamente os arquivos:

* produtos_tratados.csv;
* pedidos_tratados.csv.

Além disso, será exibido no terminal um relatório estatístico contendo todas as informações processadas.

---

## Reflexão Teórica sobre Machine Learning

A qualidade dos dados é um dos fatores mais importantes para o sucesso de modelos de Machine Learning. Dados incompletos, inconsistentes ou mal formatados podem gerar análises incorretas e comprometer o desempenho dos algoritmos.

O processo de limpeza e preparação dos dados reduz ruídos, melhora a confiabilidade das informações e permite que os modelos aprendam padrões mais representativos da realidade. Dessa forma, diminuem-se problemas como vieses indesejados, overfitting e resultados inconsistentes.

Por esse motivo, atividades de ETL e sanitização de dados são etapas fundamentais em qualquer projeto de Inteligência Artificial ou Ciência de Dados.

---

## Autor

**Guilherme Camargo da Silva**

Mini-Projeto Avaliativo desenvolvido para a disciplina de Inteligência Artificial e Visão Computacional.
