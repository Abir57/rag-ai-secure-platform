from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://raguser:ragpass@localhost:5432/rag_ai_db")

conn = engine.connect()
print("✅ DATABASE OK")
conn.close()