import tkinter as tk
from tkinter import messagebox


def formatear_numero(valor):
    if isinstance(valor, float) and valor.is_integer():
        return str(int(valor))
    return str(round(valor, 6)).rstrip("0").rstrip(".")


class AplicacionCalculadora:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora")
        self.root.configure(bg="#F4F6FB")
        self.root.state("zoomed")  # Abre en toda la pantalla maximizada en Windows
        self.root.bind("<Escape>", lambda e: self.root.state("normal"))

        # Paleta clara y limpia tipo app moderna
        self.bg_app = "#F4F6FB"
        self.bg_topbar = "#FFFFFF"
        self.bg_card = "#FFFFFF"
        self.bg_input = "#F8FAFC"
        self.border_subtle = "#CBD5E1"
        self.text_primary = "#0F172A"
        self.text_secondary = "#475569"
        self.accent_result = "#0F172A"

        self.operacion_actual = None
        self.color_op_activo = "#4F46E5"

        self._construir_topbar()

        self.contenedor = tk.Frame(self.root, bg=self.bg_app)
        self.contenedor.pack(fill="both", expand=True, padx=48, pady=28)

        self.vista_menu = tk.Frame(self.contenedor, bg=self.bg_app)
        self.vista_operacion = tk.Frame(self.contenedor, bg=self.bg_app)

        self._construir_vista_menu()
        self._construir_vista_operacion()
        self.mostrar_menu()

    def _construir_topbar(self):
        topbar = tk.Frame(
            self.root,
            bg=self.bg_topbar,
            highlightbackground="#E2E8F0",
            highlightthickness=1,
            height=64,
        )
        topbar.pack(fill="x", side="top")
        topbar.pack_propagate(False)

        tk.Label(
            topbar,
            text="CALCULADORA",
            font=("Segoe UI", 15, "bold"),
            fg=self.text_primary,
            bg=self.bg_topbar,
        ).pack(side="left", padx=28)

        self.btn_inicio = tk.Button(
            topbar,
            text="Inicio",
            font=("Segoe UI", 11, "bold"),
            fg=self.text_primary,
            bg="#EEF2FF",
            activebackground="#E0E7FF",
            activeforeground=self.text_primary,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=20,
            pady=7,
            command=self.mostrar_menu,
        )
        self.btn_inicio.pack(side="right", padx=28)

    def _construir_vista_menu(self):
        encabezado = tk.Frame(self.vista_menu, bg=self.bg_app)
        encabezado.pack(pady=(18, 28))

        tk.Label(
            encabezado,
            text="¿Qué operación quieres realizar?",
            font=("Segoe UI", 34, "bold"),
            fg=self.text_primary,
            bg=self.bg_app,
        ).pack()

        tk.Label(
            encabezado,
            text="Elige una opción para abrir su pantalla de cálculo",
            font=("Segoe UI", 15),
            fg=self.text_secondary,
            bg=self.bg_app,
        ).pack(pady=(8, 0))

        tarjeta_menu = tk.Frame(
            self.vista_menu,
            bg=self.bg_card,
            highlightbackground="#E2E8F0",
            highlightthickness=1,
            padx=36,
            pady=36,
        )
        tarjeta_menu.pack()

        opciones = [
            ("+", "Sumar", "Agregar dos valores", "sumar", "#059669", "#047857", 0, 0),
            ("−", "Restar", "Hallar la diferencia", "restar", "#4F46E5", "#4338CA", 0, 1),
            ("×", "Multiplicar", "Calcular el producto", "multiplicar", "#EA580C", "#C2410C", 1, 0),
            ("÷", "Dividir", "Repartir en partes", "dividir", "#E11D48", "#BE123C", 1, 1),
        ]

        for simbolo, titulo, desc, op, bg_col, active_col, fila, col in opciones:
            btn = tk.Button(
                tarjeta_menu,
                text=f"{simbolo}   {titulo}\n{desc}",
                font=("Segoe UI", 16, "bold"),
                fg="#FFFFFF",
                bg=bg_col,
                activebackground=active_col,
                activeforeground="#FFFFFF",
                relief="flat",
                bd=0,
                cursor="hand2",
                width=24,
                height=4,
                command=lambda operacion=op: self.abrir_operacion(operacion),
            )
            btn.grid(row=fila, column=col, padx=20, pady=20)

    def _construir_vista_operacion(self):
        cabecera_op = tk.Frame(self.vista_operacion, bg=self.bg_app)
        cabecera_op.pack(pady=(8, 20))

        self.lbl_badge_op = tk.Label(
            cabecera_op,
            text="",
            font=("Segoe UI", 11, "bold"),
            fg="#FFFFFF",
            bg="#4F46E5",
            padx=16,
            pady=5,
        )
        self.lbl_badge_op.pack()

        self.lbl_titulo_op = tk.Label(
            cabecera_op,
            text="",
            font=("Segoe UI", 30, "bold"),
            fg=self.text_primary,
            bg=self.bg_app,
        )
        self.lbl_titulo_op.pack(pady=(8, 0))

        tarjeta_calc = tk.Frame(
            self.vista_operacion,
            bg=self.bg_card,
            highlightbackground="#E2E8F0",
            highlightthickness=1,
            padx=46,
            pady=34,
        )
        tarjeta_calc.pack()

        # Campo 1
        tk.Label(
            tarjeta_calc,
            text="Primer número",
            font=("Segoe UI", 14, "bold"),
            fg=self.text_primary,
            bg=self.bg_card,
        ).grid(row=0, column=0, padx=(0, 20), pady=12, sticky="w")

        self.borde_1 = tk.Frame(
            tarjeta_calc,
            bg=self.border_subtle,
            padx=2,
            pady=2,
        )
        self.borde_1.grid(row=0, column=1, pady=12)

        self.entrada_1 = tk.Entry(
            self.borde_1,
            font=("Segoe UI", 20, "bold"),
            width=18,
            justify="center",
            bg=self.bg_input,
            fg=self.text_primary,
            insertbackground=self.text_primary,
            relief="flat",
            bd=0,
        )
        self.entrada_1.pack(ipady=8, padx=4)

        # Campo 2
        tk.Label(
            tarjeta_calc,
            text="Segundo número",
            font=("Segoe UI", 14, "bold"),
            fg=self.text_primary,
            bg=self.bg_card,
        ).grid(row=1, column=0, padx=(0, 20), pady=12, sticky="w")

        self.borde_2 = tk.Frame(
            tarjeta_calc,
            bg=self.border_subtle,
            padx=2,
            pady=2,
        )
        self.borde_2.grid(row=1, column=1, pady=12)

        self.entrada_2 = tk.Entry(
            self.borde_2,
            font=("Segoe UI", 20, "bold"),
            width=18,
            justify="center",
            bg=self.bg_input,
            fg=self.text_primary,
            insertbackground=self.text_primary,
            relief="flat",
            bd=0,
        )
        self.entrada_2.pack(ipady=8, padx=4)

        self.entrada_1.bind("<FocusIn>", lambda e: self._resaltar_borde(self.borde_1, True))
        self.entrada_1.bind("<FocusOut>", lambda e: self._resaltar_borde(self.borde_1, False))
        self.entrada_2.bind("<FocusIn>", lambda e: self._resaltar_borde(self.borde_2, True))
        self.entrada_2.bind("<FocusOut>", lambda e: self._resaltar_borde(self.borde_2, False))
        self.entrada_1.bind("<Return>", lambda e: self.ejecutar_calculo())
        self.entrada_2.bind("<Return>", lambda e: self.ejecutar_calculo())

        # Botón principal de cálculo
        self.btn_calcular = tk.Button(
            tarjeta_calc,
            text="",
            font=("Segoe UI", 16, "bold"),
            fg="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            width=26,
            height=2,
            command=self.ejecutar_calculo,
        )
        self.btn_calcular.grid(row=2, column=0, columnspan=2, pady=(22, 18))

        # Caja de respuesta
        self.caja_respuesta = tk.Frame(
            tarjeta_calc,
            bg="#F1F5F9",
            highlightbackground="#CBD5E1",
            highlightthickness=1,
            padx=24,
            pady=14,
        )
        self.caja_respuesta.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(0, 20))

        self.lbl_resultado = tk.Label(
            self.caja_respuesta,
            text="Respuesta: ---",
            font=("Segoe UI", 22, "bold"),
            fg=self.accent_result,
            bg="#F1F5F9",
        )
        self.lbl_resultado.pack()

        # Botones inferiores
        barra_acciones = tk.Frame(tarjeta_calc, bg=self.bg_card)
        barra_acciones.grid(row=4, column=0, columnspan=2)

        tk.Button(
            barra_acciones,
            text="Limpiar",
            font=("Segoe UI", 13, "bold"),
            fg="#FFFFFF",
            bg="#64748B",
            activebackground="#475569",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            width=15,
            height=2,
            command=self.limpiar,
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            barra_acciones,
            text="← Cambiar operación",
            font=("Segoe UI", 13, "bold"),
            fg="#FFFFFF",
            bg="#0F172A",
            activebackground="#1E293B",
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            width=20,
            height=2,
            command=self.mostrar_menu,
        ).grid(row=0, column=1, padx=10)

    def _resaltar_borde(self, marco_borde, activo):
        marco_borde.config(bg=self.color_op_activo if activo else self.border_subtle)

    def mostrar_menu(self):
        self.vista_operacion.pack_forget()
        self.vista_menu.pack(fill="both", expand=True)

    def abrir_operacion(self, operacion):
        self.operacion_actual = operacion
        config = {
            "sumar": ("MODO SUMA", "Calculadora de Suma", "Calcular Suma (+)", "#059669", "#047857"),
            "restar": ("MODO RESTA", "Calculadora de Resta", "Calcular Resta (−)", "#4F46E5", "#4338CA"),
            "multiplicar": ("MODO MULTIPLICACIÓN", "Calculadora de Multiplicación", "Calcular Multiplicación (×)", "#EA580C", "#C2410C"),
            "dividir": ("MODO DIVISIÓN", "Calculadora de División", "Calcular División (÷)", "#E11D48", "#BE123C"),
        }
        badge, titulo, texto_btn, color_bg, color_active = config[operacion]
        self.color_op_activo = color_bg

        self.lbl_badge_op.config(text=badge, bg=color_bg)
        self.lbl_titulo_op.config(text=titulo)
        self.btn_calcular.config(
            text=texto_btn,
            bg=color_bg,
            activebackground=color_active,
            activeforeground="#FFFFFF",
        )
        self.limpiar()
        self.vista_menu.pack_forget()
        self.vista_operacion.pack(fill="both", expand=True)
        self.entrada_1.focus_set()

    def limpiar(self):
        self.entrada_1.delete(0, tk.END)
        self.entrada_2.delete(0, tk.END)
        self.lbl_resultado.config(text="Respuesta: ---")
        self.entrada_1.focus_set()

    def ejecutar_calculo(self):
        try:
            n1 = float(self.entrada_1.get().replace(",", ".").strip())
            n2 = float(self.entrada_2.get().replace(",", ".").strip())
        except ValueError:
            messagebox.showerror("Entrada no válida", "Escribe números válidos en ambos campos.")
            return

        if self.operacion_actual == "sumar":
            res = n1 + n2
            simbolo = "+"
        elif self.operacion_actual == "restar":
            res = n1 - n2
            simbolo = "−"
        elif self.operacion_actual == "multiplicar":
            res = n1 * n2
            simbolo = "×"
        elif self.operacion_actual == "dividir":
            if n2 == 0:
                messagebox.showerror("Error matemático", "No se puede dividir entre cero.")
                return
            res = n1 / n2
            simbolo = "÷"
        else:
            return

        texto_res = f"{formatear_numero(n1)} {simbolo} {formatear_numero(n2)} = {formatear_numero(res)}"
        self.lbl_resultado.config(text=f"Respuesta: {texto_res}")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionCalculadora(root)
    root.mainloop()