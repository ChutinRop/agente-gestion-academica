import os
import pandas as pd
from datetime import datetime
import google.generativeai as genai
from dotenv import load_dotenv
import json

# 1. Cargar variables de entorno
load_dotenv()

# 2. Configurar el cliente de Google Gemini
API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    print("Error: GOOGLE_API_KEY no encontrada en el archivo .env")
    exit(1)

genai.configure(api_key=API_KEY)

# --- Definición de Herramientas (Herramientas que simulan Servidores MCP) ---

def leer_tareas_csv(ruta_archivo: str = "data/tareas.csv"):
    """
    Lee el archivo CSV de tareas desde el sistema de archivos (Herramienta MCP Filesystem).
    """
    try:
        df = pd.read_csv(ruta_archivo)
        return df.to_dict(orient='records')
    except Exception as e:
        return f"Error al leer el archivo: {str(e)}"

def crear_evento_calendario(tarea: str, curso: str, fecha_entrega: str, recordatorio_minutos: int = 60):
    """
    Crea un evento en Google Calendar (Herramienta MCP Google Calendar).
    """
    # Aquí se conectaría con el servidor MCP de Google Calendar
    print(f"\n[MCP CALENDAR] Creando evento: {tarea} ({curso})")
    print(f"               Fecha: {fecha_entrega}")
    print(f"               Recordatorio: {recordatorio_minutos} minutos antes.")
    return {"status": "success", "message": f"Evento creado para {tarea}"}

def enviar_correo_advertencia(tarea: str, curso: str, fecha_entrega: str):
    """
    Envía un correo de advertencia por tarea vencida (Herramienta MCP Gmail).
    """
    # Aquí se conectaría con el servidor MCP de Gmail
    print(f"\n[MCP GMAIL] Enviando advertencia para: {tarea} del curso {curso}")
    print(f"            La fecha de entrega ({fecha_entrega}) ya ha pasado.")
    return {"status": "success", "message": f"Correo enviado para {tarea}"}

# --- Lógica del Agente ---

def ejecutar_agente():
    print("--- Iniciando Agente de Gestión Académica ---\n")
    
    # Inicializar el modelo con las herramientas (Tools)
    tools = [leer_tareas_csv, crear_evento_calendario, enviar_correo_advertencia]
    model = genai.GenerativeModel(
        model_name='gemini-1.5-flash',
        tools=tools
    )
    
    # Crear un chat con las herramientas habilitadas
    chat = model.start_chat(enable_automatic_function_calling=True)
    
    # Definir el prompt con la lógica del negocio
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M")
    prompt = f"""
    Actúa como un Agente de Gestión Académica. Hoy es {fecha_actual}.
    
    Sigue estos pasos estrictamente:
    1. Lee el archivo CSV de tareas usando la herramienta 'leer_tareas_csv'.
    2. Analiza cada tarea:
       - Si el estado es 'Pendiente', crea un evento en el calendario con recordatorio de 60 minutos usando 'crear_evento_calendario'.
       - Si la 'Fecha_Entrega' es anterior a hoy ({fecha_actual}) y el estado NO es 'Entregado', envía un correo de advertencia usando 'enviar_correo_advertencia'.
    3. Al finalizar, dame un resumen de las acciones realizadas.
    """
    
    try:
        response = chat.send_message(prompt)
        print("\n--- Resumen del Agente ---")
        print(response.text)
    except Exception as e:
        print(f"Error durante la ejecución del agente: {str(e)}")

if __name__ == "__main__":
    ejecutar_agente()
