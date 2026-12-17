# Agenda telefónica para un taller de melamina

## Información académica

- Universidad Estatal Amazónica (UEA).
- Asignatura: Estructura de Datos.
- Unidad I: Tipos de datos.
- Práctico Experimental 01.

## Descripción

Aplicación desarrollada en Python para registrar, visualizar, consultar y clasificar contactos de un negocio de fabricación de muebles de melamina.

## Estructuras de datos utilizadas

- Vector: almacenamiento de hasta 100 contactos.
- Matriz: clasificación de contactos por categoría y condición de favorito.
- Registro (dataclass): agrupación de los ocho datos de cada contacto.
- Programación orientada a objetos: clases Contacto y Agenda.

## Requisitos

- Python 3.
- Biblioteca NumPy.

## Instalación

Descargar el archivo main.py e instalar NumPy desde la terminal:

```bash
python -m pip install numpy
```

## Ejecución

Abrir una terminal en la carpeta donde se encuentra main.py y ejecutar:

```bash
python main.py
```

## Funcionalidades

1. Registrar contacto.
2. Visualizar contactos.
3. Consultar contacto por nombre.
4. Generar reporte de resumen.
5. Salir del programa.

## Validaciones

El programa incorpora validaciones de datos, conversiones de tipos y manejo de excepciones para controlar entradas incorrectas.

## Limitaciones

La agenda admite hasta 100 contactos. Los datos se almacenan temporalmente en memoria y se eliminan al finalizar la ejecución del programa.
