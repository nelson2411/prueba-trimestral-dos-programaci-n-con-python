import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv


load_dotenv()  # Carga las variables de entorno desde el archivo .env


user = os.getenv("DB_USER", "root")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST", "localhost")
db_name = os.getenv("DB_NAME", "fastapi_incidentes")


# Configuracion de la URL de conexion a la base de datos
# Formato: mysql+mysqlconnector://<usuario>:<contraseña>@<host>/<nombre_base_de_datos>
SQLALCHEMY_DATABASE_URL = f"mysql+mysqlconnector://{user}:{password}@{host}/{db_name}"

# El motor de la base de datos
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Creamos sesión local para las consultas a la base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para los modelos de la base de datos
Base = declarative_base()

# Dependencia para obtener la base de datos en los endpoints
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()