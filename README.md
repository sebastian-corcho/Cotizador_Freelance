# 📄 Generador de Cotizaciones Freelance

Un proyecto de software con arquitectura basada en **Patrones de Diseño** (Builder, Singleton, Factory Method, Observer y Strategy). Desarrollado en Python con una interfaz gráfica minimalista.

---

## 🎯 Sobre el Proyecto

Esta aplicación resuelve el problema cotidiano de los trabajadores independientes al momento de redactar presupuestos. Permite agregar servicios o licencias, aplicar diferentes estrategias de impuestos y generar un documento formateado en tiempo real. 

El objetivo principal de este repositorio es evidenciar la aplicación de buenas prácticas de Ingeniería de Software, separando estrictamente la lógica de negocio de la Interfaz Gráfica de Usuario (GUI).

## 🛠️ Patrones de Diseño Aplicados

Para lograr un sistema altamente escalable, se implementaron los siguientes patrones:

* **Singleton (Creacional):** Centraliza el estado de la aplicación en un único `GestorCotizacion`.
* **Factory Method (Creacional):** Instancia de forma dinámica los distintos tipos de ítems (Servicios o Licencias).
* **Builder (Creacional):** Ensambla paso a paso el texto final del documento de cotización.
* **Strategy (Comportamiento):** Permite alternar algoritmos de cálculo de impuestos (IVA 19% o Sin Impuesto) en tiempo de ejecución.
* **Observer (Comportamiento):** Desacopla la vista del modelo; la GUI se actualiza automáticamente cuando detecta cambios en los datos.

## 🚀 Instrucciones de Ejecución

Para correr este proyecto en tu máquina local, sigue estos pasos:

1. Asegúrate de tener **Python 3.x** instalado.
2. Clona este repositorio o descarga los archivos en una carpeta.
3. Abre una terminal y navega hasta el directorio del proyecto.
4. Ejecuta el archivo principal con el siguiente comando:

   ```bash
   python main.py