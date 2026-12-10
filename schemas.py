class LeaveCreate(BaseModel):
    employee_name: str = Field(min_length=1)

    leave_type: str

    leave_days: int = Field(ge = 1, le = 30)

    approval_status: Literal[
        "Pending",
        "Approved",
        "Rejected"
    ] = "pending"

    class LeaveResponse(LeaveCreate):

        id: int
        class config:
            from_attributes =True