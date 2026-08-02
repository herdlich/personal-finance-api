from fastapi import Depends, APIRouter
from sqlalchemy.orm import Session

from src.app.service import get_summary_report
from src.app.database import get_session

from src.app.schemas import ReportSummaryResponse

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.get(
    "/summary",
    response_model=ReportSummaryResponse,
    summary="Get a summary report"
)
def get_summary_report_endpoint(session: Session = Depends(get_session)):
    return get_summary_report(session=session)
