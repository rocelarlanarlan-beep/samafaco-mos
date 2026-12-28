from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db
from app.security import get_current_user, require_roles

router = APIRouter(prefix="/api/v1/products", tags=["Products"])


@router.post("", response_model=schemas.ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(
    data: schemas.ProductCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_roles("admin")),
):
    if db.scalar(select(models.Product).where(models.Product.id == data.id)):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Product ID already exists.")
    item = models.Product(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.get("", response_model=list[schemas.ProductResponse])
def list_products(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    category: str | None = Query(default=None),
    active: bool | None = Query(default=None),
    search: str | None = Query(default=None, min_length=1),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    stmt = select(models.Product)
    if category:
        stmt = stmt.where(models.Product.category.ilike(category))
    if active is not None:
        stmt = stmt.where(models.Product.active == active)
    if search:
        pattern = f"%{search}%"
        stmt = stmt.where(
            or_(
                models.Product.name.ilike(pattern),
                models.Product.description.ilike(pattern),
                models.Product.category.ilike(pattern),
            )
        )
    return list(db.scalars(stmt.order_by(models.Product.name).offset(skip).limit(limit)).all())


@router.get("/{product_id}", response_model=schemas.ProductResponse)
def get_product(
    product_id: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    item = db.scalar(select(models.Product).where(models.Product.id == product_id))
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found.")
    return item


@router.put("/{product_id}", response_model=schemas.ProductResponse)
def replace_product(
    product_id: str,
    data: schemas.ProductReplace,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_roles("admin")),
):
    item = db.scalar(select(models.Product).where(models.Product.id == product_id))
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found.")
    for field, value in data.model_dump().items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


@router.patch("/{product_id}", response_model=schemas.ProductResponse)
def update_product(
    product_id: str,
    data: schemas.ProductUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_roles("admin")),
):
    item = db.scalar(select(models.Product).where(models.Product.id == product_id))
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found.")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(
    product_id: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(require_roles("admin")),
):
    item = db.scalar(select(models.Product).where(models.Product.id == product_id))
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found.")
    db.delete(item)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
