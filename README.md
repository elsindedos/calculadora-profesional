# 🧮 Calculadora Profesional

Una calculadora de escritorio interactiva con interfaz gráfica moderna, desarrollada en Python con PyQt6.

## 📋 Características

- ✅ **Interfaz moderna y profesional** con tema oscuro
- ✅ **Soporte completo de teclado** (sin necesidad de mouse)
- ✅ **Pad numérico compatible** 
- ✅ **Operaciones básicas**: Suma, Resta, Multiplicación, División
- ✅ **Raíz cuadrada** (√)
- ✅ **Funciones extras**: Borrar (C), Retroceso (⌫)
- ✅ **Validación de errores** (división por cero, etc.)

## 🚀 Cómo usar

### Requisitos
- Python 3.8 o superior
- PyQt6 (`pip install PyQt6`)

### ⚡ Forma más Simple - Doble Clic

1. **Copia el archivo `Calculadora.bat` a tu escritorio**
2. **Haz doble clic** en `Calculadora.bat`
3. ¡Listo!

O simplemente:

```bash
python calculadora.py
```

## ⌨️ Atajos de Teclado (Sin Mouse)

| Acción | Teclas |
|--------|--------|
| **Números** | `0-9` (cualquier teclado o pad numérico) |
| **Suma** | `+` |
| **Resta** | `-` (guión o menos) |
| **Multiplicación** | `*` o `×` o `x` |
| **División** | `/` o `÷` |
| **Resultado** | `Enter` o `=` |
| **Punto decimal** | `.` o `,` |
| **Borrar todo** | `Esc` o `C` |
| **Retroceso (⌫)** | `Backspace` |
| **Raíz cuadrada** | `R` |

### Ejemplos de Operaciones por Teclado

```
5 + 3 Enter        → 8
10 - 2 =           → 8
4 * 5 Enter        → 20
100 / 4 =          → 25
R (con un número)  → Raíz cuadrada
Esc                → Limpia todo
```

## 📦 Archivos en la Carpeta

- **`calculadora.py`** - Programa principal (interfaz gráfica)
- **`Calculadora.bat`** - Atajo ejecutable para Windows
- **`requirements.txt`** - Dependencias del proyecto
- **`README.md`** - Este archivo

## 🎨 Diseño

- **Tema oscuro** profesional
- **Display verde neón** tipo calculadora antigua
- **Botones con colores**: Verde para operadores, Naranja para limpiar, Rojo para igual
- **Interfaz responsive** y fácil de usar
- ✅ Permite salir del programa de forma segura

## 📂 Archivos del proyecto

```
Proyecto/
├── calculadora.py    # Archivo principal con todo el código
└── README.md         # Este archivo con la documentación
```

## 🎓 Cómo mejorar el proyecto

Aquí hay algunas ideas para expandir esta calculadora:

- Agregar más operaciones (potencia, raíz cuadrada, módulo)
- Crear una versión con interfaz gráfica usando Tkinter o PyQt
- Agregar historial de operaciones realizadas
- Permitir realizar múltiples operaciones en cadena
- Crear una versión web con Flask o Django

## 📧 Contacto

Si tienes preguntas o sugerencias sobre este proyecto, no dudes en contactarme.

---

**¡Disfruta usando la calculadora!** 🎉
