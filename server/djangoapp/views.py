from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth import login, authenticate, logout
from django.views.decorators.csrf import csrf_exempt
import json
from .models import CarMake, CarModel


@csrf_exempt
def login_user(request):
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)


def logout_request(request):
    logout(request)
    data = {"userName": ""}
    return JsonResponse(data)


def get_cars(request):
    count = CarMake.objects.filter().count()
    if count == 0:
        CarMake.objects.create(name="Toyota", description="Reliable cars")
        CarMake.objects.create(name="Ford", description="American cars")
        CarMake.objects.create(name="BMW", description="Luxury cars")
        toyota = CarMake.objects.get(name="Toyota")
        ford = CarMake.objects.get(name="Ford")
        bmw = CarMake.objects.get(name="BMW")
        CarModel.objects.create(car_make=toyota, name="Camry", type="SEDAN", year=2022)
        CarModel.objects.create(car_make=ford, name="Explorer", type="SUV", year=2023)
        CarModel.objects.create(car_make=bmw, name="X5", type="SUV", year=2023)
    car_models = CarModel.objects.select_related('car_make')
    cars = [
        {"CarModel": car_model.name, "CarMake": car_model.car_make.name}
        for car_model in car_models
    ]
    return JsonResponse({"CarModels": cars})
