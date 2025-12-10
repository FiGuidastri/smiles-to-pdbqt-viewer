import os
import subprocess
from flask import Flask, request, send_file
import tempfile

app = Flask(__name__)

# Caminho para o script prepare_ligand4.py dentro do container
PREPARE_LIGAND_SCRIPT = "/usr/local/bin/prepare_ligand4.py"
# O executável pythonsh do MGLTools já está no PATH configurado no Dockerfile

@app.route('/prepare_ligand', methods=['POST'])
def prepare_ligand():
    if 'pdb_file' not in request.files:
        return "Nenhum arquivo PDB enviado", 400

    pdb_file_storage = request.files['pdb_file']
    
    # Criar arquivos temporários
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdb") as tmp_pdb:
        pdb_file_storage.save(tmp_pdb.name)
        pdb_path = tmp_pdb.name

    pdbqt_path = pdb_path.replace(".pdb", ".pdbqt")

    try:
        # Comando para executar prepare_ligand4.py
        # Usamos 'pythonsh' que está no PATH do MGLTools
        cmd = [
            "pythonsh", # Executável Python 2.7 do MGLTools
            PREPARE_LIGAND_SCRIPT,
            "-l", pdb_path,
            "-o", pdbqt_path
        ]
        
        # Executar o comando
        process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        stdout, stderr = process.communicate()

        if process.returncode != 0:
            return "Erro ao processar ligante com MGLTools: " + stderr, 500

        # Verificar se o arquivo PDBQT foi criado
        if not os.path.exists(pdbqt_path):
            return "Erro: Arquivo PDBQT não foi gerado pelo MGLTools.", 500

        # Enviar o arquivo PDBQT de volta
        return send_file(pdbqt_path, as_attachment=True, attachment_filename="ligand.pdbqt", mimetype="chemical/x-pdbqt")

    except Exception as e:
        return "Erro interno do servidor: " + str(e), 500
    finally:
        # Limpar arquivos temporários
        if os.path.exists(pdb_path):
            os.remove(pdb_path)
        if os.path.exists(pdbqt_path):
            os.remove(pdbqt_path)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)