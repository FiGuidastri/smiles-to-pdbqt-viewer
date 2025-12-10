# Use uma imagem base com Python 2.7
FROM python:2.7-slim-buster

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    wget \
    unzip \
    libgl1-mesa-glx \
    libsm6 \
    libxext6 \
    libxrender1 \
    && rm -rf /var/lib/apt/lists/*

# Variáveis de ambiente para o MGLTools
ENV MGLTOOLS_VERSION 1.5.7
ENV MGLTOOLS_INSTALL_DIR /opt/mgltools

# Baixar e instalar MGLTools
# Nota: O link pode mudar, verifique o site oficial do MGLTools para a versão mais recente
RUN wget https://ccsb.scripps.edu/mgltools/wp-content/uploads/2023/12/mgltools_x86_64Linux2_1.5.7.tar.gz -O /tmp/mgltools.tar.gz \
    && mkdir -p ${MGLTOOLS_INSTALL_DIR} \
    && tar -xzf /tmp/mgltools.tar.gz -C ${MGLTOOLS_INSTALL_DIR} --strip-components=1 \
    && rm /tmp/mgltools.tar.gz

# Configurar o PATH para o pythonsh do MGLTools
ENV PATH="${MGLTOOLS_INSTALL_DIR}/bin:${PATH}"
ENV PYTHONPATH="${MGLTOOLS_INSTALL_DIR}/lib/python2.7/site-packages:${PYTHONPATH}"

# Copiar o script prepare_ligand4.py para um local acessível
# O script original está em MGLToolsPckgs/AutoDockTools/Utilities24/
RUN cp ${MGLTOOLS_INSTALL_DIR}/MGLToolsPckgs/AutoDockTools/Utilities24/prepare_ligand4.py /usr/local/bin/prepare_ligand4.py

# Instalar Flask e outras dependências Python
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copiar o aplicativo Flask
COPY app_mgltools.py .

# Expor a porta que o Flask vai usar
EXPOSE 5000

# Comando para rodar o aplicativo Flask
CMD ["python", "app_mgltools.py"]