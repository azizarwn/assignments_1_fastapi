from sqlmodel import create_engine, Session

# engine adalah sebuah function agar python bisa berbicara dgn database
engine = create_engine(url="sqlite:///database.db")

# ketika database tersambung, setiap melakukan action, 
# seperti mengambil atau membuat data, kita membutuhkan session sbg connection.
# session disini untuk menyambungkan python dgn database.
# ini adalah default function
def get_db():
    with Session(bind=engine) as session:
        yield session
