from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('registrarCompra/', views.registrarCompra),
    path('edicionCompra/<codigo>', views.edicionCompra),
    path('editarCompra/', views.editarCompra), 
    path('eliminarCompra/<codigo>', views.eliminarCompra)

] 

