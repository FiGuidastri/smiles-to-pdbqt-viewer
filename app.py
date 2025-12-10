import streamlit as st
from rdkit import Chem
from rdkit.Chem import AllChem
import py3dmol
import subprocess
import os

def generate_3d_mol(smiles):
    '''GERA UMA MOLECULOA RDKIT COM COORDENADAS 3D A PARTIR DE UMA STRING SMILES'''
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    mol = Chem.AddHs(mol)
    AllChem.EmbedMolecule(mol)
    AllChem.UFFOptimizeMolecule(mol)
    return mol

def mol_to_pdb_block(mol):
    '''CONVERTE UM OBJETO RDKIT MOL PARA UM BLOCO PDB'''
    pdb_block = Chem.MolToPDBBlock(mol)
    return pdb_block

def save_pdbqt(mol, output_name):
    """Salva a molécula RDKit como um arquivo PDBQT usando Open Babel."""
    mol_file = f"{output_name}.mol"
    pdbqt_file = f"{output_name}.pdbqt"
    
    # Salva a molécula como .mol temporariamente
    writer = Chem.SDWriter(mol_file)
    writer.write(mol)
    writer.close()  
    
    # Converte .mol para .pdbqt usando Open Babel
    # O 'check=True' fará com que o Python levante uma exceção se o comando falhar
    subprocess.run(["obabel", "-imol", mol_file, "-opdbqt", "-O", pdbqt_file], check=True)
    
    # Remove o arquivo .mol temporário
    os.remove(mol_file)
    return pdbqt_file

def show_molecule_3d(pdb_block):
    """Exibe a molécula 3D interativamente no Streamlit usando py3dmol."""
    view = py3dmol.view(width=400, height=400)
    view.addModel(pdb_block, 'pdb')
    view.setStyle({'stick': {}}) # Estilo de visualização (sticks)
    view.zoomTo() # Ajusta o zoom para a molécula
    
    # Renderiza o visualizador 3D no Streamlit
    st.components.v1.html(view._make_html(), width=400, height=400, scrolling=False)
    
    # --- Interface do Streamlit ---
st.set_page_config(page_title="SMILES to PDBQT Viewer", page_icon="🔬")
st.title("🔬 SMILES to PDBQT Viewer")
st.markdown("Converta SMILES em modelos 3D interativos e arquivos PDBQT para docking molecular.")

smiles_input = st.text_input("Digite o SMILES da molécula:", "CCO", help="Ex: CCO (Etanol), CC(=O)Oc1ccccc1C(=O)O (Aspirina)")

if st.button("🔍 Gerar Modelo 3D e PDBQT"):
    if not smiles_input:
        st.warning("Por favor, insira uma string SMILES válida.")
    else:
        with st.spinner("Processando molécula..."):
            mol = generate_3d_mol(smiles_input)
            
            if mol is None:
                st.error("❌ SMILES inválido ou não pôde ser processado. Verifique a sintaxe do SMILES.")
            else:
                pdb_block = mol_to_pdb_block(mol)
                
                st.subheader("🧬 Visualização 3D da Molécula")
                show_molecule_3d(pdb_block)
                
                st.subheader("⬇️ Download do Arquivo PDBQT")
                try:
                    # O nome do arquivo PDBQT será baseado no SMILES ou um nome padrão
                    safe_smiles_name = "".join(c for c in smiles_input if c.isalnum() or c in ('-', '_')).strip()
                    if not safe_smiles_name:
                        safe_smiles_name = "molecule"
                    
                    pdbqt_file_path = save_pdbqt(mol, safe_smiles_name)
                    
                    with open(pdbqt_file_path, "rb") as f:
                        st.download_button(
                            label=f"📥 Baixar {safe_smiles_name}.pdbqt",
                            data=f,
                            file_name=f"{safe_smiles_name}.pdbqt",
                            mime="chemical/x-pdbqt"
                        )
                    # Opcional: remover o arquivo PDBQT após o download para manter o ambiente limpo
                    os.remove(pdbqt_file_path)
                    st.success("✅ Arquivo PDBQT gerado e pronto para download!")

                except FileNotFoundError:
                    st.error("❌ Erro: Open Babel não encontrado ou não está no PATH. Certifique-se de que o Open Babel está instalado corretamente.")
                except subprocess.CalledProcessError as e:
                    st.error(f"❌ Erro ao executar Open Babel: {e}. Verifique a instalação do Open Babel.")
                except Exception as e:
                    st.error(f"❌ Ocorreu um erro inesperado ao gerar o PDBQT: {e}")

st.markdown("---")
st.markdown("Desenvolvido com ❤️ por FG Data")