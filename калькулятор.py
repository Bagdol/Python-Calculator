from tkinter import Tk, Entry, Button, StringVar, Label, Frame
import math


class CalcApp:
    def __init__(self, root):
        self._setup_window(root)
        self.formula = StringVar()
        self.input_text = ''
        self.past_calculations = []
        self._create_screen(root)
        self._build_buttons(root)
        self._build_history_panel(root)

    def _setup_window(self, window):
        window.title("Calculator")
        window.geometry('400x650')
        window.config(bg='#f0f0f0')
        window.resizable(False, False)

    def _create_screen(self, window):
        self.display_frame = Frame(window, bg='#f0f0f0')
        self.display_frame.pack(pady=10)

        self.screen = Entry(
            self.display_frame,
            width=17,
            bg='#e6e6e6',
            font=('Arial Bold', 28),
            textvariable=self.formula,
            borderwidth=5,
            relief='ridge'
        )
        self.screen.pack()
        self.screen.bind('<Key>', self._process_keypress)

    def _build_history_panel(self, window):
        self.history_title = Label(
            window,
            text="History:",
            font=('Arial', 12),
            bg='#f0f0f0'
        )
        self.history_title.pack(pady=10)

        self.history_area = Label(
            window,
            text="",
            font=('Arial', 10),
            justify='left',
            anchor='w',
            bg='#fff',
            borderwidth=2,
            relief='sunken',
            height=5
        )
        self.history_area.pack(padx=10, pady=5, fill='both')

    def _build_buttons(self, window):
        button_panel = Frame(window, bg='#f0f0f0')
        button_panel.pack(pady=10)

        key_layout = [
            ('(', ')', '%', 'C'),
            ('7', '8', '9', '/'),
            ('4', '5', '6', '*'),
            ('1', '2', '3', '-'),
            ('0', '.', '+', '='),
            ('sin', 'cos', 'tan', 'log'),
            ('π', 'e', '^', '√')
        ]

        for row in key_layout:
            row_container = Frame(button_panel, bg='#f0f0f0')
            row_container.pack(side='top', fill='both')

            for label in row:
                Button(
                    row_container,
                    text=label,
                    width=10,
                    height=2,
                    relief='raised',
                    bg='#d1d1d1',
                    command=lambda txt=label: self._on_button_press(txt)
                ).pack(side='left', padx=5, pady=5)

    def _on_button_press(self, symbol):
        try:
            if symbol == '=':
                self._evaluate()
            elif symbol == 'C':
                self._reset()
            elif symbol == 'π':
                self._append_value(math.pi)
            elif symbol == 'e':
                self._append_value(math.e)
            elif symbol in ['sin', 'cos', 'tan', 'log']:
                self._append_value(f"{symbol}(")
            elif symbol == '√':
                self._append_value('sqrt(')
            elif symbol == '^':
                self._append_value('**')
            else:
                self._append_value(symbol)
        except Exception:
            self.formula.set("Error")

    def _append_value(self, val):
        self.input_text += str(val)
        self.formula.set(self.input_text)

    def _reset(self):
        self.input_text = ''
        self.formula.set('')

    def _evaluate(self):
        try:
            expr = self.input_text.replace('sin', 'math.sin') \
                                  .replace('cos', 'math.cos') \
                                  .replace('tan', 'math.tan') \
                                  .replace('log', 'math.log10') \
                                  .replace('sqrt', 'math.sqrt')

            outcome = eval(expr)
            formatted_outcome = "{:,}".format(round(outcome, 10))
            self.formula.set(formatted_outcome)

            self.past_calculations.append(f"{self.input_text} = {formatted_outcome}")
            self._refresh_history()

            self.input_text = str(outcome)
        except Exception:
            self.formula.set("Error")
            self.input_text = ''

    def _refresh_history(self):
        recent = "\n".join(self.past_calculations[-5:])
        self.history_area.config(text=recent)

    def _process_keypress(self, event):
        pressed = event.char

        if pressed.isdigit() or pressed in '().+-*/%^.':
            self._append_value(pressed)
        elif pressed == '\r':
            self._evaluate()
        elif pressed == '\x08' and self.input_text:
            self.input_text = self.input_text[:-1]
            self.formula.set(self.input_text)
        elif pressed.lower() == 'c':
            self._reset()


if __name__ == "__main__":
    main_window = Tk()
    app = CalcApp(main_window)
    main_window.mainloop()
