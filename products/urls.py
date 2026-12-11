from django.urls import path

from . import views


urlpatterns = [
    # localhost:8000/products/a/b/c/d
    path("", views.product_list, name ="list"),
    path("<int:pk>/", views.product_details, name ="details"),
    path("search/", views.product_search, name = "search"),
    path("api/<int:pk>/", views.product_json, name ="json"),
]
app_name = "products"
