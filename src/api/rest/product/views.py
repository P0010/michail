from fastapi import APIRouter, Depends
from pydantic import BaseModel

from api.rest.product.decorators import handle_product_errors
from api.rest.user.decarators import check_permissions_decorator
from core.permissions import Permissions
from core.product.services import product_service
from dependencies import get_current_user


products_router = APIRouter(prefix="/products", tags=["products"])


class Product(BaseModel):
    id: int
    name: str
    price: float


@products_router.post("")
@check_permissions_decorator([Permissions.ADD_PRODUCT.value])
@handle_product_errors
async def create_product(
    product: Product,
    current_user=Depends(get_current_user),
):
    product_service.add(product)
    return {
        "result": f"Product {product.name} was added successfully by {current_user.email}"
    }


@products_router.get("/{product_id}")
@check_permissions_decorator([Permissions.VIEW_PRODUCT.value])
@handle_product_errors
async def get_product(
    product_id: int,
    current_user=Depends(get_current_user),
):
    return product_service.get(product_id)


@products_router.put("/{product_id}")
@check_permissions_decorator([Permissions.UPDATE_PRODUCT.value])
@handle_product_errors
async def update_product(
    product: Product,
    current_user=Depends(get_current_user),
):
    product_service.update(product)
    return {"result": f"Product {product.name} was updated by {current_user.email}"}


@products_router.delete("/{product_id}")
@check_permissions_decorator([Permissions.DELETE_PRODUCT.value])
@handle_product_errors
async def delete_product(
    product_id: int,
    current_user=Depends(get_current_user),
):
    product_service.delete(product_id)
    return {"result": f"Product {product_id} was remeved by {current_user.email}"}
