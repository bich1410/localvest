from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CampaignCreate(BaseModel):
    title: str
    description: Optional[str] = None
    goal_amount: float
    deadline: datetime

class CampaignResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    goal_amount: float
    current_amount: float
    deadline: datetime
    owner_id: int
    created_at: datetime

    class Config:
        from_attributes = True