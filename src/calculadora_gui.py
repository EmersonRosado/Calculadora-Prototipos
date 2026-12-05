import tkinter as tk
from tkinter import messagebox

from calculadora import OPERACIONES, calcular, convertir_numero, formatear_numero

# Datos de interfaz de cada operación (una sola definición, usada por el menú
# y por la pantalla de cálculo).
OPCIONES_UI = {
    "sumar": {
        "simbolo": "+", "titulo": "Sumar", "desc": "Agregar dos valores",
        "color": "#059669", "activo": "#047857",
        "badge": "MODO SUMA", "pantalla": "Calculadora de Suma",
        "boton": "Calcular Suma (+)",
    },
    "restar": {
        "simbolo": "−", "titulo": "Restar", "desc": "Hallar la diferencia",
        "color": "#4F46E5", "activo": "#4338CA",
        "badge": "MODO RESTA", "pantalla": "Calculadora de Resta",
        "boton": "Calcular Resta (−)",
    },
    "multiplicar": {
        "simbolo": "×", "titulo": "Multiplicar", "desc": "Calcular el producto",
        "color": "#EA580C", "activo": "#C2410C",
        "badge": "MODO MULTIPLICACIÓN", "pantalla": "Calculadora de Multiplicación",
        "boton": "Calcular Multiplicación (×)",
    },
    "dividir": {
        "simbolo": "÷", "titulo": "Dividir", "desc": "Repartir en partes",
        "color": "#E11D48", "activo": "#BE123C",
        "badge": "MODO DIVISIÓN", "pantalla": "Calculadora de División",
        "boton": "Calcular División (÷)",
    },
}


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

        for indice, (op, datos) in enumerate(OPCIONES_UI.items()):
            fila, col = divmod(indice, 2)
            btn = tk.Button(
                tarjeta_menu,
                text=f"{datos['simbolo']}   {datos['titulo']}\n{datos['desc']}",
                font=("Segoe UI", 16, "bold"),
                fg="#FFFFFF",
                bg=datos["color"],
                activebackground=datos["activo"],
                activeforeground="#FFFFFF",
                relief="flat",
                bd=0,
                cursor="hand2",
                width=24,
                height=4,
                command=lambda operacion=op: self.abrir_operacion(operacion),
            )
            btn.grid(row=fila, column=col, padx=20, pady=20)

    def _crear_campo(self, padre, texto, fila):
        """Crea una etiqueta con su campo de entrada y devuelve (borde, entrada)."""
        tk.Label(
            padre,
            text=texto,
            font=("Segoe UI", 14, "bold"),
            fg=self.text_primary,
            bg=self.bg_card,
        ).grid(row=fila, column=0, padx=(0, 20), pady=12, sticky="w")

        borde = tk.Frame(padre, bg=self.border_subtle, padx=2, pady=2)
        borde.grid(row=fila, column=1, pady=12)

        entrada = tk.Entry(
            borde,
            font=("Segoe UI", 20, "bold"),
            width=18,
            justify="center",
            bg=self.bg_input,
            fg=self.text_primary,
            insertbackground=self.text_primary,
            relief="flat",
            bd=0,
        )
        entrada.pack(ipady=8, padx=4)

        entrada.bind("<FocusIn>", lambda e: self._resaltar_borde(borde, True))
        entrada.bind("<FocusOut>", lambda e: self._resaltar_borde(borde, False))
        entrada.bind("<Return>", lambda e: self.ejecutar_calculo())
        return borde, entrada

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

        self.borde_1, self.entrada_1 = self._crear_campo(tarjeta_calc, "Primer número", 0)
        self.borde_2, self.entrada_2 = self._crear_campo(tarjeta_calc, "Segundo número", 1)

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
        datos = OPCIONES_UI[operacion]
        self.color_op_activo = datos["color"]

        self.lbl_badge_op.config(text=datos["badge"], bg=datos["color"])
        self.lbl_titulo_op.config(text=datos["pantalla"])
        self.btn_calcular.config(
            text=datos["boton"],
            bg=datos["color"],
            activebackground=datos["activo"],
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

        if self.operacion_actual not in OPERACIONES:
            return

        try:
            res = calcular(self.operacion_actual, n1, n2)
        except ZeroDivisionError as error:
            messagebox.showerror("Error matemático", str(error))
            return

        simbolo = OPERACIONES[self.operacion_actual][0]
        texto_res = f"{formatear_numero(n1)} {simbolo} {formatear_numero(n2)} = {formatear_numero(res)}"
        self.lbl_resultado.config(text=f"Respuesta: {texto_res}")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionCalculadora(root)
    root.mainloop()