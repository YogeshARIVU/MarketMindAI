
from fastapi import APIRouter, HTTPException

from app.schemas.research import (
    ResearchRequest,
    ResearchResponse,
)
from app.services.research_service import run_company_research

router = APIRouter(
    prefix="/api/research",
    tags=["Research"],
)


@router.post("/", response_model=ResearchResponse)
def research_company(request: ResearchRequest):
    try:
        result = run_company_research(request.symbol)
        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Company research failed. Check backend logs.",
        )
