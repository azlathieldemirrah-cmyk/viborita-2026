import turtle
import time
import random

posponer = 0.1

# Variables para los puntos
puntos = 0
record = 0

# Configuración de la ventana
wn = turtle.Screen()
wn.title("Juego de la Viborita - Creado con MURI")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0) # Mejora la animación

# Cabeza de la serpiente
cabeza = turtle.Turtle()
cabeza.speed(0)
cabeza.shape("square")
cabeza.color("white")
cabeza.penup()
cabeza.goto(0,0)
cabeza.direction = "stop"

# Comida de la serpiente
comida = turtle.Turtle()
comida.speed(0)
comida.shape("circle")
comida.color("purple")
comida.penup()
comida.goto(0,100)

segmentos = []

# Texto del marcador (Contador de puntos y récord)
texto = turtle.Turtle()
texto.speed(0)
texto.color("white")
texto.penup()
texto.hideturtle()
texto.goto(0, 260)
texto.write("Puntos: 0      Récord: 0", align="center", font=("Courier", 24, "normal"))

# Funciones de movimiento
def arriba():
    if cabeza.direction != "down":
        cabeza.direction = "up"

def abajo():
    if cabeza.direction != "up":
        cabeza.direction = "down"

def izquierda():
    if cabeza.direction != "right":
        cabeza.direction = "left"

def derecha():
    if cabeza.direction != "left":
        cabeza.direction = "right"

def movimiento():
    if cabeza.direction == "up":
        y = cabeza.ycor()
        cabeza.sety(y + 20)

    if cabeza.direction == "down":
        y = cabeza.ycor()
        cabeza.sety(y - 20)

    if cabeza.direction == "left":
        x = cabeza.xcor()
        cabeza.setx(x - 20)

    if cabeza.direction == "right":
        x = cabeza.xcor()
        cabeza.setx(x + 20)

# Mapeo del teclado
wn.listen()
wn.onkeypress(arriba, "Up")
wn.onkeypress(abajo, "Down")
wn.onkeypress(izquierda, "Left")
wn.onkeypress(derecha, "Right")
# Opcional: Controles con W, A, S, D
wn.onkeypress(arriba, "w")
wn.onkeypress(abajo, "s")
wn.onkeypress(izquierda, "a")
wn.onkeypress(derecha, "d")

# Bucle principal del juego
while True:
    wn.update()

    # Colisión con los bordes de la ventana
    if cabeza.xcor() > 280 or cabeza.xcor() < -280 or cabeza.ycor() > 280 or cabeza.ycor() < -280:
        time.sleep(1)
        cabeza.goto(0,0)
        cabeza.direction = "stop"

        # Esconder los segmentos muertos
        for segmento in segmentos:
            segmento.goto(1000, 1000)
        segmentos.clear() # Limpiar la lista de segmentos
        
        # Reiniciar contador de puntos
        puntos = 0
        texto.clear()
        texto.write(f"Puntos: {puntos}      Récord: {record}", align="center", font=("Courier", 24, "normal"))

    # Colisión con la comida
    if cabeza.distance(comida) < 20:
        # Generar un número entero aleatorio para la nueva posición X y Y
        x = random.randint(-280, 280) 
        y = random.randint(-280, 280) 
        comida.goto(x,y)

        # Añadir un nuevo segmento al cuerpo
        nuevo_segmento = turtle.Turtle()
        nuevo_segmento.speed(0)
        nuevo_segmento.shape("square")
        nuevo_segmento.color("white")
        nuevo_segmento.penup()
        segmentos.append(nuevo_segmento)

        # Aumentar los puntos
        puntos += 10

        # Actualizar el récord si se superó
        if puntos > record:
            record = puntos

        texto.clear()
        texto.write(f"Puntos: {puntos}      Récord: {record}", align="center", font=("Courier", 24, "normal"))

    # Mover el cuerpo de la serpiente
    total_seg = len(segmentos)
    for index in range(total_seg - 1, 0, -1):
        x = segmentos[index - 1].xcor()
        y = segmentos[index - 1].ycor()
        segmentos[index].goto(x, y)

    # Mover el segmento 0 a donde está la cabeza
    if total_seg > 0:
        x = cabeza.xcor()
        y = cabeza.ycor()
        segmentos[0].goto(x,y)

    movimiento()

    # Colisión con su propio cuerpo
    for segmento in segmentos:
        if segmento.distance(cabeza) < 20:
            time.sleep(1)
            cabeza.goto(0,0)
            cabeza.direction = "stop"
            
            # Esconder los segmentos
            for seg in segmentos:
                seg.goto(1000, 1000)
            segmentos.clear()

            # Reiniciar contador
            puntos = 0
            texto.clear()
            texto.write(f"Puntos: {puntos}      Récord: {record}", align="center", font=("Courier", 24, "normal"))

    time.sleep(posponer)