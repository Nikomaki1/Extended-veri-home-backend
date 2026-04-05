from pydantic import BaseModel, Field

class ComplianceCheckRequest(BaseModel):
    # Enforcing the realtor_standards rule: 8 character string
    realtor_license_id: str = Field(
        ..., 
        min_length=8, 
        max_length=8, 
        description="Must be exactly 8 characters long."
    )
    confidence: float
    is_structural: bool
