from ninja import Router
from typing import List
from .models import Product, CartItem, Order, OrderItem
from .schema import (
    ProductSchema,
    ProductCreateSchema,
    CartSchema,
    OrderSchema
)

router = Router()


@router.get("/products", response=List[ProductSchema])
def get_products(request):
    return Product.objects.all()


@router.post("/products")
def create_product(request, payload: ProductCreateSchema):

    product = Product.objects.create(
        name=payload.name,
        description=payload.description,
        price=payload.price,
        stock=payload.stock
    )

    return {"success": True, "id": product.id}


@router.put("/products/{product_id}")
def update_product(request, product_id: int, payload: ProductCreateSchema):

    product = Product.objects.get(id=product_id)

    product.name = payload.name
    product.description = payload.description
    product.price = payload.price
    product.stock = payload.stock

    product.save()

    return {"success": True}


@router.delete("/products/{product_id}")
def delete_product(request, product_id: int):

    product = Product.objects.get(id=product_id)
    product.delete()

    return {"success": True}


@router.post("/cart/add")
def add_to_cart(request, payload: CartSchema):

    cart_item, created = CartItem.objects.get_or_create(
        user=request.user,
        product_id=payload.product_id
    )

    if not created:
        cart_item.quantity += payload.quantity
    else:
        cart_item.quantity = payload.quantity

    cart_item.save()

    return {"success": True}


@router.delete("/cart/remove/{product_id}")
def remove_from_cart(request, product_id: int):

    CartItem.objects.filter(
        user=request.user,
        product_id=product_id
    ).delete()

    return {"success": True}


@router.get("/cart")
def view_cart(request):

    items = CartItem.objects.filter(user=request.user)

    data = []

    for item in items:
        data.append({
            "product": item.product.name,
            "quantity": item.quantity,
            "price": item.product.price
        })

    return data


@router.post("/orders/create")
def create_order(request):

    cart_items = CartItem.objects.filter(user=request.user)

    if not cart_items.exists():
        return {"error": "Cart is empty"}

    order = Order.objects.create(user=request.user)

    for item in cart_items:

        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity
        )

    cart_items.delete()

    return {
        "success": True,
        "order_id": order.id
    }


@router.get("/orders", response=List[OrderSchema])
def get_orders(request):

    return Order.objects.filter(user=request.user)


@router.put("/orders/{order_id}/status")
def update_order_status(
    request,
    order_id: int,
    status: str
):

    order = Order.objects.get(id=order_id)

    order.status = status
    order.save()

    return {"success": True}