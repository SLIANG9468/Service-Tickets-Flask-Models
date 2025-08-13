from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Date, String, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from datetime import date

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class = Base)

db.init_app(app)

class Customers(Base):
    __table__ = 'customers'

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(255), nullable=False)
    last_name: Mapped[str] = mapped_column(String(255),nullable=False)
    email: Mapped[str] = mapped_column(String(360),nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)
    address: Mapped[str] = mapped_column(String(255))
    
with app.app_context():
    db.create_all()

app.run()

