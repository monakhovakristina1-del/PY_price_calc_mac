import customtkinter as ctk


class CalculatorUI:
    def __init__(self):
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.app = ctk.CTk()
        self.app.title("United Travel — Calculator")
        self.app.geometry("750x430")
        self.app.resizable(False, False)

        # Переменные Python
        self.full_price = 0.0
        self.commission_usd = 0.0
        self.commision_byn = 0.0
        self.byn_excrate = 0.0
        self.commission_tu = 5
        self.main_price = 0.0
        self.main_price_percent = 95
        self.first_price_percent = 0.0
        self.first_prise_usd = 0.0
        self.second_price_percent = 0.0
        self.secod_price_usd = 0.5

        self.entries = {}
        self.editing_fields = set()

        self.build_interface()

        self.app.after(100, self.sync_variables)

    # Создание надписей
    def label(self, text, x, y, width=100):
        label = ctk.CTkLabel(
            self.app,
            text=text,
            font=("Arial", 16),
            width=width
        )
        label.place(x=x, y=y)

    # Создание полей
    def field(self, name, x, y, mode, width=120):
        entry = ctk.CTkEntry(
            self.app,
            width=width,
            font=("Arial", 16),
            justify="center"
        )

        entry.place(x=x, y=y)

        if mode == "r":
            entry.configure(state="disabled")

        self.entries[name] = (entry, mode)

        if mode == "wr":
            entry.bind(
                "<FocusIn>",
                lambda event, n=name: self.editing_fields.add(n)
            )

            entry.bind(
                "<FocusOut>",
                lambda event, n=name: self.editing_fields.discard(n)
            )

    # Интерфейс
    def build_interface(self):

        # Всего
        self.label("Всего:", 30, 60, 70)
        self.field("full_price", 120, 60, "w")
        self.label("$", 260, 60, 30)

        # ТУ
        self.label("ТУ", 30, 130, 50)
        self.field("commission_tu", 90, 130, "wr", 90)
        self.label("%", 185, 130, 30)

        self.field("commission_usd", 260, 130, "r")
        self.label("$  -", 385, 130, 40)

        self.field("commision_byn", 435, 130, "r")
        self.label("byn", 560, 130, 40)

        self.field("byn_excrate", 610, 130, "wr", 90)

        # ОСН
        self.label("ОСН", 30, 210, 50)
        self.field("main_price_percent", 90, 210, "r")
        self.label("%", 215, 210, 30)

        self.field("main_price", 260, 210, "r")
        self.label("$", 385, 210, 30)

        # Первая часть
        self.field("first_price_percent", 90, 280, "wr")
        self.label("%", 215, 280, 30)

        self.field("first_prise_usd", 570, 280, "r")
        self.label("$", 700, 280, 30)

        # Вторая часть
        self.field("second_price_percent", 90, 350, "wr")
        self.label("%", 215, 350, 30)

        self.field("secod_price_usd", 570, 350, "r")
        self.label("$", 700, 350, 30)

    # Синхронизация переменных и полей
    def sync_variables(self):

        for name, (entry, mode) in self.entries.items():

            # Только ввод в Python
            if mode == "w":
                try:
                    value = float(entry.get())
                    setattr(self, name, round(value, 2))
                except ValueError:
                    pass

            # Только вывод из Python
            elif mode == "r":
                value = f"{getattr(self, name):.2f}"

                if entry.get() != value:
                    entry.configure(state="normal")
                    entry.delete(0, "end")
                    entry.insert(0, value)
                    entry.configure(state="disabled")

            # Двусторонняя связь
            elif mode == "wr":

                if name in self.editing_fields:
                    try:
                        value = float(entry.get())
                        setattr(self, name, round(value, 2))
                    except ValueError:
                        pass

                else:
                    value = f"{getattr(self, name):.2f}"

                    if entry.get() != value:
                        entry.delete(0, "end")
                        entry.insert(0, value)

        self.app.after(100, self.sync_variables)

    # Запуск окна
    def run(self):
        self.app.mainloop()


if __name__ == "__main__":

    calculator = CalculatorUI()

    def logic():

        # 1. ОСН = 100% - ТУ
        calculator.main_price_percent = round(
            100 - calculator.commission_tu, 2
        )

        # 2. Комиссия в долларах
        calculator.commission_usd = round(
            calculator.full_price *
            (calculator.commission_tu / 100), 2
        )

        # 3. Основная цена
        calculator.main_price = round(
            calculator.full_price *
            (calculator.main_price_percent / 100), 2
        )

        # 4. Комиссия в BYN
        calculator.commision_byn = round(
            calculator.commission_usd *
            calculator.byn_excrate, 2
        )

        # 5. Взаимосвязь процентов

        if "first_price_percent" in calculator.editing_fields:

            calculator.second_price_percent = round(
                100 - calculator.first_price_percent, 2
            )

        elif "second_price_percent" in calculator.editing_fields:

            calculator.first_price_percent = round(
                100 - calculator.second_price_percent, 2
            )

        # 6. Стоимость первой части
        calculator.first_prise_usd = round(
            calculator.main_price *
            (calculator.first_price_percent / 100), 2
        )

        # 7. Стоимость второй части
        calculator.secod_price_usd = round(
            calculator.main_price *
            (calculator.second_price_percent / 100), 2
        )

        # Повтор расчётов
        calculator.app.after(100, logic)

    calculator.app.after(100, logic)

    calculator.run()