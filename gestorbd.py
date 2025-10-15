# gestor_bd.py

import mysql.connector
from mysql.connector import Error
from contextlib import contextmanager
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class Gestor_baseDatos:
    def __init__(self, host='localhost', user='root', password='', database='tienda', port=3306):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port
        self._conn = None

    def conectar(self):
       
        if self._conn is None or not self._conn.is_connected():
            try:
                self._conn = mysql.connector.connect(
                    host=self.host,
                    user=self.user,
                    password=self.password,
                    database=self.database,
                    port=self.port,
                    autocommit=False
                )
                logging.info("Conexión a la base de datos establecida.")
            except Error as e:
                logging.error(f"Error al conectar a la base de datos: {e}")
                raise
        return self._conn

    def cerrar(self):
        
        if self._conn and self._conn.is_connected():
            try:
                self._conn.close()
                logging.info("Conexión cerrada.")
            except Error as e:
                logging.error(f"Error al cerrar la conexión: {e}")

    @contextmanager
    def cursor(self):
        
        conn = self.conectar()
        cursor = conn.cursor(dictionary=True)  # dictionary=True devuelve filas como dicts
        try:
            yield cursor
            conn.commit()
        except Exception as e:
            conn.rollback()
            logging.error(f"Error en transacción, se hizo rollback: {e}")
            raise
        finally:
            cursor.close()

    def ejecutar_consulta(self, query, params=None):
       
        params = params or ()
        with self.cursor() as cur:
            cur.execute(query, params)
            logging.info(f"Consulta ejecutada: {cur.statement}")
            return cur.rowcount

    def ejecutar_many(self, query, seq_of_params):
        
        with self.cursor() as cur:
            cur.executemany(query, seq_of_params)
            logging.info(f"ejecutemany: {cur.rowcount} filas afectadas.")
            return cur.rowcount

    def obtener_datos(self, query, params=None):
        
        params = params or ()
        conn = self.conectar()
        cur = conn.cursor(dictionary=True)
        try:
            cur.execute(query, params)
            rows = cur.fetchall()
            logging.info(f"SELECT ejecutado: {cur.statement} -> {len(rows)} filas.")
            return rows
        except Exception as e:
            logging.error(f"Error al obtener datos: {e}")
            raise
        finally:
            cur.close()

    def existe_bd(self):
        
        try:
            self.conectar()
            return True
        except Exception:
            return False

    def __del__(self):
        # Intentar cerrar la conexión al destruir el objeto
        try:
            self.cerrar()
        except Exception:
            pass
