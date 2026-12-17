from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional, Literal

app = FastAPI(title="Employee Leave Management System")

class LeaveRequest(BaseModel):
    request_id: int
    employee_name: str
    leave_type: str
    days: int = Field(..., gt=0)
    status: str = "pending"

class LeaveStatusUpdate(BaseModel):
    status: Literal["approved", "rejected"]

leaves_db: List[LeaveRequest] = []

@app.post("/leaves", response_model=LeaveRequest)
def submit_leave(leave: LeaveRequest):
    for existing in leaves_db:
        if existing.request_id == leave.request_id:
            raise HTTPException(status_code=400, detail="Request ID already exists")
    leaves_db.append(leave)
    return leave

@app.get("/leaves", response_model=List[LeaveRequest])
def get_leaves(leave_type: Optional[str] = None):
    if leave_type:
        return [leave for leave in leaves_db if leave.leave_type.lower() == leave_type.lower()]
    return leaves_db

@app.get("/leaves/{request_id}", response_model=LeaveRequest)
def get_leave_by_id(request_id: int):
    for leave in leaves_db:
        if leave.request_id == request_id:
            return leave
    raise HTTPException(status_code=404, detail="Leave request not found")

@app.patch("/leaves/{request_id}/status", response_model=LeaveRequest)
def update_leave_status(request_id: int, status_data: LeaveStatusUpdate):
    for leave in leaves_db:
        if leave.request_id == request_id:
            leave.status = status_data.status
            return leave
    raise HTTPException(status_code=404, detail="Leave request not found")
