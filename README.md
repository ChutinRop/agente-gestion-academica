# Agente de Gestión Académica

Un agente autónomo construido con Python, Google Gemini y MCP (Model Context Protocol) para la gestión automatizada de tareas académicas.

## Características

*   Lectura de tareas desde un archivo CSV.
*   Automatización de eventos en Google Calendar para tareas pendientes.
*   Recordatorios automáticos 60 minutos antes de la entrega.
*   Notificaciones por Gmail para tareas vencidas y no entregadas.

## Instalación

1.  Clona el repositorio.
2.  Instala las dependencias:
    ```bash
    pip install -r requirements.txt
    ```

## Configuración

1.  Copia el archivo `.env.example` a `.env`:
    ```bash
    cp .env.example .env
    ```
2.  Obtén tu **GOOGLE_API_KEY** desde la consola de Google AI Studio y agrégala al archivo `.env`.

## Ejecución

Para iniciar el agente:
```bash
python agent/main.py
```

## Funcionamiento

El sistema realiza las siguientes acciones:
1.  Carga las tareas desde `data/tareas.csv`.
2.  Evalúa cada tarea comparando su `Fecha_Entrega` con la fecha actual.
3.  Utiliza Gemini y servidores MCP para interactuar con Google Calendar y Gmail.
