import os
import sys
from datetime import datetime, timezone
from fastapi import APIRouter
from app.models.compliance import ComplianceCheckRequest

# Dynamically add the skills directory so we can import compliance_tools
skills_path = os.path.join(os.getcwd(), '.antigravity', 'skills')
if skills_path not in sys.path:
    sys.path.append(skills_path)

from compliance_tools import calculate_risk

router = APIRouter(
    prefix="/compliance",
    tags=["compliance"]
)

@router.post("/verify-image")
def verify_image(request: ComplianceCheckRequest):
    risk_level = calculate_risk(request.confidence, request.is_structural)
    
    return {
        "realtor_license_id": request.realtor_license_id,
        "risk_rating": risk_level,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
