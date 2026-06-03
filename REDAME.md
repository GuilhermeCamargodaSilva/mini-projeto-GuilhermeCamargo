Mini-Projeto Avaliativo - Pipeline de Sanitização de Dados da Olist
Descrição do Projeto

Este projeto foi desenvolvido com o objetivo de realizar a limpeza e padronização de dados dos datasets da Olist utilizando apenas bibliotecas nativas do Python.

Durante o processamento dos dados foram aplicadas técnicas de tratamento de valores ausentes, padronização de textos, utilização de expressões regulares, conversão de datas e validação de regras de negócio.

O objetivo é garantir que os dados estejam organizados e consistentes para futuras análises, relatórios e aplicações de Machine Learning.

Funcionalidades Implementadas
Tratamento de Dados Ausentes
Preenchimento das categorias vazias com o valor "Sem Categoria";
Tratamento dos campos de dimensões físicas dos produtos:
product_weight_g
product_length_cm
product_height_cm
product_width_cm
Valores vazios foram substituídos por 0, evitando a perda de registros durante o processamento.
Padronização de Strings

Para a coluna product_category_name foram aplicadas as seguintes transformações:

Remoção de espaços extras com .strip();
Conversão para letras minúsculas com .lower();
Remoção de caracteres especiais utilizando Expressões Regulares (Regex).
Conversão de Datas

A coluna order_approved_at foi convertida do formato original:

2017-05-16 15:05:35

para o formato brasileiro:

16/05/2017

utilizando o módulo nativo datetime.

Regra de Negócio

Foi realizada a análise dos pedidos que possuem a coluna order_delivered_customer_date vazia para verificar a seguinte hipótese:

Todos os pedidos sem data de entrega são obrigatoriamente pedidos cancelados?

O resultado da validação é exibido no relatório final.

Relatório Estatístico

Ao final da execução são apresentados:

Total de produtos processados;
Total de categorias corrigidas;
Total de dimensões corrigidas;
Total de pedidos processados;
Total de datas convertidas para o formato brasileiro;
Total de pedidos cancelados;
Total de registros com data de entrega vazia;
Total de pedidos cancelados com data de entrega vazia;
Resultado da validação da hipótese de negócio sobre pedidos sem data de entrega.
Estrutura do Projeto
mini-projeto-GuilhermeCamargo/
│
├── main.py
├── funcoes.py
├── README.md
└── .gitignore
Bibliotecas Utilizadas

O projeto utiliza apenas bibliotecas nativas do Python:

csv
re
datetime

Não foi utilizada a biblioteca Pandas.

Pré-requisitos

Antes de executar o projeto é necessário possuir:

Python

Verifique a instalação executando:

python --version

ou

py --version

Caso não possua o Python instalado:

https://www.python.org/downloads/

Visual Studio Code (Opcional)

Recomendado para edição e execução do projeto.

https://code.visualstudio.com/

Git (Opcional)

Utilizado para versionamento e publicação no GitHub.

https://git-scm.com/downloads

Verifique a instalação:

git --version
Instalação do Projeto
1. Baixar ou clonar o repositório
git clone https://github.com/GuilhermeCamargodaSilva/mini-projeto-GuilhermeCamargo.git

ou faça o download do projeto em formato ZIP diretamente pelo GitHub.

2. Acessar a pasta do projeto
cd mini-projeto-GuilhermeCamargo
3. Baixar os datasets

Os arquivos utilizados no projeto podem ser obtidos em:

https://github.com/fiesc-junior-prado/mine_projeto_bloco_1

Baixe:

olist_products_dataset.csv
olist_orders_dataset.csv

e coloque-os na mesma pasta dos arquivos Python.

4. Estrutura esperada
mini-projeto-GuilhermeCamargo/
│
├── main.py
├── funcoes.py
├── README.md
├── olist_products_dataset.csv
└── olist_orders_dataset.csv
Como Executar o Projeto

Abra o terminal na pasta do projeto e execute:

python main.py

ou:

py main.py
Resultado

Após a execução serão gerados automaticamente os arquivos:

produtos_tratados.csv (contendo os dados de produtos tratados e padronizados);
pedidos_tratados.csv (contendo os dados de pedidos com as datas convertidas e informações processadas).

Além disso, será exibido um relatório estatístico no terminal contendo todas as informações processadas.

Reflexão Teórica sobre Machine Learning

A qualidade dos dados influencia diretamente o desempenho de modelos de Machine Learning. Antes que um algoritmo possa aprender padrões corretamente, é necessário garantir que os dados estejam completos, padronizados e consistentes.

Dados com valores ausentes, erros de digitação ou formatos diferentes podem introduzir ruídos durante o treinamento dos modelos, reduzindo a qualidade das previsões. Por esse motivo, a etapa de limpeza e preparação dos dados é fundamental em projetos de Inteligência Artificial.

Além de melhorar a confiabilidade das análises, o tratamento adequado dos dados ajuda a reduzir problemas como overfitting e vieses, permitindo que os modelos aprendam padrões mais representativos da realidade e apresentem melhor capacidade de generalização.

Autor

Guilherme Camargo da Silva

Projeto desenvolvido como atividade avaliativa da disciplina de Inteligência Artificial e Visão Computacional.