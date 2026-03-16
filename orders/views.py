from django.http import HttpRequest
from django.shortcuts import render, redirect, get_object_or_404
from django.shortcuts import redirect
from .models import Order, OrderItem
from products.models import Products
from .forms import OrderForm



def orders(request):
    return render(request, "orders_search.html")

def add_to_cart(request, product_id):

    product = Products.objects.get(id=product_id)

    # vaqtinchalik order yaratamiz
    order = Order.objects.create(
        customer_name="Temp user",
        customer_email="temp@mail.com",
        phone="000000",
        delivery_address="temp",
        total_price=product.price,
        status="pending"
    )

    OrderItem.objects.create(
        order=order,
        product=product,
        quantity=1,
        price=product.price,
        subtotal=product.price
    )

    return redirect("/products/")


def create_order(request, product_id):

    product = get_object_or_404(Products, id=product_id)

    if request.method == "POST":
        form = OrderForm(request.POST)

        if form.is_valid():

            order = form.save(commit=False)
            order.total_price = product.price
            order.status = "pending"
            order.save()

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=1,
                price=product.price,
                subtotal=product.price
            )

            return redirect("order_success", order_id=order.id)

    else:
        form = OrderForm()

    return render(request, "orders_form.html", {
        "form": form,
        "product": product
    })



def order_success(request, order_id):

    order = Order.objects.get(id=order_id)

    return render(request, "orders_success.html", {
        "order": order
    })



def orders_search(request):

    if request.method == "POST":

        name = request.POST.get("name")
        phone = request.POST.get("phone")

        orders = Order.objects.filter(
            customer_name=name,
            phone=phone
        )

        if orders.exists():

            return render(request, "orders_list.html", {
                "orders": orders
            })

        else:

            return render(request, "orders_search.html", {
                "error": "Buyurtma topilmadi"
            })

    return render(request, "orders_search.html")