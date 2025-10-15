FROM apache/airflow:2.10.2

# Copiar requirements.txt
COPY requirements.txt .

# Instalar dependencias como root
USER airflow
RUN pip install --no-cache-dir -r requirements.txt


