from django.urls import path
from . import views

urlpatterns = [
    path("", views.orders_search, name="orders_search"),
    path("add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("create/<int:product_id>/", views.create_order, name="create_order"),
    path("success/<int:order_id>/", views.order_success, name="order_success"),

]
