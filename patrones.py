from abc import ABC, abstractmethod
import datetime

# ==========================================
# 1. PATRÓN OBSERVER
# ==========================================
class Observador(ABC):
    @abstractmethod
    def actualizar(self, cotizacion_texto, total):
        pass

class Sujeto(ABC):
    def __init__(self):
        self._observadores = []
    
    def agregar_observador(self, observador: Observador):
        self._observadores.append(observador)
        
    def notificar(self, cotizacion_texto, total):
        for obs in self._observadores:
            obs.actualizar(cotizacion_texto, total)

# ==========================================
# 2. PATRÓN STRATEGY (Cálculo de Impuestos)
# ==========================================
class EstrategiaImpuesto(ABC):
    @abstractmethod
    def calcular_impuesto(self, subtotal):
        pass

class ImpuestoEstandar(EstrategiaImpuesto):
    def calcular_impuesto(self, subtotal):
        return subtotal * 0.19  # 19% de IVA

class SinImpuesto(EstrategiaImpuesto):
    def calcular_impuesto(self, subtotal):
        return 0.0

# ==========================================
# 3. PATRÓN FACTORY METHOD (Creación de Ítems)
# ==========================================
class Item(ABC):
    def __init__(self, descripcion, precio):
        self.descripcion = descripcion
        self.precio = precio

class ItemServicio(Item):
    def __str__(self):
        return f"Servicio: {self.descripcion} ............. ${self.precio:,.2f}"

class ItemLicencia(Item):
    def __str__(self):
        return f"Licencia/Software: {self.descripcion} .... ${self.precio:,.2f}"

class FabricaItems:
    @staticmethod
    def crear_item(tipo, descripcion, precio):
        if tipo == "Servicio":
            return ItemServicio(descripcion, precio)
        elif tipo == "Licencia":
            return ItemLicencia(descripcion, precio)
        return None

# ==========================================
# 4. PATRÓN BUILDER (Construcción del Documento)
# ==========================================
class BuilderCotizacion:
    def __init__(self):
        self.reset()

    def reset(self):
        self.documento = []
        
    def construir_encabezado(self):
        fecha = datetime.datetime.now().strftime("%Y-%m-%d")
        self.documento.append("="*50)
        self.documento.append("          COTIZACIÓN DE SERVICIOS FREELANCE")
        self.documento.append("="*50)
        self.documento.append(f"Fecha: {fecha}")
        self.documento.append("-" * 50)
        
    def construir_items(self, items):
        for item in items:
            self.documento.append(str(item))
        self.documento.append("-" * 50)
            
    def construir_totales(self, subtotal, impuesto, total, tipo_impuesto):
        self.documento.append(f"Subtotal:                      ${subtotal:,.2f}")
        self.documento.append(f"Impuestos ({tipo_impuesto}):                ${impuesto:,.2f}")
        self.documento.append("="*50)
        self.documento.append(f"TOTAL A PAGAR:                 ${total:,.2f}")
        self.documento.append("="*50)
        
    def obtener_resultado(self):
        resultado = "\n".join(self.documento)
        self.reset()
        return resultado

# ==========================================
# 5. PATRÓN SINGLETON (Gestor Central)
# ==========================================
class GestorCotizacion(Sujeto):
    _instancia = None
    
    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super(GestorCotizacion, cls).__new__(cls)
            cls._instancia._inicializar()
        return cls._instancia
        
    def _inicializar(self):
        super().__init__()
        self.items = []
        self.estrategia_impuesto = ImpuestoEstandar()
        self.nombre_estrategia = "IVA 19%"
        self.builder = BuilderCotizacion()
        
    def cambiar_estrategia(self, estrategia: EstrategiaImpuesto, nombre):
        self.estrategia_impuesto = estrategia
        self.nombre_estrategia = nombre
        self.generar_y_notificar()
        
    def agregar_item(self, tipo, descripcion, precio):
        item = FabricaItems.crear_item(tipo, descripcion, precio)
        if item:
            self.items.append(item)
            self.generar_y_notificar()
            
    def limpiar_cotizacion(self):
        self.items = []
        self.generar_y_notificar()

    def generar_y_notificar(self):
        subtotal = sum(item.precio for item in self.items)
        impuesto = self.estrategia_impuesto.calcular_impuesto(subtotal)
        total = subtotal + impuesto
        
        # Usamos el Builder para crear el texto
        self.builder.construir_encabezado()
        if self.items:
            self.builder.construir_items(self.items)
        self.builder.construir_totales(subtotal, impuesto, total, self.nombre_estrategia)
        
        documento_final = self.builder.obtener_resultado()
        
        # Notificamos a la GUI (Observer)
        self.notificar(documento_final, total)