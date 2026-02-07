# Usamos la imagen oficial de Apache Spark con Python
FROM apache/spark:4.1.0-scala2.13-java21-python3-ubuntu

ENV SPARK_HOME=/opt/spark
ENV PATH=$SPARK_HOME/bin:$PATH
ENV PYTHONUNBUFFERED=1

USER root

# Instalar pip y deps para PySpark ML
RUN apt-get update && apt-get install -y python3-pip && \
    pip install --upgrade pip && \
    pip install numpy pandas scipy scikit-learn && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

USER root

# Copiar tus scripts
COPY ./scripts /opt/spark/scripts

# Directorio para volumen de datos
VOLUME ["/tmp/data"]

CMD ["spark-shell"]

