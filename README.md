# Análise e Classificação Automática de Questões de Concursos Públicos (FCC)

## 📋 Sobre o Projeto

Este projeto tem como objetivo realizar a análise, organização e classificação automática de questões de concursos públicos da banca FCC a partir de técnicas de **Processamento de Linguagem Natural (NLP)** e **Aprendizado de Máquina (ML)**. 

A motivação central é transformar provas e bancos de questões, originalmente desestruturados, em uma base de dados organizada, analisável e passível de experimentação científica, facilitando estudos e análises sobre padrões temáticos em questões de concursos públicos.

## 🎯 Objetivos

- **Estruturação**: Transformar questões de PDFs em dados estruturados (JSON)
- **Unificação**: Consolidar questões de diferentes concursos em um único dataset
- **Análise Exploratória**: Investigar padrões e distribuições temáticas
- **Clustering**: Agrupar questões por similaridade semântica (K-Means)
- **Classificação**: Treinar modelos para classificação automática de temas (Naive Bayes)

## 📊 Fluxograma do Processo

```mermaid
flowchart TD
    A[PDFs de Provas<br/>TJCE, TJAP] --> B[Extração de Texto]
    B --> C[Extração de Questões Objetivas]
    C --> D[Estruturação em JSON]
    D --> E[Classificação Manual por Tema]
    E --> F[Arquivos JSON Individuais<br/>por Concurso]
    
    F --> G[Unificação de Datasets]
    G --> H[Dataset Consolidado<br/>dataset_fcc_categorizado.json]
    
    H --> I[Análise Exploratória]
    H --> J[Processamento de Texto]
    
    J --> K[Limpeza e Normalização]
    K --> L[Vetorização TF-IDF]
    
    L --> M[Modelo K-Means<br/>Clustering Não Supervisionado]
    L --> N[Modelo Naive Bayes<br/>Classificação Supervisionada]
    
    M --> O[Avaliação: Silhouette Score]
    M --> P[Análise de Clusters]
    P --> Q[Outputs: CSV por Cluster]
    
    N --> R[Treino/Teste Split]
    R --> S[Avaliação: Accuracy, Precision,<br/>Recall, F1-Score]
    S --> T[Modelo Treinado Persistido]
    
    I --> U[Visualizações e Estatísticas]
    
    style A fill:#e1f5ff
    style H fill:#fff4e1
    style L fill:#e8f5e9
    style M fill:#f3e5f5
    style N fill:#f3e5f5
    style T fill:#c8e6c9
    style Q fill:#c8e6c9
```

## 📁 Estrutura do Projeto

```
Analise de Dados FCC/
│
├── data/
│   ├── nao_processados/          # PDFs originais das provas
│   │   ├── prova_TJAP_2014.pdf
│   │   └── prova_TJCE_2022.pdf
│   │
│   └── processados/              # Dados estruturados
│       ├── questoes_tjce_2022_categorizado.json
│       ├── questoes_tjap_2014_categorizado.json
│       └── dataset_fcc_categorizado.json  # Dataset unificado
│
├── models/                       # Modelos treinados persistidos
│   ├── nb_model.joblib          # Modelo Naive Bayes
│   ├── tfidf_vectorizer.joblib  # Vetorizador TF-IDF
│   └── tfidf_nb_vectorizer.joblib
│
├── outputs/                     # Resultados e análises
│   ├── cluster_*_questoes.csv   # Questões por cluster
│   └── tabela_tema_cluster.csv  # Cruzamento tema x cluster
│
├── pipelines/                    # Scripts de processamento completo
│   ├── pipeline_tjce_2022.py
│   ├── pipeline_tjap_2014.py
│   └── gerar_dataset.py          # Unificação de datasets
│
├── src/                         # Código-fonte organizado
│   ├── analise/
│   │   ├── analise_exploratória.py
│   │   └── analise_tfidf.py
│   │
│   ├── extracao/
│   │   └── extrair_pdf.py
│   │
│   ├── modelos/
│   │   ├── treinar_kmeans.py
│   │   └── treinar_naive_bayes.py
│   │
│   ├── processamento/
│   │   ├── estruturar_questoes.py
│   │   ├── transformar_questoes.py
│   │   ├── salvar_dados.py
│   │   └── classificar_tema/
│   │       ├── classificar_tema_TJCE.py
│   │       └── classificar_tema_TJAP.py
│   │
│   └── tfidf/
│       ├── main_tfidf.py
│       └── tfidf_features.py
│
└── arquivos_aux/                # Scripts auxiliares
    ├── baixar_stopwords_nltk.py
    ├── classificar_regras.py
    └── temas_edital.py
```

## 🚀 Tecnologias Utilizadas

- **Python 3.x**
- **scikit-learn**: Modelos de ML (Naive Bayes, K-Means) e métricas
- **pandas**: Manipulação e análise de dados
- **NLTK**: Processamento de linguagem natural e stopwords
- **joblib**: Persistência de modelos
- **matplotlib**: Visualizações
- **PyPDF2/pdfplumber**: Extração de texto de PDFs

## 📦 Instalação

### Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

### Passos

1. Clone ou baixe este repositório

2. Instale as dependências:
```bash
pip install scikit-learn pandas nltk matplotlib joblib PyPDF2
```

3. Baixe os recursos do NLTK (stopwords em português):
```bash
python arquivos_aux/baixar_stopwords_nltk.py
```

## 🔄 Como Usar

### 1. Processamento de Provas Individuais

Para processar uma prova específica (exemplo: TJAP 2014):

```bash
python pipelines/pipeline_tjap_2014.py
```

Este script:
- Extrai o texto do PDF
- Identifica questões objetivas
- Estrutura cada questão em JSON
- Classifica por tema
- Salva em `data/processados/questoes_tjap_2014_categorizado.json`

### 2. Unificação de Datasets

Após processar múltiplas provas, unifique os datasets:

```bash
python pipelines/gerar_dataset.py
```

Gera o arquivo `data/processados/dataset_fcc_categorizado.json` consolidado.

### 3. Análise Exploratória

```bash
python src/analise/analise_exploratória.py
```

Gera visualizações e estatísticas sobre a distribuição de questões por tema.

### 4. Geração de Vetores TF-IDF

```bash
python src/tfidf/main_tfidf.py
```

Cria os vetores TF-IDF e salva o vetorizador em `models/`.

### 5. Clustering com K-Means

```bash
python src/modelos/treinar_kmeans.py
```

Executa clustering não supervisionado e gera:
- Métricas de avaliação (Silhouette Score)
- Tabela cruzada tema x cluster
- Arquivos CSV com questões por cluster

### 6. Classificação com Naive Bayes

```bash
python src/modelos/treinar_naive_bayes.py
```

Treina o classificador supervisionado e gera:
- Métricas de avaliação (Accuracy, Precision, Recall, F1-Score)
- Modelo persistido em `models/nb_model.joblib`

## 📈 Resultados e Métricas

### Clustering (K-Means)
- **Silhouette Score**: Mede a qualidade dos agrupamentos formados
- **Análise Qualitativa**: Inspeção manual dos clusters para verificar coerência semântica
- **Cruzamento Tema x Cluster**: Tabela mostrando a distribuição de temas em cada cluster

### Classificação (Naive Bayes)
- **Accuracy**: Taxa de acerto geral do modelo
- **Precision**: Precisão por classe temática
- **Recall**: Cobertura por classe temática
- **F1-Score**: Média harmônica entre precisão e recall

## 🎓 Aplicações

Este projeto serve como:
- **Ambiente de Estudo**: Experimentação em mineração de texto aplicada a concursos
- **Base de Dados Estruturada**: Facilita análises estatísticas e estudos temáticos
- **Sistema de Classificação**: Pode ser estendido para classificar novas questões automaticamente
- **Análise de Padrões**: Identificação de similaridades semânticas entre questões

## 🔮 Extensões Futuras

- Adição de novos concursos e bancas
- Experimentação com outros algoritmos (SVM, Random Forest, Deep Learning)
- Análises mais avançadas (topic modeling com LDA)
- Interface web para classificação interativa
- Análise de dificuldade das questões
- Sistema de recomendação de questões similares

## 📝 Notas

- A classificação inicial de temas é feita manualmente com base no edital/regras específicas de cada concurso
- O projeto foi estruturado de forma modular para facilitar manutenção e extensão
- Todos os modelos treinados são persistidos para reutilização sem retreinamento

## 👤 Autor

Projeto desenvolvido para análise e classificação automática de questões de concursos públicos da banca FCC.

---

**Licença**: Este projeto é destinado a fins educacionais e de pesquisa.
