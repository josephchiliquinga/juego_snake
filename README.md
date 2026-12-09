# Proyecto Snake

## Nombre del proyecto
Juego de la Serpiente (Snake) en Python.

Proyecto Integrador: El impacto de las nuevas tecnologias en la sociedad. Desarrollo y proyeccion de soluciones informaticas.

## Integrantes
- Joseph Chiliquinga

## Asignatura y fecha
- Asignatura: Logica de Programacion (UIDE)
- Fecha: 8 de diciembre de 2026

## Objetivo del sistema
Desarrollar un Juego de la Serpiente funcional en Python que integre los contenidos de las cuatro unidades de Logica de Programacion (variables, diagramas de flujo, condicionales, bucles, listas y funciones) y permita reflexionar sobre el impacto de la tecnologia en el aprendizaje.

## Descripcion
Juego clasico Snake desarrollado en Python con la biblioteca turtle. La serpiente avanza por la pantalla, come la comida para crecer y sumar puntos, y la partida termina si choca con una pared o con su propio cuerpo.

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

## Funcionalidades
- Movimiento de la serpiente.
- Aparicion de comida.
- Crecimiento de la serpiente.
- Sistema de puntuacion.
- Deteccion de colisiones con paredes y cuerpo.
- Reinicio de la partida.

## Estructura
- `main.py`: codigo principal del juego.
- `Diagramas Snake/`: diagramas de flujo en RAPTOR (`1Inicio Snake.rap`, `2Movimiento Serpiente.rap`, `3Colisiones Snake.rap`, `4Puntuacion Snake.rap`) y diagramas de casos de uso (`casos_de_uso.png`), de flujo (`diagrama_de_flujo.png`) y de arquitectura (`arquitectura_mvc.png`).

## Estructuras de programacion usadas
- Variables: puntaje y direccion.
- Condicionales (`if`, `elif`): teclas, comida y choques.
- Bucle `while`: repite el movimiento y la revision del juego.
- Lista y `for`: cuerpo de la serpiente.
- Funciones: `mover()` y `reiniciar()`.

Proyecto academico introductorio de logica de programacion.
