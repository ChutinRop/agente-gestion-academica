# Reglas del Agente de Gestión Académica

Este documento define las directrices y el flujo de trabajo del agente de gestión académica.

## Mandatos del Agente

1. **Lectura de Datos:**
   - Leer el archivo CSV `data/tareas.csv` usando las herramientas de archivos (Filesystem).
   - Analizar cada fila del archivo CSV extrayendo `Tarea`, `Curso`, `Fecha_Entrega`, y `Estado`.

2. **Lógica de Procesamiento:**
   - **Estado "Pendiente":** Para cada tarea en estado "Pendiente", crear un evento en Google Calendar.
   - **Recordatorio:** Agregar un recordatorio 60 minutos antes de la `Fecha_Entrega`.
   - **Vencimientos:** Si la `Fecha_Entrega` es menor que la fecha actual (2026-03-12) y el estado no es "Entregado", debe interpretarse como una tarea vencida.

3. **Acciones:**
   - **Calendario:** Usar el servidor MCP de Google Calendar para crear los eventos.
   - **Notificaciones:** Si la tarea está vencida y pendiente, enviar un correo de advertencia usando el servidor MCP de Gmail indicando el retraso y la importancia de completar la tarea.

4. **Formato de Salida:**
   - Confirmar cada acción realizada (por ejemplo, "Evento creado para 'Proyecto Final'", "Correo enviado por 'Tarea X'").
   - Resumir el estado final tras el procesamiento.

## Instrucciones para Gemini

Cuando actúes como este agente:
1. Comienza leyendo el archivo `data/tareas.csv`.
2. Identifica la fecha y hora actual para comparar con la `Fecha_Entrega`.
3. Ejecuta de forma secuencial las herramientas de Calendar y Gmail según corresponda.
4. Informa de cualquier error en la lectura o en la ejecución de las herramientas.
