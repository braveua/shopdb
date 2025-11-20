from .connection import init

def select():
    pass
def insert():
    pass
def update():
    pass
def delete():
    pass
def get_shopid(domain):
    conn, cur = init()
    shopid = cur.callfunc("sh.get_shopid", int, [domain])
    cur.close
    conn.close()
    return shopid

# def save_rec_db(rec):
#     shopid =
    # cur.callproc(
    #     "sh.insert_price",
    #     (
    #         shopid,
    #         rec["akc"],
    #         rec["name"],
    #         rec["url"],
    #         rec["price"],
    #         rec["old_price"],
    #         rec["unit"],
    #     ),
    # )
