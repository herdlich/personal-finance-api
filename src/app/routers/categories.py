from fastapi import Depends, APIRouter
from sqlalchemy.orm import Session

from src.app.service import (
    create_category,
    list_categories,
)

from src.app.database import get_session

from src.app.schemas import CategoryCreate, CategoryResponse

router = APIRouter(prefix="/categories")


@router.post("", response_model=CategoryResponse)
def create_category_endpoint(data: CategoryCreate, session: Session = Depends(get_session)):
    return create_category(session=session, data=data)


@router.get("", response_model=list[CategoryResponse])
def list_categories_endpoint(session: Session = Depends(get_session)):
    return list_categories(session=session)
