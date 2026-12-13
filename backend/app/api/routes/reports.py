
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr, Field

from app.services.research_service import run_company_research
from app.notifications.gmail_service import send_research_report

router = APIRouter(
    prefix="/api/reports",
    tags=["Reports"],
)


class EmailReportRequest(BaseModel):
    symbol: str = Field(..., min_length=1, max_length=30)
    recipient: EmailStr


@router.post("/email")
def email_research_report(request: EmailReportRequest):
    try:
        # 1. Run company research
        research = run_company_research(request.symbol)

        # 2. Find the Markdown report
        agent_results = research.get("agent_results", [])

        report_content = None

        for result in agent_results:
            for evidence in result.get("evidence", []):
                if evidence.get("type") == "markdown_report":
                    report_content = evidence.get("content")
                    break

            if report_content:
                break

        if not report_content:
            raise ValueError("Generated research report was not found.")

        # 3. Send report through Gmail
        email_result = send_research_report(
            recipient=str(request.recipient),
            subject=f"MarketMind AI Research Report - {request.symbol}",
            report_content=report_content,
        )

        return {
            "status": "success",
            "symbol": request.symbol,
            "email": email_result,
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Report generation or email delivery failed. Check backend logs.",
        )
