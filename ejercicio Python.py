cantidadProductos = int(input(" introdusca el numero de productos que desea registrar: "))


listaNombres = []
listaPrecios = []
print(type(cantidadProductos))
for i in range(0,cantidadProductos):
    producto = input("di el nombre del producto ")
    productoPrecio = input("di el precio del producto ")
    precioString = float(productoPrecio) 
    listaNombres.append(producto)
    listaPrecios.append(productoPrecio)
PrecioTotal = 0
for numerosLista in listaPrecios:
      PrecioTotal += float(numerosLista)

PrecioTotalStr = str(PrecioTotal)
promedio = PrecioTotal/ len(listaPrecios)
promedioStr = str(promedio)
if precioString > 0:
   for j in range (len(listaNombres)):
        print(listaNombres[j] + ": " + listaPrecios[j])

   print("el precio total de su compra es de " + PrecioTotalStr) 
   print("el precio promedio de los productos es de " + promedioStr)
else:

    print("precio no valido , porfavor volver a intentar")