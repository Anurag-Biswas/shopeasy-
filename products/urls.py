from django.urls import path
from . views import product_list


urlpatters = [
    # localhost:8000/products/a/b/c/d
    path("list", product_list, name="product_list"),
]
