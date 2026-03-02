"""
Calculadora Profesional - Versión 2026
Interfaz gráfica moderna con soporte completo de teclado y pad numérico
"""

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QGridLayout, QPushButton, QLineEdit, QLabel)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
import math


class Calculadora(QMainWindow):
    """Aplicación calculadora de escritorio"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculadora")
        self.setGeometry(100, 100, 500, 650)
        self.setStyleSheet(self._get_stylesheet())
        
        # Estado de la calculadora
        self.operacion_actual = ""
        self.operando_anterior = ""
        self.operador = ""
        self.nueva_operacion = True
        
        self._crear_interfaz()
        self.show()
    
    def keyPressEvent(self, event):
        """Maneja todos los eventos de teclado"""
        if event.isAutoRepeat():
            return
        
        texto = event.text()
        tecla = event.key()
        
        # Números
        if texto.isdigit():
            self._agregar_digito(texto)
            return
        
        # Punto decimal
        if texto in ['.', ',']:
            self._agregar_digito('.')
            return
        
        # Operadores
        if texto == '+':
            self._establecer_operador('+')
            return
        if texto in ['-', '−']:
            self._establecer_operador('-')
            return
        if texto in ['*', '×', 'x', 'X']:
            self._establecer_operador('*')
            return
        if texto in ['/', '÷']:
            self._establecer_operador('/')
            return
        
        # Calcular
        if tecla in [Qt.Key.Key_Return, Qt.Key.Key_Enter, Qt.Key.Key_Equal] or texto == '=':
            self._calcular()
            return
        
        # Backspace
        if tecla == Qt.Key.Key_Backspace:
            self._retroceso()
            return
        
        # Limpiar
        if tecla == Qt.Key.Key_Escape or texto.upper() == 'C':
            self._limpiar()
            return
        
        # Raíz cuadrada
        if texto.upper() == 'R':
            self._raiz_cuadrada()
            return
        
        super().keyPressEvent(event)
    
    def _crear_interfaz(self):
        """Crea la interfaz gráfica"""
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Display
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setText("0")
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        font = QFont()
        font.setPointSize(32)
        font.setBold(True)
        self.display.setFont(font)
        self.display.setMinimumHeight(80)
        layout.addWidget(self.display)
        
        # Etiqueta de operación
        self.etiqueta = QLabel("")
        self.etiqueta.setAlignment(Qt.AlignmentFlag.AlignRight)
        font_etiqueta = QFont()
        font_etiqueta.setPointSize(14)
        self.etiqueta.setFont(font_etiqueta)
        self.etiqueta.setStyleSheet("color: #666; min-height: 30px;")
        layout.addWidget(self.etiqueta)
        
        # Grid de botones
        grid = QGridLayout()
        grid.setSpacing(10)
        
        botones = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('÷', 0, 3),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('×', 1, 3),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
            ('0', 3, 0), ('.', 3, 1), ('=', 3, 2), ('+', 3, 3),
        ]
        
        for texto, fila, columna in botones:
            boton = QPushButton(texto)
            boton.setMinimumHeight(60)
            boton.setFont(QFont("Arial", 18, QFont.Weight.Bold))
            
            if texto == '=':
                boton.setStyleSheet(self._get_style_igual())
                boton.clicked.connect(self._calcular)
            elif texto in ['÷', '×', '-', '+']:
                boton.setStyleSheet(self._get_style_operador())
                operador = self._mapear_operador(texto)
                boton.clicked.connect(lambda checked, op=operador: 
                                   self._establecer_operador(op))
            else:
                boton.setStyleSheet(self._get_style_numero())
                boton.clicked.connect(lambda checked, t=texto: 
                                   self._agregar_digito(t))
            
            grid.addWidget(boton, fila, columna)
        
        layout.addLayout(grid)
        
        # Botones inferiores
        layout_inf = QHBoxLayout()
        
        boton_c = QPushButton("C")
        boton_c.setMinimumHeight(50)
        boton_c.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        boton_c.setStyleSheet(self._get_style_limpiador())
        boton_c.clicked.connect(self._limpiar)
        
        boton_back = QPushButton("⌫")
        boton_back.setMinimumHeight(50)
        boton_back.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        boton_back.setStyleSheet(self._get_style_limpiador())
        boton_back.clicked.connect(self._retroceso)
        
        boton_raiz = QPushButton("√")
        boton_raiz.setMinimumHeight(50)
        boton_raiz.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        boton_raiz.setStyleSheet(self._get_style_operador())
        boton_raiz.clicked.connect(self._raiz_cuadrada)
        
        layout_inf.addWidget(boton_c)
        layout_inf.addWidget(boton_back)
        layout_inf.addWidget(boton_raiz)
        layout.addLayout(layout_inf)
        
        widget_central.setLayout(layout)
    
    def _agregar_digito(self, digito):
        """Agrega un dígito al display"""
        if self.nueva_operacion:
            self.display.setText(digito)
            self.nueva_operacion = False
        else:
            texto = self.display.text()
            if digito == "." and "." in texto:
                return
            self.display.setText(texto + digito)
        
        self.operacion_actual = self.display.text()
    
    def _mapear_operador(self, operador_visual):
        """Convierte símbolos visuales a operadores"""
        mapeo = {'÷': '/', '×': '*'}
        return mapeo.get(operador_visual, operador_visual)
    
    def _establecer_operador(self, operador):
        """Establece el operador"""
        if self.operacion_actual or self.operando_anterior:
            if self.operador and not self.nueva_operacion:
                self._calcular()
            
            self.operando_anterior = self.operacion_actual
            self.operador = operador
            self.nueva_operacion = True
            
            display = operador.replace('/', '÷').replace('*', '×')
            self.etiqueta.setText(f"{self.operando_anterior} {display}")
    
    def _calcular(self):
        """Realiza el cálculo"""
        if not self.operador or not self.operando_anterior or not self.operacion_actual:
            return
        
        try:
            num1 = float(self.operando_anterior)
            num2 = float(self.operacion_actual)
            
            if self.operador == '+':
                resultado = num1 + num2
            elif self.operador == '-':
                resultado = num1 - num2
            elif self.operador == '*':
                resultado = num1 * num2
            elif self.operador == '/':
                if num2 == 0:
                    self.display.setText("Error: División por 0")
                    self.nueva_operacion = True
                    return
                resultado = num1 / num2
            else:
                return
            
            texto_resultado = str(int(resultado)) if resultado == int(resultado) else f"{resultado:.10g}"
            
            self.display.setText(texto_resultado)
            self.etiqueta.setText("")
            self.operacion_actual = texto_resultado
            self.operando_anterior = ""
            self.operador = ""
            self.nueva_operacion = True
            
        except:
            self.display.setText("Error")
            self.nueva_operacion = True
    
    def _limpiar(self):
        """Limpia la calculadora"""
        self.display.setText("0")
        self.operacion_actual = ""
        self.operando_anterior = ""
        self.operador = ""
        self.nueva_operacion = True
        self.etiqueta.setText("")
    
    def _retroceso(self):
        """Borra el último dígito"""
        texto = self.display.text()
        if len(texto) > 1:
            self.display.setText(texto[:-1])
            self.operacion_actual = self.display.text()
        else:
            self.display.setText("0")
            self.operacion_actual = "0"
            self.nueva_operacion = True
    
    def _raiz_cuadrada(self):
        """Calcula raíz cuadrada"""
        try:
            num = float(self.operacion_actual)
            if num < 0:
                self.display.setText("Error: Nº negativo")
                return
            resultado = math.sqrt(num)
            
            texto = str(int(resultado)) if resultado == int(resultado) else f"{resultado:.10g}"
            
            self.display.setText(texto)
            self.operacion_actual = texto
            self.nueva_operacion = True
            self.etiqueta.setText("")
        except:
            self.display.setText("Error")
    
    def _get_stylesheet(self):
        return "QMainWindow { background-color: #f5f5f5; } QLineEdit { background-color: #232323; color: #00d084; border: 2px solid #333; border-radius: 8px; padding: 10px; }"
    
    def _get_style_numero(self):
        return "QPushButton { background-color: #404040; color: white; border: none; border-radius: 8px; font-weight: bold; } QPushButton:hover { background-color: #505050; } QPushButton:pressed { background-color: #303030; }"
    
    def _get_style_operador(self):
        return "QPushButton { background-color: #00d084; color: #232323; border: none; border-radius: 8px; font-weight: bold; } QPushButton:hover { background-color: #00e89e; } QPushButton:pressed { background-color: #00b86b; }"
    
    def _get_style_igual(self):
        return "QPushButton { background-color: #ff6b6b; color: white; border: none; border-radius: 8px; font-weight: bold; } QPushButton:hover { background-color: #ff7f7f; } QPushButton:pressed { background-color: #ff5252; }"
    
    def _get_style_limpiador(self):
        return "QPushButton { background-color: #ff9100; color: white; border: none; border-radius: 8px; font-weight: bold; } QPushButton:hover { background-color: #ffaa1a; } QPushButton:pressed { background-color: #e67e00; }"


def main():
    app = QApplication(sys.argv)
    calculadora = Calculadora()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
