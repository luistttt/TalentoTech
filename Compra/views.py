from django.shortcuts import render, redirect
from .models import Compra
# Create your views here.
def home(request):
    compraslistados = Compra.objects.all()
    return render(request, 'gestionCompras.html', {'compras': compraslistados})

def registrarCompra(request):
    codigo=request.POST['txtCodigo']
    nombre=request.POST['txtNombre']
    cantidad=request.POST['numCantidad']
    precio=request.POST['numPrecio']
    compra = Compra.objects.create(codigo=codigo, nombre=nombre, cantidad=cantidad, precio=precio)

    return redirect('/')

def edicionCompra(request, codigo):
    compra = Compra.objects.get(codigo=codigo)    
    return render(request, 'edicionCompra.html', {'compra': compra})
def editarCompra(request):
    codigo = request.POST['txtCodigo']
    nombre = request.POST['txtNombre']
    cantidad = request.POST['numCantidad']
    precio = request.POST['numPrecio']

    compra = Compra.objects.get(codigo=codigo)
    compra.nombre = nombre
    compra.cantidad = cantidad
    compra.precio = precio
    compra.save()

    return redirect('/')

def eliminarCompra(request, codigo):
    compra = Compra.objects.get(codigo=codigo)
    compra.delete()

    return redirect('/')