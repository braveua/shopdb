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
        # shopid = cur.callfunc("sh.get_shopid", int, [DOMAIN])
    except Exception as err:
        # logging.critical(f"Shop:ATB. Error connect to DB. {err}")
        # exit()
        raise err
    return conn, cur #, shopid

