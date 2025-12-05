import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QComboBox,
    QPushButton, QMessageBox, QVBoxLayout, QHBoxLayout
)


class CurrencyConverter(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Конвертер валют")
        self.setGeometry(400, 200, 400, 300)

        # Курсы валют
        self.rates = {
            'USD': 1,
            'EUR': 0.9,
            'KGS': 100
        }

        # Поле ввода суммы
        self.input_amount = QLineEdit()
        self.input_amount.setPlaceholderText("Введите сумму")

        # Выпадающие списки валют
        self.combo_from = QComboBox()
        self.combo_to = QComboBox()

        for currency in self.rates:
            self.combo_from.addItem(currency)
            self.combo_to.addItem(currency)

        # Кнопки
        self.btn_convert = QPushButton("Конвертировать")
        self.btn_clear = QPushButton("Очистить")

        # Поле результата
        self.result_label = QLabel("")

        # Сигналы
        self.btn_convert.clicked.connect(self.convert)
        self.btn_clear.clicked.connect(self.clear_fields)

        # Layout
        main_layout = QVBoxLayout()

        # Поле суммы
        main_layout.addWidget(self.input_amount)

        # Валюты без подписей
        currency_layout = QHBoxLayout()
        currency_layout.addWidget(self.combo_from)
        currency_layout.addWidget(self.combo_to)
        main_layout.addLayout(currency_layout)

        # Кнопки
        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.btn_convert)
        buttons_layout.addWidget(self.btn_clear)
        main_layout.addLayout(buttons_layout)

        # Результат
        main_layout.addWidget(self.result_label)

        self.setLayout(main_layout)

    def convert(self):
        try:
            amount = float(self.input_amount.text())
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Введите корректное число!")
            return

        from_currency = self.combo_from.currentText()
        to_currency = self.combo_to.currentText()

        result = amount * (self.rates[to_currency] / self.rates[from_currency])
        self.result_label.setText(f"{result:.2f} {to_currency}")

    def clear_fields(self):
        self.input_amount.clear()
        self.result_label.setText("")


def main():
    app = QApplication(sys.argv)
    window = CurrencyConverter()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
