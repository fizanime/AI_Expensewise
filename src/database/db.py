from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///expensewise.db")
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database Models
class UserDB(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    region = Column(String, nullable=False)
    ethical_preference = Column(String, default="mixed")
    hobbies = Column(String, default="")  # Comma-separated hobbies
    created_at = Column(DateTime, default=datetime.utcnow)
    
    incomes = relationship("IncomeDB", back_populates="user")
    loans = relationship("LoanDB", back_populates="user")
    credit_cards = relationship("CreditCardDB", back_populates="user")
    expenses = relationship("ExpenseDB", back_populates="user")

class IncomeDB(Base):
    __tablename__ = "incomes"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    monthly_salary = Column(Float, nullable=False)
    bonus = Column(Float, default=0)
    other_income = Column(Float, default=0)
    month = Column(String, nullable=False)  # YYYY-MM
    
    user = relationship("UserDB", back_populates="incomes")

class LoanDB(Base):
    __tablename__ = "loans"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    loan_type = Column(String, nullable=False)
    principal = Column(Float, nullable=False)
    emi = Column(Float, nullable=False)
    remaining_amount = Column(Float, nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    
    user = relationship("UserDB", back_populates="loans")

class CreditCardDB(Base):
    __tablename__ = "credit_cards"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    card_name = Column(String, nullable=False)
    limit = Column(Float, nullable=False)
    current_usage = Column(Float, default=0)
    due_date = Column(Integer, nullable=False)
    
    user = relationship("UserDB", back_populates="credit_cards")

class ExpenseDB(Base):
    __tablename__ = "expenses"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    amount = Column(Float, nullable=False)
    category = Column(String, nullable=False)
    description = Column(String)
    date = Column(DateTime, default=datetime.utcnow)
    is_recurring = Column(Boolean, default=False)
    
    user = relationship("UserDB", back_populates="expenses")

def init_db():
    """Initialize database tables"""
    Base.metadata.create_all(bind=engine)

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
