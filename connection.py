import os
import oracledb
from dotenv import load_dotenv

def init():
    load_dotenv()    

    try:
        conn = oracledb.connect(
            host=os.getenv("DB_HOST"),
            service_name=os.getenv("DB_SERVICE"),
            user=os.getenv("ORA_CR_USER"),
            password=os.getenv("ORA_CR_PASSWORD"),
        )
        cur = conn.cursor()
    except Exception as err:
        raise err
    return conn, cur

