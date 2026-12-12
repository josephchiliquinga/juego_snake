# Videojuegos como herramienta de aprendizaje: Juego Snake en Python

## Nombre del proyecto
Juego de la Serpiente (Snake) en Python.

Proyecto Integrador: El impacto de las nuevas tecnologías en la sociedad y el desarrollo de soluciones informáticas.

**Problemática que aborda:** el uso limitado de estrategias tecnológicas e interactivas para facilitar el aprendizaje. El proyecto propone aprovechar los videojuegos como una herramienta educativa, mediante un juego que combina entretenimiento y retos matemáticos.

## Integrantes
- Joseph Chiliquinga

## Asignatura y fecha
- Asignatura: Logica de Programacion (UIDE)
- Fecha: 8 de diciembre de 2026

## Objetivo del sistema
Desarrollar un Juego de la Serpiente funcional en Python que integre los contenidos de las cuatro unidades de Lógica de Programación (variables, diagramas de flujo, condicionales, bucles, listas, tuplas, diccionarios y funciones). El proyecto busca demostrar cómo los videojuegos pueden utilizarse como herramientas de aprendizaje. Para ello, incorpora retos de matemáticas básicas: cuando la serpiente choca, el jugador debe resolver una operación para sobrevivir.

## Descripcion
Juego clasico Snake desarrollado en Python con la biblioteca turtle. La serpiente avanza por la pantalla, come la comida para crecer y sumar puntos, y al chocar con una pared o con su propio cuerpo aparece un reto matematico (una suma, resta o multiplicacion con numeros de una tupla). Si el jugador responde bien, sobrevive y sigue con sus puntos; si falla, la partida se reinicia.

## Requisitos
- Python 3 instalado.
- No requiere instalar bibliotecas adicionales.

## Como ejecutar
1. Descarga o clona este repositorio.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta: `python main.py`

## Controles
- Flecha arriba: mover hacia arriba.
- Flecha abajo: mover hacia abajo.
- Flecha izquierda: mover hacia la izquierda.
- Flecha derecha: mover hacia la derecha.
- Al aparecer el reto matematico: escribir la respuesta en la ventana y presionar OK.

## Funcionalidades
- Movimiento de la serpiente.
- Aparicion de comida.
- Crecimiento de la serpiente.
- Sistema de puntuacion.
- Deteccion de colisiones con paredes y cuerpo.
- Reto matematico al chocar (suma, resta y multiplicacion).
- Supervivencia al responder bien, conservando los puntos.
- Reinicio de la partida al responder mal.

## Estructura
- `main.py`: código principal del juego.
- `Diagramas Snake/`: diagramas de flujo en RAPTOR (`1Inicio Snake.rap`, `2Movimiento Serpiente.rap`, `3Colisiones Snake.rap`, `4Puntuacion Snake.rap`) y diagramas de casos de uso (`casos_de_uso.png`), de flujo (`diagrama_de_flujo.png`) y de arquitectura (`arquitectura_mvc.png`).
- `Anexos/`: documentos complementarios del Proyecto Integrador:
  - `Presentación Proyecto Integrador.pptx`: presentación del proyecto.
  - `Proyecto Integrador Joseph Chiliquinga.pdf`: documento del Proyecto Integrador.

## Estructuras de programacion usadas
- Variables: puntaje y direccion.
- Condicionales (`if`, `elif`): teclas, comida y choques.
- Bucle `while`: repite el movimiento y la revision del juego.
- Lista y `for`: cuerpo de la serpiente.
- Tupla: `numeros`, los numeros que se usan en las operaciones del reto.
- Diccionario: `operaciones`, que relaciona cada simbolo (+, -, x) con su nombre.
- Funciones: `mover()`, `reiniciar()`, `reto_matematico()`, `revivir()` y `morir()`.

Proyecto academico introductorio de logica de programacion.
