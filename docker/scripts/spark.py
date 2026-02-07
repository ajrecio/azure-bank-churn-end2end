from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.ml.functions import vector_to_array
from pyspark.ml.feature import StringIndexer, VectorAssembler, StandardScaler
from pyspark.ml.classification import RandomForestClassifier
from pyspark.ml import Pipeline
import numpy

# 1. Iniciar sesión única de Spark
spark = SparkSession.builder \
    .appName("ChurnProject_Integrated_Phase2_3") \
    .getOrCreate()

print("Iniciando Fase 2: División del dataset...")

# 2. Carga del dataset desde la ruta confirmada en el volumen
df = spark.read.csv("/tmp/data/churn.csv", header=True, inferSchema=True)

# 3. División del dataset (Punto 6)
# Separamos 80% para entrenar el modelo y 20% como "dato nuevo" (Test Raw)
train_df, test_raw_df = df.randomSplit([0.8, 0.2], seed=42)

# Guardamos el Test Raw para que sea la entrada del Pipeline B (Cloud)
# Se guarda en /tmp/data para que lo veas en la carpeta 'data' de Windows
test_raw_df.write.mode("overwrite").csv("/tmp/data/test_raw", header=True)
train_df.write.mode("overwrite").csv("/tmp/data/train_raw", header=True)

print(f"División completada. Registros Train: {train_df.count()}, Registros Test Raw: {test_raw_df.count()}")

# --- FASE 3: MODELADO Y ML (Punto 7) ---
print("Iniciando Fase 3: Modelado y Entrenamiento...")

# 4. Feature Engineering
# Indexar variables categóricas
indexer_geo = StringIndexer(inputCol="Geography", outputCol="GeoIndex", handleInvalid="keep")
indexer_gender = StringIndexer(inputCol="Gender", outputCol="GenderIndex", handleInvalid="keep")

# Selección de variables para el modelo
feature_cols = ["CreditScore", "Age", "Tenure", "Balance", "NumOfProducts",
                "HasCrCard", "IsActiveMember", "EstimatedSalary", "GeoIndex", "GenderIndex"]

assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")

# Escalar características (no es necesario para RandomForest, pero lo mantengo para no cambiar tu pipeline)
scaler = StandardScaler(inputCol="features", outputCol="scaledFeatures")

# 5. Definir el modelo (Random Forest)
rf = RandomForestClassifier(labelCol="Exited", featuresCol="scaledFeatures", numTrees=100)

# 6. Crear y entrenar el Pipeline de ML
pipeline = Pipeline(stages=[indexer_geo, indexer_gender, assembler, scaler, rf])
model = pipeline.fit(train_df)

# 7. Generar predicciones sobre el Test Raw (Simulando datos de negocio nuevos)
predictions = model.transform(test_raw_df)

# 8. Guardar Artefactos Finales en el volumen de datos
# Guardar el modelo serializado
model.write().overwrite().save("/tmp/data/models/churn_rf_model")

# Guardar predicciones en formato "plano" para SQL (evita VectorUDT)
# prob_churn = probabilidad de la clase 1 (churn)
pred_flat = (
    predictions
    .withColumn("prob_churn", vector_to_array("probability")[1])
    .withColumn("run_ts", F.current_timestamp())
    .withColumn("model_name", F.lit("rf_v1"))
    .select("CustomerId", "Exited", "prediction", "prob_churn", "model_name", "run_ts")
)

# Recomendado para escalabilidad y para carga a SQL desde ADF: Parquet
pred_flat.write.mode("overwrite").parquet("/tmp/data/test_predictions_flat")

print("Proceso finalizado con éxito.")
print("Artefactos generados en ./data: 'test_raw', 'train_raw', 'test_predictions_flat' y 'models/churn_rf_model'")
