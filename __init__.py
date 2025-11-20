from .connection import init
from .queries import get_shopid, select, insert, update, delete, save_records

conn, cur = init()

__all__ = ["init", "conn", "cur", "save_records", "get_shopid"]

