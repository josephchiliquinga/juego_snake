import turtle
import random
import time
# Configuracion de la ventana
ventana = turtle.Screen()
ventana.title("Juego Snake")
ventana.bgcolor("black")
ventana.setup(width=600, height=600)
ventana.tracer(0)

# Cabeza de la serpiente
cabeza = turtle.Turtle()
cabeza.shape("square")
cabeza.color("green")
cabeza.penup()
cabeza.goto(0, 0)
cabeza.direction = "stop"

# Comida
comida = turtle.Turtle()
comida.shape("circle")
comida.color("red")
comida.penup()
comida.goto(0, 100)

# Cuerpo de la serpiente
cuerpo = []

# Datos para el reto matematico
numeros = (2, 3, 4, 5, 6, 7, 8, 9)
operaciones = {"+": "suma", "-": "resta", "x": "multiplicacion"}

# Puntuacion
puntos = 0
marcador = turtle.Turtle()
marcador.color("white")
marcador.penup()
marcador.hideturtle()
marcador.goto(0, 260)
marcador.write("Puntos: 0", align="center", font=("Arial", 18, "normal"))

# Funciones para cambiar la direccion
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

def mover():
    if cabeza.direction == "up":
        cabeza.sety(cabeza.ycor() + 20)
    elif cabeza.direction == "down":
        cabeza.sety(cabeza.ycor() - 20)
    elif cabeza.direction == "left":
        cabeza.setx(cabeza.xcor() - 20)
    elif cabeza.direction == "right":
        cabeza.setx(cabeza.xcor() + 20)

# Funcion para reiniciar la partida
def reiniciar():
    global puntos
    cabeza.goto(0, 0)
    cabeza.direction = "stop"
    comida.goto(0, 100)
    for segmento in cuerpo:
        segmento.goto(1000, 1000)
        segmento.hideturtle()
    cuerpo.clear()
    puntos = 0
    marcador.clear()
    marcador.write("Puntos: 0", align="center", font=("Arial", 18, "normal"))

# Funcion que hace una operacion con numeros de la tupla
def reto_matematico():
    a = random.choice(numeros)
    b = random.choice(numeros)
    simbolo = random.choice(list(operaciones))

    if simbolo == "-" and a < b:
        a, b = b, a

    if simbolo == "+":
        resultado = a + b
    elif simbolo == "-":
        resultado = a - b
    else:
        resultado = a * b

    respuesta = ventana.numinput(
        "Reto de " + operaciones[simbolo],
        "Para sobrevivir resuelve: " + str(a) + " " + simbolo + " " + str(b) + " = ?")
    ventana.listen()
    return respuesta == resultado

# Funcion para seguir jugando con los puntos acumulados
def revivir():
    cabeza.goto(0, 0)
    cabeza.direction = "stop"
    for segmento in cuerpo:
        segmento.goto(1000, 1000)
        segmento.hideturtle()
    cuerpo.clear()

# Funcion que se llama al chocar
def morir():
    if reto_matematico():
        revivir()
    else:
        reiniciar()

# Controles del teclado
ventana.listen()
ventana.onkeypress(arriba, "Up")
ventana.onkeypress(abajo, "Down")
ventana.onkeypress(izquierda, "Left")
ventana.onkeypress(derecha, "Right")

# Bucle principal del juego
jugando = True

while jugando:
    ventana.update()

    # Comprobar si la serpiente come
    if cabeza.distance(comida) < 20:
        x = random.randint(-13, 13) * 20
        y = random.randint(-13, 13) * 20
        comida.goto(x, y)

        nuevo_segmento = turtle.Turtle()
        nuevo_segmento.shape("square")
        nuevo_segmento.color("lightgreen")
        nuevo_segmento.penup()
        cuerpo.append(nuevo_segmento)

        puntos = puntos + 10
        marcador.clear()
        marcador.write("Puntos: " + str(puntos),
                       align="center", font=("Arial", 18, "normal"))

    # Mover el cuerpo desde el ultimo segmento
    for indice in range(len(cuerpo) - 1, 0, -1):
        x = cuerpo[indice - 1].xcor()
        y = cuerpo[indice - 1].ycor()
        cuerpo[indice].goto(x, y)

    if len(cuerpo) > 0:
        cuerpo[0].goto(cabeza.xcor(), cabeza.ycor())

    mover()

    # Comprobar choque con las paredes
    if (cabeza.xcor() > 290 or cabeza.xcor() < -290 or
            cabeza.ycor() > 290 or cabeza.ycor() < -290):
        morir()

    # Comprobar choque con el propio cuerpo
    for segmento in cuerpo:
        if segmento.distance(cabeza) < 10:
            morir()

    ventana.update()
    time.sleep(0.10)

# Mensaje final
mensaje = turtle.Turtle()
mensaje.color("white")
mensaje.penup()
mensaje.hideturtle()
mensaje.goto(0, 0)
mensaje.write("FIN DEL JUEGO", align="center",
              font=("Arial", 24, "bold"))

ventana.mainloop()
