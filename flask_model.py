from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Date, String, Integer, Float, ForeignKey, Date, Table, Column
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from datetime import date

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class = Base)

db.init_app(app)

ticket_mechanics = Table(
    'ticket_mechanics',
    Base.metadata,
    Column('ticket_id', Integer, ForeignKey('service_tickets.id')),
    Column('mechanic_id', Integer, ForeignKey('mechanics.id'))
)

class Customers(Base):
    __tablename__ = 'customers'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(255), nullable=False)
    last_name: Mapped[str] = mapped_column(String(255),nullable=False)
    email: Mapped[str] = mapped_column(String(360),nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)
    address: Mapped[str] = mapped_column(String(255))

    service_tickets: Mapped[list['ServiceTicket']] = relationship('ServiceTicket', back_populates = 'customer')

class Mechanics(Base):
    __tablename__ = 'mechanics'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(255), nullable=False)
    last_name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(360), nullable = False)
    password: Mapped[str] = mapped_column(String(200), nullable = False)
    salary: Mapped[float] = mapped_column(Float, nullable=False)
    address: Mapped[str] = mapped_column(String(255))

    ticketsPerMechanics: Mapped[list['ServiceTicket']] = relationship('ServiceTicket', secondary = ticket_mechanics, back_populates = 'mechanicsPerTicket')

class ServiceTicket(Base):
    __tablename__ = 'service_tickets'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_id: Mapped[int] = mapped_column(Integer,ForeignKey('customers.id'), nullable = False)
    service_desc: Mapped[str] = mapped_column(String(255), nullable=False)
    price: Mapped[float] = mapped_column(Float)
    VIN: Mapped[str] = mapped_column(String(200), nullable = False)
    service_date: Mapped[date] = mapped_column(Date, nullable=False)

    customer: Mapped['Customers'] = relationship('Customers', back_populates = 'service_tickets')
    mechanicsPerTicket: Mapped[list['Mechanics']] = relationship('Mechanics', secondary = ticket_mechanics, back_populates= 'ticketsPerMechanics')

with app.app_context():
    db.create_all()

app.run()
