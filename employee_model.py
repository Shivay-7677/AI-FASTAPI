from sqlalchemy import (Column,Integer,String,Numeric)
from config.database import Base

class Customer(Base):
    __tablename__= "employee_leaves"
    id = Column(Integer,primary_key=True, index=True)
    employee_name = Column(string(100), nullable = False)
    leave_type = Column(string(100), nullable = False)
    leave_days = Column(string(100), nullable = False)


    approval_status = Column(
        string(100),default = "pending",
          nullable = False
          )
