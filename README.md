
# SMILES to PDBQT Viewer (com MGLTools via Docker)

Aplicativo Streamlit para converter SMILES em modelos 3D interativos e arquivos PDBQT compatíveis com AutoDock Vina, utilizando o MGLTools rodando em um serviço Docker separado.

---

## Funcionalidades

- Entrada de SMILES para moléculas.
- Visualização 3D interativa da molécula gerada.
- Geração de arquivo `.pdbqt` usando o MGLTools para garantir compatibilidade total com AutoDock Vina.
- Download do arquivo `.pdbqt` gerado.

---

## Como Configurar e Rodar

### 1. Configurar o Serviço MGLTools via Docker

Este serviço roda o MGLTools (Python 2.7) em um container Docker, expondo uma API REST para preparar ligantes.

#### Passos:

1. Navegue até a pasta do serviço MGLTools (`mgltools_service`) que contém o `Dockerfile`, `app_mgltools.py` e `requirements.txt`.

2. Construa a imagem Docker:

```bash
docker build -t mgltools-service .
```

3. Rode o container Docker:

```bash
docker run -d -p 5000:5000 --name mgltools-api mgltools-service
```

4. Verifique se o serviço está rodando acessando:

```
http://localhost:5000
```

---

### 2. Configurar o Ambiente Python para o App Streamlit

#### Criar e ativar ambiente Conda (recomendado):

```bash
conda create -n smiles_env python=3.10 -y
conda activate smiles_env
```

#### Instalar dependências:

```bash
pip install streamlit rdkit-pypi py3dmol requests
```

> Nota: Caso tenha problemas com `rdkit-pypi`, instale o RDKit via Conda:

```bash
conda install -c conda-forge rdkit
```

---

### 3. Rodar o App Streamlit

1. Certifique-se de que o serviço Docker do MGLTools está rodando.

2. Execute o app Streamlit:

```bash
streamlit run app.py
```

3. No navegador, insira o SMILES da molécula e clique em **Gerar Modelo 3D e PDBQT**.

---

## Estrutura do Projeto

```
smiles-to-pdbqt-viewer/
│
├── app.py                 # Código do app Streamlit atualizado
├── README.md              # Este arquivo
└── mgltools_service/      # Pasta com Dockerfile e app do serviço MGLTools
    ├── Dockerfile
    ├── app_mgltools.py
    └── requirements.txt
```

---

## Dicas e Considerações

- Certifique-se de que o Docker está instalado e funcionando corretamente.
- O serviço MGLTools deve estar rodando antes de iniciar o app Streamlit.
- Ajuste o endereço do serviço no `app.py` caso rode o serviço em outro host ou porta.
- Para produção, considere adicionar autenticação e segurança na API do serviço MGLTools.
- Teste os arquivos `.pdbqt` gerados para garantir compatibilidade com seu workflow.

---

## Contato

Desenvolvido por FG Data

---

Se precisar de ajuda para configurar o Docker, o app ou qualquer outra coisa, estou à disposição!
