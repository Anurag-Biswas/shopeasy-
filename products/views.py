from django.shortcuts import render, redirect
from django.http.response import JsonResponse
from django.http.request import HttpRequest
from django.views.decorators.http import require_http_methods

temp_data = [
    {"id": 1, "name": "Pen", "price": 23.45, "stock": 34},
    {"id": 2, "name": "Pencil", "price": 2, "stock": 4},
    {"id": 3, "name": "Bottle", "price": 235, "stock": 3},
    {"id": 4, "name": "Cards", "price": 34, "stock": 65},
    {"id": 5, "name": "Paper", "price": 56, "stock": 76},
    {"id": 6, "name": "Foil", "price": 67, "stock": 21},
    {"id": 7, "name": "Tape", "price": 45, "stock": 0},
    {"id": 8, "name": "Erasers", "price": 23, "stock": 27},
    {"id": 9, "name": "Ruler", "price": 2.45, "stock": 60},
]

@require_http_methods(["GET", "POST"])
def product_list(request: HttpRequest):
    if request.POST:
        # TODO : add a temp data to the temp_data list
        # but this data should be coming from POST JSON body.
         return
    
    data = temp_data[:]
    max_price = request.GET.get("max_price")
   

    if max_price:
         for  pr in temp_data:
              if int(pr["price"]) > float(max_price):
                   data.remove(pr)
    
    return render(
        request,
        "products/product_list.html",
        {"products": data},
    )

def product_details(request, pk):
    data = {}

    for i in temp_data:
        if i["id"] == pk:
            data = i
            break

    
    return render(
        request,
        "products/product_details.html",
        {"data": data}
    )

def product_json(request, pk:int):
    data = {}

    for i in temp_data:
        if i["id"] == pk:
            data = i
            break

    if not data:
            return JsonResponse(
                {
                    "error": f"Product with ID: '{pk}' does not exist.",
                    "status_code": 404,
                }
            )
    

    return JsonResponse({
        "id": data["id"],
        "name": data["name"],
        "price": data["price"],
        "stock": data["stock"],
    })

def search_product(request):
     search_name = request.GET.get("q")
     data = {}
     for t in temp_data:
          if t["name"] == search_name:
               data = t
               break


    return render(
         request,
         "products/product_details.html",
         {"data": data}
    )