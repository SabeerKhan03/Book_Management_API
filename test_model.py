from models import Book

print("Table:", Book.__tablename__)

print("Columns:")
for column in Book.__table__.columns:
    print(column.name, column.type)