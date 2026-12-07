from django.urls import path

from . import views


urlpatterns = [
    # localhost:8000/products/a/b/c/d
    path("", views.product_list, name="product_list"),
    path("<int:pk>/", views.product_details, name ="product_details"),
]
