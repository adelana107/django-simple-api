from django.urls import path
from . import views

urlpatterns = [
    path('', views.getData),
    path('api/create/', views.addItem)
]

