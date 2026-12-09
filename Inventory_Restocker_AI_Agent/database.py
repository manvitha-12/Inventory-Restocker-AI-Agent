import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "inventory.db"

def connect():
    DB_PATH.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                current_stock INTEGER NOT NULL,
                daily_sales INTEGER NOT NULL,
                lead_time INTEGER NOT NULL,
                safety_days INTEGER NOT NULL,
                target_days INTEGER NOT NULL,
                supplier TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS decisions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                status TEXT NOT NULL,
                forecast_daily_demand INTEGER NOT NULL,
                reorder_point INTEGER NOT NULL,
                target_stock INTEGER NOT NULL,
                reorder_quantity INTEGER NOT NULL,
                reason TEXT NOT NULL,
                supplier TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(product_id) REFERENCES products(id)
            )
        """)
        count = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
        if count == 0:
            sample = [
                ("Wireless Mouse", 12, 5, 3, 2, 10, "TechSource Supplies"),
                ("Keyboard", 45, 3, 4, 2, 12, "TechSource Supplies"),
                ("USB Cable", 8, 4, 2, 2, 10, "CableKart Wholesale"),
                ("Laptop Stand", 30, 2, 5, 2, 14, "OfficePro Distributors"),
                ("Webcam", 6, 2, 4, 3, 14, "VisionTech Traders"),
                ("Headphones", 70, 4, 3, 2, 12, "AudioHub Wholesale")
            ]
            conn.executemany("""
                INSERT INTO products
                (name,current_stock,daily_sales,lead_time,safety_days,target_days,supplier)
                VALUES (?,?,?,?,?,?,?)
            """, sample)

def get_inventory():
    with connect() as conn:
        rows = conn.execute("SELECT * FROM products ORDER BY name").fetchall()
        return [dict(row) for row in rows]

def add_product(name, stock, sales, lead, safety, target, supplier):
    if not name or not supplier or min(stock, sales, lead, safety, target) < 0 or lead < 1:
        raise ValueError("Invalid product")
    with connect() as conn:
        conn.execute("""
            INSERT INTO products
            (name,current_stock,daily_sales,lead_time,safety_days,target_days,supplier)
            VALUES (?,?,?,?,?,?,?)
        """, (name, stock, sales, lead, safety, target, supplier))

def update_stock(product_id, quantity):
    with connect() as conn:
        conn.execute("UPDATE products SET current_stock = current_stock + ? WHERE id = ?",
                     (quantity, product_id))

def save_decision(product_id, decision):
    with connect() as conn:
        conn.execute("""
            INSERT INTO decisions
            (product_id,status,forecast_daily_demand,reorder_point,target_stock,
             reorder_quantity,reason,supplier)
            VALUES (?,?,?,?,?,?,?,?)
        """, (product_id, decision["status"], decision["forecast_daily_demand"],
              decision["reorder_point"], decision["target_stock"],
              decision["reorder_quantity"], decision["reason"], decision["supplier"]))

def get_decisions():
    with connect() as conn:
        rows = conn.execute("""
            SELECT d.*, p.name AS product_name
            FROM decisions d JOIN products p ON p.id = d.product_id
            WHERE d.id IN (SELECT MAX(id) FROM decisions GROUP BY product_id)
            ORDER BY CASE d.status WHEN 'REORDER' THEN 0 ELSE 1 END, p.name
        """).fetchall()
        return [dict(row) for row in rows]
