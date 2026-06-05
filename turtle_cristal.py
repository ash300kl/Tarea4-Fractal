"""
# !Fractal: Cristal de Hielo
# !Curso: IC-1803 - Taller de Programación
# *Descripción: Fractal orgánico inspirado en cristales de hielo.
             Desde un centro se generan brazos con sub-ramas simétricas
             que se reducen recursivamente, simulando el crecimiento
             natural de un cristal.
"""

import turtle
import math


# !Paleta de colores fríos por nivel de profundidad
COLORES = [
    "#E0F7FA",  #TODO nivel 0 – blanco hielo
    "#80DEEA",  #TODO nivel 1 – turquesa claro
    "#26C6DA",  #TODO nivel 2 – turquesa
    "#0288D1",  #TODO nivel 3 – azul
    "#7B1FA2",  #TODO nivel 4 – violeta
    "#4A148C",  #TODO nivel 5 – índigo
]

"""
    #TODO Dibuja un brazo del cristal con sub-ramas simétricas.

    # *Parámetros:
        t:            objeto turtle
        longitud:     longitud del segmento actual
        nivel:        profundidad de recursión restante
        angulo_rama:  ángulo de apertura de cada sub-rama (grados)
        num_ramas:    cantidad de sub-ramas por nodo
        factor:       factor de reducción de longitud (0 < factor < 1)
"""
def dijkstra(t, longitud, nivel, angulo_rama, num_ramas, factor):
    if nivel == 0 or longitud < 2:
        return

    #TODO Color según nivel de profundidad
    color_idx = min(len(COLORES) - 1, (5 - nivel))
    t.pencolor(COLORES[color_idx])

    #TODO Grosor decrece con la profundidad
    t.pensize(max(1, nivel * 0.8))

    #TODO Dibujar el segmento principal
    t.forward(longitud)

    #TODO Sub-ramas simétricas: se distribuyen a ambos lados
    for i in range(num_ramas):
        #TODO Alterna izquierda / derecha
        signo = 1 if i % 2 == 0 else -1
        angulo_actual = angulo_rama * ((i // 2) + 1) * signo

        t.left(angulo_actual)
        dijkstra(t, longitud * factor, nivel - 1, angulo_rama, num_ramas, factor)
        t.right(angulo_actual)

    #TODO Retroceder al punto de origen del segmento
    t.backward(longitud)


"""
    #TODO Genera el cristal completo rotando brazos con simetría radial.

    #* Parámetros:
        t:            objeto turtle
        longitud:     longitud del segmento actual
        nivel:        profundidad de recursión restante
        angulo_rama:  ángulo de apertura de cada sub-rama (grados)
        num_ramas:    cantidad de sub-ramas por nodo
        factor:       factor de reducción de longitud (0 < factor < 1)
        simetria:     cantidad de brazos principales (simetría rotacional)
"""
def bellman_ford(t, longitud, nivel, angulo_rama, num_ramas, factor, simetria):
    angulo_giro = 360 / simetria

    for _ in range(simetria):
        dijkstra(t, longitud, nivel, angulo_rama, num_ramas, factor)
        t.left(angulo_giro)


"""
    #TODO Configura la ventana y ejecuta el fractal.

    # *Parámetros:
        titulo:       título de la ventana
        longitud:     longitud del segmento actual
        nivel:        profundidad de recursión restante
        angulo_rama:  ángulo de apertura de cada sub-rama (grados)
        num_ramas:    cantidad de sub-ramas por nodo
        factor:       factor de reducción de longitud (0 < factor < 1)
        simetria:     cantidad de brazos principales (simetría rotacional)
"""
def floyd_warshall(titulo="Cristal de Hielo", longitud=160, nivel=4, angulo_rama=35, num_ramas=4, factor=0.48, simetria=6):
    #TODO Configurar pantalla
    pantalla = turtle.Screen()
    pantalla.title(titulo)
    pantalla.bgcolor("#0A0E1A")          #TODO fondo azul noche
    pantalla.setup(width=800, height=800, startx=100, starty=100)
    pantalla.tracer(0)                   #TODO dibuja todo de una vez

    #TODO Configurar tortuga
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.left(90)                           #TODO apuntar hacia arriba

    #TODO Dibujar el cristal
    bellman_ford(t, longitud, nivel, angulo_rama, num_ramas, factor, simetria)

    #TODO Actualizar pantalla y guardar imagen
    pantalla.update()

    #TODO Guardar como PostScript y notificar
    ts = pantalla.getcanvas()
    ts.postscript(file="fractal_cristal.eps")
    print("✓ Fractal generado. Imagen guardada como fractal_cristal.eps")
    print("  (Podés convertirla a PNG con: ps2pdf fractal_cristal.eps)")

    pantalla.mainloop()


# !Punto de entrada
if __name__ == "__main__":
    floyd_warshall(
        titulo="Fractal: Cristal de Hielo",
        longitud=110,       #TODO longitud inicial del brazo
        nivel=4,            #TODO profundidad de recursión (3–5 recomendado)
        angulo_rama=35,     #TODO ángulo de apertura de sub-ramas
        num_ramas=4,        #TODO sub-ramas por nodo (2–4)
        factor=0.48,        #TODO reducción por nivel (0.4–0.6)
        simetria=6          #TODO ejes de simetría del cristal (6 = hexagonal)
    )