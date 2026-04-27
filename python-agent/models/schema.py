from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class QueryLog(Base):
    __tablename__ = "query_logs"
    
    id = Column(Integer, primary_key=True)
    natural_language_query = Column(String)
    generated_sql = Column(String)
    status = Column(String) # 'success', 'failed', 'invalid_data'
    created_at = Column(DateTime)