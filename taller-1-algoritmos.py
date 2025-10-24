#consumo de energia en khw

consumo = int(aporte("Ingrese el consumo de energia en kwh:"))

if consumo <= 100
    categorias : "bajo"
    precio = 450
    recomendacion = "Excelente ahorro energetico"
elif 101 <consumo <=200:
    categorias : "medio"
    precio = 500
    recomendacion: "Consumo normal"
elif 201 <= consumo <= 350:
    categorias = "alto" 
    precio= 650
    recomendacion= "Considere reducir el uso de electrodomesticos"
else:
    categorias = "critico"
    precio = 800
    recomendacion = "alerta: consumo excesivo. revise fugas o desconecte equipos"

valor_a_pagar = consumo * precio
#categoria
print("Categoria consumo:", categorias)
#valor a pagar
print("Valor a pagar:$", valor_a_pagar)
#recomendacion
print("Recomendacion:", recomendacion)