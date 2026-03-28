import tkinter as tk
from tkinter import ttk, messagebox
from patrones import GestorCotizacion, Observador, ImpuestoEstandar, SinImpuesto

class AppCotizador(tk.Tk, Observador):
    def __init__(self):
        super().__init__()
        self.title("Generador de Cotizaciones Freelance")
        self.geometry("850x550")
        self.configure(bg="#FAFAFA") # Fondo blanco roto minimalista
        
        # Estilos minimalistas
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TFrame", background="#FAFAFA")
        style.configure("TLabel", background="#FAFAFA", font=("Helvetica", 11), foreground="#333333")
        style.configure("TButton", font=("Helvetica", 10, "bold"), padding=6)
        style.configure("Header.TLabel", font=("Helvetica", 16, "bold"), foreground="#2C3E50")
        
        # Conexión con la lógica (Singleton y Observer)
        self.gestor = GestorCotizacion()
        self.gestor.agregar_observador(self)
        
        self.construir_gui()
        self.gestor.generar_y_notificar() # Generar vista inicial vacía
        
    def construir_gui(self):
        # --- PANEL IZQUIERDO (Formulario) ---
        panel_izq = ttk.Frame(self, padding=20)
        panel_izq.pack(side=tk.LEFT, fill=tk.Y, expand=False)
        
        ttk.Label(panel_izq, text="Agregar Nuevo Ítem", style="Header.TLabel").pack(anchor=tk.W, pady=(0, 20))
        
        # Tipo de ítem
        ttk.Label(panel_izq, text="Tipo:").pack(anchor=tk.W)
        self.var_tipo = tk.StringVar(value="Servicio")
        combo_tipo = ttk.Combobox(panel_izq, textvariable=self.var_tipo, values=["Servicio", "Licencia"], state="readonly", font=("Helvetica", 11))
        combo_tipo.pack(fill=tk.X, pady=(0, 15))
        
        # Descripción
        ttk.Label(panel_izq, text="Descripción:").pack(anchor=tk.W)
        self.entrada_desc = tk.Entry(panel_izq, font=("Helvetica", 11), bg="#FFFFFF", relief="solid", bd=1)
        self.entrada_desc.pack(fill=tk.X, pady=(0, 15), ipady=4)
        
        # Precio
        ttk.Label(panel_izq, text="Precio ($):").pack(anchor=tk.W)
        self.entrada_precio = tk.Entry(panel_izq, font=("Helvetica", 11), bg="#FFFFFF", relief="solid", bd=1)
        self.entrada_precio.pack(fill=tk.X, pady=(0, 25), ipady=4)
        
        # Botón Agregar
        btn_agregar = tk.Button(panel_izq, text="+ Añadir a Cotización", bg="#3498DB", fg="white", font=("Helvetica", 11, "bold"), relief="flat", command=self.agregar_item)
        btn_agregar.pack(fill=tk.X, pady=(0, 30), ipady=5)
        
        # Configuración de Impuestos (Strategy)
        ttk.Label(panel_izq, text="Configuración", style="Header.TLabel").pack(anchor=tk.W, pady=(0, 10))
        ttk.Label(panel_izq, text="Impuestos:").pack(anchor=tk.W)
        
        self.var_impuesto = tk.StringVar(value="IVA 19%")
        combo_impuesto = ttk.Combobox(panel_izq, textvariable=self.var_impuesto, values=["IVA 19%", "Sin Impuesto (0%)"], state="readonly", font=("Helvetica", 11))
        combo_impuesto.pack(fill=tk.X, pady=(0, 15))
        combo_impuesto.bind("<<ComboboxSelected>>", self.cambiar_impuesto)

        # Botón Limpiar
        btn_limpiar = tk.Button(panel_izq, text="Nueva Cotización", bg="#E74C3C", fg="white", font=("Helvetica", 10, "bold"), relief="flat", command=self.gestor.limpiar_cotizacion)
        btn_limpiar.pack(fill=tk.X, side=tk.BOTTOM, ipady=5)

        # --- PANEL DERECHO (Vista previa del documento) ---
        panel_der = ttk.Frame(self, padding=20)
        panel_der.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        ttk.Label(panel_der, text="Vista Previa del Documento", style="Header.TLabel").pack(anchor=tk.W, pady=(0, 10))
        
        # Área de texto (Visualización del Builder)
        self.caja_texto = tk.Text(panel_der, font=("Courier New", 11), bg="#F8F9F9", fg="#2C3E50", relief="flat", padx=15, pady=15)
        self.caja_texto.pack(fill=tk.BOTH, expand=True)
        self.caja_texto.config(state=tk.DISABLED) # Solo lectura

    def agregar_item(self):
        desc = self.entrada_desc.get()
        precio_str = self.entrada_precio.get()
        tipo = self.var_tipo.get()
        
        if not desc:
            messagebox.showwarning("Advertencia", "La descripción no puede estar vacía.")
            return
            
        try:
            precio = float(precio_str)
            self.gestor.agregar_item(tipo, desc, precio)
            self.entrada_desc.delete(0, tk.END)
            self.entrada_precio.delete(0, tk.END)
            self.entrada_desc.focus()
        except ValueError:
            messagebox.showerror("Error", "El precio debe ser un número válido.")

    def cambiar_impuesto(self, event):
        seleccion = self.var_impuesto.get()
        if seleccion == "IVA 19%":
            self.gestor.cambiar_estrategia(ImpuestoEstandar(), seleccion)
        else:
            self.gestor.cambiar_estrategia(SinImpuesto(), seleccion)

    # Implementación del Observer: Se llama automáticamente cuando hay cambios
    def actualizar(self, cotizacion_texto, total):
        self.caja_texto.config(state=tk.NORMAL)
        self.caja_texto.delete("1.0", tk.END)
        self.caja_texto.insert(tk.END, cotizacion_texto)
        self.caja_texto.config(state=tk.DISABLED)

if __name__ == "__main__":
    app = AppCotizador()
    app.mainloop()