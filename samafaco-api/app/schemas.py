from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserRegister(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=100)


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: str
    is_active: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ProductBase(BaseModel):
    id: str = Field(min_length=2, max_length=100, examples=["well-milled-rice-kg"])
    name: str = Field(min_length=2, max_length=150, examples=["Well-milled Rice"])
    category: str = Field(min_length=2, max_length=80, examples=["Grains"])
    description: str = Field(min_length=2, examples=["Clean, aromatic, everyday table rice."])
    price: Decimal = Field(ge=0, examples=[80.00])
    unit: str = Field(default="kg", max_length=20, examples=["kg"])
    stock: Decimal = Field(default=Decimal("0.000"), ge=0, examples=[100.000])
    low_stock_threshold: Decimal = Field(default=Decimal("0.000"), ge=0, examples=[20.000])
    image: str = Field(min_length=1, examples=["../../image/rice.png"])
    active: bool = True


class ProductCreate(ProductBase):
    pass


class ProductReplace(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    category: str = Field(min_length=2, max_length=80)
    description: str = Field(min_length=2)
    price: Decimal = Field(ge=0)
    unit: str = Field(default="kg", max_length=20)
    stock: Decimal = Field(default=Decimal("0.000"), ge=0)
    low_stock_threshold: Decimal = Field(default=Decimal("0.000"), ge=0)
    image: str = Field(min_length=1)
    active: bool = True


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=150)
    category: str | None = Field(default=None, min_length=2, max_length=80)
    description: str | None = Field(default=None, min_length=2)
    price: Decimal | None = Field(default=None, ge=0)
    unit: str | None = Field(default=None, max_length=20)
    stock: Decimal | None = Field(default=None, ge=0)
    low_stock_threshold: Decimal | None = Field(default=None, ge=0)
    image: str | None = Field(default=None, min_length=1)
    active: bool | None = None


class ProductResponse(ProductBase):
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class AnnouncementResponse(BaseModel):
    id: str
    title: str
    message: str
    status: str
    published_at: datetime
    model_config = ConfigDict(from_attributes=True)


class StoreSettingResponse(BaseModel):
    id: int
    admin_name: str
    admin_email: str
    admin_phone: str
    delivery_fee: Decimal
    tax_rate: Decimal
    gcash_account_name: str
    gcash_number: str
    email_notifications: bool
    low_stock_alerts: bool
    model_config = ConfigDict(from_attributes=True)


class OrderItemResponse(BaseModel):
    id: int
    product_id: str | None
    product_name: str
    unit: str
    quantity: Decimal
    unit_price: Decimal
    line_total: Decimal
    model_config = ConfigDict(from_attributes=True)


class OrderResponse(BaseModel):
    id: int
    order_number: str
    user_id: int
    customer_name: str
    customer_email: str
    delivery_address: str
    payment_method: str
    subtotal: Decimal
    delivery_fee: Decimal
    tax: Decimal
    total: Decimal
    status: str
    payment_status: str
    rider_name: str | None
    created_at: datetime
    items: list[OrderItemResponse] = []
    model_config = ConfigDict(from_attributes=True)
