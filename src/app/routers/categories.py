from fastapi import Depends, APIRouter
from sqlalchemy.orm import Session

from src.app.service import (
    create_category,
    list_categories,
)

from src.app.database import get_session

from src.app.schemas import CategoryCreate, CategoryResponse

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.post("", response_model=CategoryResponse, summary="Create a category")
def create_category_endpoint(data: CategoryCreate, session: Session = Depends(get_session)):
    return create_category(session=session, data=data)


@router.get("", response_model=list[CategoryResponse], summary="Get a list of categories")
def list_categories_endpoint(session: Session = Depends(get_session)):
    return list_categories(session=session)
