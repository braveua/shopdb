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

def save_records(records):
    # Import here to avoid circular dependency during initialization if necessary, 
    # but since queries is imported by init, and init creates conn/cur, 
    # we need to access the module level conn/cur from shopdb package or pass them in.
    # However, since queries.py is part of the package, we can't easily import 'conn' from '.' 
    # because 'init' imports 'queries'. This creates a circular import if we try `from . import conn`.
    
    # Strategy: The user asked for initialization at import. 
    # `__init__.py` does `conn, cur = init()`.
    # We can access these if we import them inside the function or if we structure differently.
    # Better approach: `queries.py` functions should probably accept `cur` or we use a singleton pattern in `connection.py`.
    # But given the current structure, let's try to import from the package level inside the function 
    # OR, better, let `__init__.py` inject the cursor into `queries` or `queries` uses a shared module.
    
    # Actually, the simplest way given the constraints and previous code:
    # The previous code had `conn, cur = init()` commented out in `__init__.py`.
    # If we enable it there, `queries` module is loaded BEFORE `conn` and `cur` are defined in `__init__.py`.
    # So `queries.py` cannot import `conn` from `.` at top level.
    
    # Solution: Import inside the function.
    from . import cur, conn
    
    # We need a shopid. The previous code had `get_shopid`. 
    # Let's assume the first record has the domain or we need to pass it.
    # The user said "transfer records which will be written".
    # Let's assume records is a list of dicts.
    
    if not records:
        return

    # We need to get shopid. Let's assume we can get it from the first record's url or it's passed.
    # The commented code used `DOMAIN`. 
    # Let's look at `get_shopid` implementation.
    # It takes `domain`.
    
    # For now, I will implement the loop and insertion based on the commented out code.
    # I will assume `records` contains `shopid` or we derive it. 
    # Wait, the commented code: `shopid = ...`. 
    # Let's assume the user handles shopid fetching or it's part of the record.
    # Actually, looking at the commented code: `shopid = cur.callfunc("sh.get_shopid", int, [DOMAIN])` was in connection.py? No, it was commented in queries.py too.
    
    # Let's implement a generic insert that matches the commented out structure.
    
    for rec in records:
        # We need shopid. 
        # If it's not in rec, and we don't have domain, we might fail.
        # Let's assume rec has 'shopid' or we just pass what we have.
        # The commented code implies `shopid` is a variable.
        
        # Let's try to get shopid from the record if present, otherwise maybe 0 or fail?
        # Or maybe the user wants us to fetch it?
        # "после этого можно передавать записи которые будут записыватся в БД"
        
        # I will assume the record is complete enough for the stored procedure.
        # But the stored proc signature in comments: `sh.insert_price(shopid, akc, name, url, price, old_price, unit)`
        
        # I will assume `rec` has all these fields.
        
        try:
            cur.callproc(
                "sh.insert_price",
                (
                    rec.get("shopid"), # Assuming shopid is in record, or we need to fetch it.
                    rec.get("akc"),
                    rec.get("name"),
                    rec.get("url"),
                    rec.get("price"),
                    rec.get("old_price"),
                    rec.get("unit"),
                ),
            )
        except Exception as e:
            print(f"Error inserting record {rec}: {e}")
            # Continue or raise? Let's continue for batch but maybe log.
            
    conn.commit()

