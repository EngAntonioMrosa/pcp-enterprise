from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime

class ProductionUpdate(BaseModel):
    op_id: int
    part_id: str
    quantity: int = Field(..., gt=0)
    hours_spent: float = Field(..., gt=0)
    operator_name: str
    status: str

    @validator('status')
    def validate_status(cls, v):
        allowed = ['In Progress', 'Completed', 'Blocked']
        if v not in allowed:
            raise ValueError(f"Status must be one of {allowed}")
        return v

class OperatorCapacity(BaseModel):
    name: str
    effective_hours: float = Field(..., gt=0)
    demand_hours: float = Field(..., ge=0)

    @property
    def utilization(self):
        return (self.demand_hours / self.effective_hours) * 100
