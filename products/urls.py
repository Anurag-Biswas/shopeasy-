from django.urls import path

from . import views


urlpatterns = [
    # localhost:8000/products/a/b/c/d
    path("", views.product_list, name ="list"),
    path("<int:pk>/", views.product_details, name ="details"),
    path("search/", views.search_product, name ="seach"),
    path("api/<int:pk>/", views.product_json, name ="json"),
]
app_name = "products"
