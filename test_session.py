from sqlalchemy import text
from database import get_db

for db in get_db():
    result = db.execute(text("SELECT 1"))
    print("Session working!")
    print("Result:", result.scalar())