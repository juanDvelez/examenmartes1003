# ⚡ Sistema de Gestión de Usuarios y Consumo Energético

Prototipo en **Python Básico** para una empresa de servicios públicos.  
Gestiona usuarios, consumo energético y acceso mediante login con intentos limitados.

---

## 📋 Descripción

Este programa simula un sistema real de gestión energética con:

- Registro e inicio de sesión con bloqueo por intentos fallidos
- Lista de 10 usuarios del servicio con consumo mensual en KWH
- Menú interactivo para consultar, ordenar, buscar y modificar usuarios

Todo desarrollado con **Python básico**: sin clases ni POO, solo funciones, listas, diccionarios, ciclos y condicionales.

---

## 🗂️ Estructura del proyecto

```
📁 repositorio/
├── gestion_energia.py   # Código fuente principal
├── diagrama_flujo.html  # Diagrama de flujo visual
└── LEAME.md             # Este archivo
```

---

## 🔁 Diagrama de flujo

```
          ┌─────────┐
          │  INICIO │
          └────┬────┘
               │
    ┌──────────▼──────────────┐
    │  crear_usuarios_servicio│  ← Genera lista de 10 usuarios con consumos
    └──────────┬──────────────┘
               │
    ┌──────────▼──────────────┐
    │   registrar_usuario()   │  ← Ingresa correo y contraseña
    └──────────┬──────────────┘
               │
         ┌─────▼──────┐
         │ ¿Registrar  │
         │ otro usuario│
         └──┬──────┬──┘
           Sí      No
           │        │
     (loop)↑   ┌────▼────────────────┐
               │       login()        │
               │  Pide correo y clave │
               └────────┬────────────┘
                        │
               ┌────────▼────────┐
               │ ¿Credenciales   │
               │  correctas?     │
               └──┬──────────┬──┘
                 Sí           No
                  │            │
                  │    ┌───────▼──────────┐
                  │    │  intentos < 3?   │
                  │    └──┬───────────┬───┘
                  │      Sí           No
                  │       │            │
                  │  (vuelve      🔒 Bloqueado
                  │  a pedir)        FIN
                  │
     ┌────────────▼──────────────────┐
     │    ✔ "Login exitoso"          │
     └────────────┬──────────────────┘
                  │
     ┌────────────▼──────────────────┐
     │        menu_principal()       │
     │      Muestra opciones 1-5     │
     └──┬────┬────┬────┬─────────┬──┘
        1    2    3    4          5
        │    │    │    │          │
        │    │    │    │       "Salir"
  mostrar  ordenar  buscar  cambiar     │
  usuarios consumo  doc.   estado     FIN
        │    │    │    │
        └────┴────┴────┘
               │
        (vuelve al menú)
```

---

## ⚙️ Funciones principales

| Función | Descripción |
|---|---|
| `registrar_usuario()` | Guarda correo y contraseña en la lista de usuarios |
| `login()` | Valida credenciales, máximo 3 intentos |
| `generar_consumos(estrato)` | Crea lista de 30 valores KWH según el estrato |
| `crear_usuarios_servicio()` | Retorna lista de 10 usuarios del servicio |
| `mostrar_usuarios()` | Muestra todos los usuarios con su consumo total |
| `ordenar_por_consumo()` | Ordena de menor a mayor usando Bubble Sort |
| `buscar_por_documento()` | Búsqueda lineal por número de documento |
| `cambiar_estado()` | Cambia el estado entre `ACTIVO` y `SUSPENDIDO` |
| `menu_principal()` | Ciclo con las 5 opciones del menú |

---

## 🧱 Restricciones del proyecto

- ✅ Sin clases ni programación orientada a objetos (POO)
- ✅ Solo funciones (`def`), listas, diccionarios, condicionales y ciclos
- ✅ Métodos de lista: `append`, `insert`, `remove`, `pop`, `sort`
- ✅ Código comentado y claro para estudiantes de nivel básico

---

## 🚀 Cómo ejecutar

1. Asegúrate de tener **Python 3** instalado:
   ```bash
   python --version
   ```

2. Clona el repositorio:
   ```bash
   git clone https://github.com/tu-usuario/tu-repositorio.git
   cd tu-repositorio
   ```

3. Ejecuta el programa:
   ```bash
   python gestion_energia.py
   ```

4. Sigue las instrucciones en pantalla:
   - Registra un usuario (correo + contraseña)
   - Inicia sesión
   - Usa el menú para gestionar los usuarios del servicio

---

## 💡 Prompt utilizado para generar este proyecto

```
Actúa como un profesor de programación y genera una solución en Python BASICO
(sin programación orientada a objetos).

Restricciones:
- NO usar clases
- NO usar POO
- Usar únicamente:
  - funciones (def)
  - listas
  - diccionarios
  - condicionales
  - ciclos
  - métodos de listas (append, insert, remove, pop, sort)

Problema:
Una empresa de servicios públicos necesita un prototipo en Python para gestionar
usuarios y consumo energético.

El programa debe incluir:

1. SISTEMA DE REGISTRO Y LOGIN
- Permitir registrar un usuario con: correo y password
- Guardar los usuarios en una lista de diccionarios
- Permitir iniciar sesión con máximo 3 intentos
- Mostrar: "Credenciales incorrectas. Intentos restantes: X"
- Si el login es correcto mostrar: "Login exitoso"
- Si se superan los 3 intentos: "Cuenta bloqueada temporalmente" y terminar

2. LISTA DE USUARIOS DEL SERVICIO
Crear una lista llamada usuarios_servicio con mínimo 10 diccionarios.
Cada diccionario debe tener:
  - id (int)
  - nombre (string)
  - documento (int)
  - estrato (1 a 6)
  - consumoEnergetico (lista de 30 números en KWH)
  - estado ("ACTIVO" o "SUSPENDIDO")

3. MENÚ PRINCIPAL (después del login)
  1. Mostrar usuarios
  2. Ordenar usuarios por consumo energético total de menor a mayor
  3. Buscar usuario por documento
  4. Cambiar estado del usuario
  5. Salir

4. ORGANIZACIÓN
El programa debe usar funciones como:
  registrar_usuario(), login(), crear_usuarios_servicio(),
  mostrar_usuarios(), ordenar_por_consumo(), menu_principal()

5. GENERAR CONSUMOS
Cada usuario debe tener una lista de 30 números de consumo mensual en KWH.

6. EL CÓDIGO DEBE:
- Estar comentado
- Ser claro para estudiantes que están aprendiendo Python básico
```

---

## 👨‍💻 Tecnologías

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Nivel](https://img.shields.io/badge/Nivel-Básico-green)
![POO](https://img.shields.io/badge/POO-No-red)

---

## 📄 Licencia

Proyecto educativo de libre uso para estudiantes de programación básica.
