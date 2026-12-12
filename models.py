
from pydantic import BaseModel
from typing import Optional
from datetime import date


class Claim(BaseModel):
    claim_id: Optional[str] = None
    customer_name: Optional[str] = None
    policy_number: Optional[str] = None
    incident_date: Optional[date] = None
    claim_amount: Optional[float] = None
