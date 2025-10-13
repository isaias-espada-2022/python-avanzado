from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Parámetros de conexión
usuario = 'appuser'
contraseña = '4Ppuser#'
host = 'localhost'  # o una IP
puerto = 3306       # puerto por defecto de MySQL
base_datos = 'empleados'

# Crear el engine
engine = create_engine(f'mysql+pymysql://{usuario}:{contraseña}@{host}:{puerto}/{base_datos}')

Session = sessionmaker(bind=engine)
session = Session()

ModeloBase = declarative_base()
