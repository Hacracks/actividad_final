Sistema de Control de Inventario y Reabastecimiento
Actividad: Fase 5 – Evaluación Final POA
Problema: 3 – Sistema de control de inventario y reabastecimiento
Curso: Fundamentos de Programación
Universidad: Universidad Nacional Abierta y a Distancia (UNAD)
Descripción
Este proyecto consiste en un programa desarrollado en Python que permite revisar las existencias de un conjunto de artículos y calcular cuántas unidades deben solicitarse para alcanzar el stock mínimo establecido.

La información de cada artículo se almacena en una matriz con los siguientes campos:
- Código del artículo.
- Nombre del artículo.
- Stock actual.
- Stock mínimo.
Funcionamiento
El programa recorre los artículos registrados y utiliza la función calcular_reabastecimiento() para determinar la cantidad que se debe solicitar:
- Si el stock actual es menor que el stock mínimo, calcula la diferencia entre ambos valores.
- Si el stock actual es igual o superior al stock mínimo, devuelve 0.
Al finalizar, muestra un informe con la cantidad que debe solicitarse para cada artículo y el total de unidades necesarias.
Requisitos
- Python 3 instalado en el equipo.
- Un editor de código o una terminal para ejecutar el programa.
No se requieren librerías externas.
Cómo ejecutar el programa
1. Descarga o clona este repositorio.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta el siguiente comando:
python problema3_inventario.py
En algunos equipos puede ser necesario utilizar:
python3 problema3_inventario.py
Datos de prueba
El programa utiliza los siguientes artículos de ejemplo:
Código	Artículo	Stock actual	Stock mínimo
A001	Teclado	5	15
A002	Mouse	20	10
A003	Monitor	3	8
A004	Memoria RAM	7	12
A005	Disco SSD	15	15


Resultado esperado
Artículo	Unidades a solicitar
Teclado	10
Mouse	0
Monitor	5
Memoria RAM	5
Disco SSD	0
Total	20


Tres artículos requieren reabastecimiento y el total de unidades a solicitar es de 20.
Estructura del proyecto
problema3-inventario/
├── problema3_inventario.py
└── README.md
Autor
Estudiante: Eduin Sanchez
Actividad: Fase 5 – Problema 3
Curso: Fundamentos de Programación – UNAD
Este proyecto fue elaborado con fines académicos como solución al Problema 3 del Anexo 4 – Banco de problemas – Fase 5.