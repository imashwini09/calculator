# uv requirements (see pyproject.toml for dependencies)
# pip install PyQt5>=5.15.0
# uv add PyQt5

from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QGridLayout, QPushButton, QLabel, QSizePolicy)
from PyQt5.QtCore import Qt


class Calculator(QMainWindow):
    """Main Calculator Application Window"""

    def __init__(self):
        super().__init__()
        self.current_value = '0'
        self.previous_value = '0'
        self.operation = None
        self.waiting_for_second_number = False

        self.init_ui()
        self.setup_layout()

    def init_ui(self):
        """Initialize the application window"""
        self.setWindowTitle('Calculator')
        self.setGeometry(100, 100, 320, 400)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
            }
            QPushButton {
                background-color: #2d2d2d;
                border: 2px solid #3d3d3d;
                border-radius: 8px;
                font-size: 18px;
                font-weight: bold;
                padding: 15px;
            }
            QPushButton:hover {
                background-color: #3d3d3d;
            }
            QPushButton:pressed {
                background-color: #4d4d4d;
            }
            QPushButton#equal {
                background-color: #0078d4;
                border-color: #3d81db;
            }
            QPushButton#equal:hover {
                background-color: #0081dc;
            }
            QPushButton#clear {
                background-color: #e81123;
                border-color: #fa3c4d;
            }
            QPushButton#clear:hover {
                background-color: #f01b36;
            }
        """)

    def setup_layout(self):
        """Set up the main widget and layout structure"""
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        main_layout = QVBoxLayout(self.central_widget)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Display area
        self.display = QLabel('0')
        self.display.setAlignment(Qt.AlignRight)
        self.display.setWordWrap(True)
        self.display.setStyleSheet("""
            QLabel {
                font-size: 32px;
                font-weight: bold;
                color: #ffffff;
                padding: 10px;
            }
        """)
        main_layout.addWidget(self.display)

        # Buttons layout
        buttons_layout = QGridLayout()
        buttons_layout.setSpacing(5)
        buttons_layout.setContentsMargins(10, 10, 10, 10)

        buttons = [
            [('AC', self.clear_all, 'clear'), ('%', lambda: self.set_operation('%')), ('/', lambda: self.set_operation('/'))],
            [('7', self.append_number), ('8', self.append_number), ('9', self.append_number), ('*', lambda: self.set_operation('*'))],
            [('4', self.append_number), ('5', self.append_number), ('6', self.append_number), ('-', lambda: self.set_operation('-'))],
            [('1', self.append_number), ('2', self.append_number), ('3', self.append_number), ('+', lambda: self.set_operation('+'))],
            [('0', self.append_number, None, 2), ('.', self.append_decimal), ('=', self.calculate, 'equal')],
        ]

        for row, row_buttons in enumerate(buttons):
            col = 0
            for item in row_buttons:
                text = item[0]
                callback = item[1]
                object_name = item[2] if len(item) > 2 else None
                colspan = item[3] if len(item) > 3 else 1

                btn = QPushButton(text)
                if object_name:
                    btn.setObjectName(object_name)
                if callback:
                    if callback == self.append_number:
                        btn.clicked.connect(lambda checked=False, t=text: self.append_number(t))
                    else:
                        btn.clicked.connect(callback)

                if text == '=':
                    btn.setStyleSheet("""
                        QPushButton {
                            background-color: #0078d4;
                            border: 2px solid #3d81db;
                            font-weight: bold;
                        }
                        QPushButton:hover {
                            background-color: #0081dc;
                        }
                    """)
                elif text == 'AC' or text == 'C':
                    btn.setStyleSheet("""
                        QPushButton {
                            background-color: #e81123;
                            border: 2px solid #fa3c4d;
                            font-weight: bold;
                        }
                    """)
                else:
                    btn.setStyleSheet("""
                        QPushButton {
                            background-color: #2d2d2d;
                            border: 2px solid #3d3d3d;
                        }
                        QPushButton:hover {
                            background-color: #3d3d3d;
                        }
                        QPushButton:pressed {
                            background-color: #4d4d4d;
                        }
                    """)

                buttons_layout.addWidget(btn, row, col, 1, colspan)
                col += colspan

        main_layout.addLayout(buttons_layout)

    def append_number(self, num=None):
        """Append a number to the current value"""
        if num is None:
            num = self.sender().text()

        if self.waiting_for_second_number:
            self.current_value = str(num)
            self.waiting_for_second_number = False
        else:
            if self.current_value == '0':
                self.current_value = str(num)
            else:
                self.current_value = self.current_value + str(num)

        self.update_display()

    def append_decimal(self):
        """Append a decimal point"""
        if self.waiting_for_second_number:
            self.current_value = '0.'
            self.waiting_for_second_number = False
        elif '.' not in self.current_value:
            self.current_value = self.current_value + '.'

        self.update_display()

    def clear_display(self):
        """Clear the current display"""
        self.current_value = '0'
        self.previous_value = '0'
        self.operation = None
        self.waiting_for_second_number = False
        self.update_display()

    def clear_all(self):
        """Reset all calculator state"""
        self.current_value = '0'
        self.previous_value = '0'
        self.operation = None
        self.waiting_for_second_number = False
        self.update_display()

    def set_operation(self, op):
        """Set the operation for calculation"""
        if self.current_value == 'Error':
            return

        if self.operation and not self.waiting_for_second_number:
            self.calculate()

        self.previous_value = self.current_value
        self.operation = op
        self.waiting_for_second_number = True
        self.update_display()

    def calculate(self):
        """Perform the calculation"""
        if self.operation is None:
            return '0'

        try:
            # Parse values
            first = float(self.previous_value)
            second = float(self.current_value)

            # Perform operation
            if self.operation == '+':
                result = first + second
            elif self.operation == '-':
                result = first - second
            elif self.operation == '*':
                result = first * second
            elif self.operation == '/':
                if second == 0:
                    result = "Error"
                else:
                    result = first / second
            elif self.operation == '%':
                result = first % second
            else:
                result = '0'

            # Format result (limit decimal places)
            if isinstance(result, float):
                result = round(result, 6)
                # Remove trailing zeros
                result_str = f"{result:g}"
            else:
                result_str = str(result)

            self.current_value = result_str
            self.previous_value = result_str
            self.operation = None
            self.waiting_for_second_number = True
            self.update_display()
            return result
        except Exception as e:
            self.current_value = "Error"
            self.previous_value = '0'
            self.operation = None
            self.waiting_for_second_number = False
            return None

    def update_display(self):
        """Update the display with current value or expression"""
        if self.operation:
            if self.waiting_for_second_number:
                value = f"{self.previous_value}{self.operation}"
            else:
                value = f"{self.previous_value}{self.operation}{self.current_value}"
        else:
            value = self.current_value

        # Format the number for display when not showing an expression
        if not self.operation:
            try:
                float(value)
                # Handle scientific notation for large numbers
                if '.' in value and len(value) > 12:
                    value = f"{float(value):.6e}"
            except ValueError:
                pass

        self.display.setText(str(value))

        # Limit display length
        max_length = 12
        if len(self.display.text()) > max_length:
            if '.' in self.display.text():
                display = self.display.text().rsplit('.', 1)[0]
            else:
                display = self.display.text()[:max_length]
            self.display.setText(display)


def main():
    """Main entry point"""
    app = QApplication([])
    calculator = Calculator()
    calculator.show()

    # Run the event loop
    exit_code = app.exec_()
    return exit_code


if __name__ == '__main__':
    import sys
    sys.exit(main())
