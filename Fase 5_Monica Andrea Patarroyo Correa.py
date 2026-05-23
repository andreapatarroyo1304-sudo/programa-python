menu = [
    ["Churrasco", "Carnes", 35000],
    ["Baby Beef", "Carnes", 38000],
    ["Costillas BBQ", "Carnes", 40000],
    ["Pasta Italiana", "Pastas", 26000],
    ["Pasta a la Boloñesa", "Pastas", 28000],
    ["Pasta Alfredo con pollo", "Pastas", 30000], 
    ["Jugo o Limonada", "Bebidas", 5000],
    ["Gaseosas", "Bebidas", 6000],
    ["Postre de la casa", "Postres", 9000],
    ["Cheesecake", "Postres", 10000]
]

def calcular_PF (categoria, precio):

  if categoria == "Pastas" and precio > 27500:
    descuento = precio * 0.15
    precio_final = precio - descuento
  else:
    precio_final = precio
  return precio_final

print ("====== Menú Restaurante ======")
for i in range(len(menu)):
    print (i+1, "-", menu[i][0], "($", menu[i][2], ")")

carrito = []
seguir_comprando = True

while seguir_comprando:
  try: 
    opcion = int(input("Seleccione un producto (1-10): "))
  except ValueError:
    print("Entrada no válida. Por favor, ingrese un número.")
    continue

  if 1 <= opcion <= len(menu):
    producto = menu[opcion - 1]
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    precio_final = calcular_PF(categoria, precio_base)
    carrito.append((nombre, categoria, precio_base, precio_final))
  else:
    print("Opción no válida. Intente de nuevo.")
    continue
  respuesta = input("¿Desea seguir comprando? (s/n): ").strip().lower()
  if respuesta != 's':
    seguir_comprando = False

print("====== Factura ====")
total = 0
for item in carrito:
  nombre, categoria, precio_base, precio_final = item
  print("Producto:", nombre)
  print("Categoría:", categoria)
  print("Precio Base:$", precio_base)
  print("Precio Final:$", precio_final)
  print()
  total += precio_final
print("TOTAL A PAGAR: $", total)