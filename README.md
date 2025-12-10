# SMILES to PDBQT Viewer

![SMILES to PDBQT Viewer Screenshot](https://via.placeholder.com/800x400?text=SMILES+to+PDBQT+Viewer+Screenshot)
*(Substitua esta imagem por uma captura de tela real do seu aplicativo)*

Aplicativo Streamlit para converter SMILES (Simplified Molecular Input Line Entry System) em modelos 3D interativos e arquivos PDBQT, comumente usados em docking molecular.

## 🧪 Funcionalidades

-   **Entrada de SMILES:** Insira uma string SMILES para a molécula desejada.
-   **Visualização 3D Interativa:** Veja a estrutura 3D da molécula gerada diretamente no navegador, com a capacidade de girar e aplicar zoom.
-   **Geração de PDBQT:** Converte a molécula 3D em um arquivo no formato PDBQT.
-   **Download do Arquivo:** Baixe o arquivo PDBQT gerado para uso em ferramentas de docking molecular como o AutoDock Vina.

## 🛠 Dependências

Este projeto utiliza as seguintes bibliotecas:

-   **RDKit:** Para manipulação de moléculas, adição de hidrogênios e geração de coordenadas 3D.
-   **Open Babel:** Para a conversão final do formato `.mol` para `.pdbqt`.
-   **Streamlit:** Para a criação da interface web interativa.
-   **py3dmol:** Para a visualização 3D das moléculas no Streamlit.

## 🚀 Como Configurar e Rodar

Siga os passos abaixo para configurar o ambiente e executar o aplicativo.

### 1. Configuração do Ambiente Conda

É altamente recomendado usar o Conda para gerenciar o ambiente, pois o RDKit e o Open Babel possuem dependências nativas complexas que o Conda gerencia de forma eficiente.

#### Opção A: Criar o ambiente manualmente

1.  **Crie um novo ambiente Conda:**
    ```bash
    conda create -n smiles_env python=3.10 -y
    ```
2.  **Ative o ambiente:**
    ```bash
    conda activate smiles_env
    ```
3.  **Instale as bibliotecas RDKit e Open Babel via Conda-Forge:**
    ```bash
    conda install -c conda-forge rdkit openbabel -y
    ```
4.  **Instale as bibliotecas Streamlit e py3dmol via Pip:**
    ```bash
    pip install streamlit py3dmol
    ```

#### Opção B: Criar o ambiente usando `environment.yml`

Se você tiver o arquivo `environment.yml` (fornecido abaixo), pode criar o ambiente com um único comando:

1.  **Crie o ambiente a partir do arquivo:**
    ```bash
    conda env create -f environment.yml
    ```
2.  **Ative o ambiente:**
    ```bash
    conda activate smiles_env
    ```

### 2. Estrutura do Projeto

Certifique-se de que seus arquivos estejam organizados da seguinte forma:

smiles-to-pdbqt-viewer/
│
├── app.py
├── environment.yml
└── README.md


### 3. Arquivo `environment.yml`

Crie um arquivo chamado `environment.yml` na raiz do seu projeto com o seguinte conteúdo:

```yaml
name: smiles_env
channels:
  - conda-forge
  - defaults
dependencies:
  - python=3.10
  - rdkit
  - openbabel
  - pip
  - pip:
    - streamlit
    - py3dmol