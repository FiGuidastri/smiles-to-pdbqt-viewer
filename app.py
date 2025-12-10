import streamlit as st
from rdkit import Chem
from rdkit.Chem import AllChem
import py3dmol
import os
import requests  # Nova importação
import tempfile  # Para criar arquivos temporários

# URL do serviço MGLTools (rodando no Docker)
MGLTOOLS_SERVICE_URL = "http://localhost:5000/prepare_ligand"

def generate_3d_mol(smiles):
    """GERA UMA MOLÉCULA RDKit COM COORDENADAS 3D A PARTIR DE UMA STRING SMILES"""
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    mol = Chem.AddHs(mol)
    AllChem.EmbedMolecule(mol)
    AllChem.UFFOptimizeMolecule(mol)
    return mol

def mol_to_pdb_block(mol):
    """CONVERTE UM OBJETO RDKit MOL PARA UM BLOCO PDB"""
    return Chem.MolToPDBBlock(mol)

def save_pdbqt_via_mgltools_docker(mol, output_name):
    """
    Salva a molécula como .pdb, envia para o serviço MGLTools Docker,
    e salva o .pdbqt retornado.
    """
    pdbqt_file = f"{output_name}.pdbqt"

    # Criar um arquivo .pdb temporário
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdb") as tmp_pdb:
        tmp_pdb.write(Chem.MolToPDBBlock(mol).encode())
        pdb_path = tmp_pdb.name

    try:
        # Enviar o arquivo .pdb para o serviço MGLTools
        with open(pdb_path, 'rb') as f:
            files = {'pdb_file': (os.path.basename(pdb_path), f, 'chemical/x-pdb')}
            response = requests.post(MGLTOOLS_SERVICE_URL, files=files)

        # Verificar se a requisição foi bem-sucedida
        if response.status_code != 200:
            raise Exception(f"Erro no serviço MGLTools: {response.text}")

        # Salvar o conteúdo do .pdbqt retornado
        with open(pdbqt_file, 'wb') as f:
            f.write(response.content)

        return pdbqt_file

    finally:
        # Remover o arquivo .pdb temporário
        if os.path.exists(pdb_path):
            os.remove(pdb_path)

def show_molecule_3d(pdb_block):
    """Exibe a molécula 3D interativamente no Streamlit usando py3dmol."""
    view = py3dmol.view(width=400, height=400)
    view.addModel(pdb_block, 'pdb')
    view.setStyle({'stick': {}})
    view.zoomTo()
    st.components.v1.html(view._make_html(), width=400, height=400, scrolling=False)

# --- Interface do Streamlit ---
st.set_page_config(page_title="SMILES to PDBQT Viewer (MGLTools)", page_icon="🔬")
st.title("🔬 SMILES to PDBQT Viewer (com MGLTools)")
st.markdown("Converta SMILES em modelos 3D interativos e arquivos PDBQT compatíveis com AutoDock Vina.")

smiles_input = st.text_input(
    "Digite o SMILES da molécula:",
    "CCO",
    help="Ex: CCO (Etanol), CC(=O)Oc1ccccc1C(=O)O (Aspirina)"
)

if st.button("🔍 Gerar Modelo 3D e PDBQT"):
    if not smiles_input:
        st.warning("Por favor, insira uma string SMILES válida.")
    else:
        with st.spinner("Processando molécula com RDKit..."):
            mol = generate_3d_mol(smiles_input)

            if mol is None:
                st.error("❌ SMILES inválido ou não pôde ser processado.")
            else:
                pdb_block = mol_to_pdb_block(mol)
                st.subheader("🧬 Visualização 3D da Molécula")
                show_molecule_3d(pdb_block)

                st.subheader("⬇️ Download do Arquivo PDBQT")
                try:
                    safe_smiles_name = "".join(c for c in smiles_input if c.isalnum() or c in ('-', '_')).strip()
                    if not safe_smiles_name:
                        safe_smiles_name = "molecule"

                    with st.spinner("Gerando PDBQT com MGLTools via Docker..."):
                        pdbqt_file_path = save_pdbqt_via_mgltools_docker(mol, safe_smiles_name)

                    with open(pdbqt_file_path, "rb") as f:
                        st.download_button(
                            label=f"📥 Baixar {safe_smiles_name}.pdbqt",
                            data=f,
                            file_name=f"{safe_smiles_name}.pdbqt",
                            mime="chemical/x-pdbqt"
                        )

                    # Opcional: remover o arquivo PDBQT após o download
                    os.remove(pdbqt_file_path)
                    st.success("✅ Arquivo PDBQT gerado com MGLTools e pronto para download!")

                except requests.exceptions.ConnectionError:
                    st.error("❌ Não foi possível conectar ao serviço MGLTools. "
                             "Certifique-se de que o container Docker está rodando em `http://localhost:5000`.")
                except Exception as e:
                    st.error(f"❌ Erro ao gerar PDBQT com MGLTools: {e}")

st.markdown("---")
st.markdown("Desenvolvido com ❤️ por FG Data")