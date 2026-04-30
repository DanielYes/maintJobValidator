# 🛠️ Maint Job Validator - Slack Automation

![Status](https://img.shields.io/badge/Status-Development-orange)
![Version](https://img.shields.io/badge/Version-1.0.0-blue)
![Slack](https://img.shields.io/badge/Slack-Integration-green)

Este proyecto es un bot inteligente diseñado para automatizar la validación y el procesamiento de archivos de ejecución de programación en **Greenmovil**. El bot actúa como el motor de procesamiento detrás de un flujo de trabajo de Slack, capturando datos estructurados y ejecutando validaciones automáticas.

## 🚀 El Flujo de Trabajo

El bot está integrado con un **Flujo de Trabajo de Slack (Workflow Builder)** que sigue estos pasos:

1.  **Recopilación de Datos**: Un usuario inicia el flujo y completa un formulario con:
    *   📅 **Fecha**: La fecha de la programación.
    *   🕒 **Turno**: El turno correspondiente.
    *   📁 **Archivo**: El archivo de ejecución (Excel/CSV).
2.  **Notificación**: El flujo de trabajo publica un mensaje estructurado en un canal monitoreado (ej. `#pruebas`).
3.  **Captura de Evi**: Nuestro bot detecta automáticamente este mensaje, extrae los metadatos y el archivo, e inicia el proceso de validación.

## 🛠️ Estructura del Proyecto

El sistema está diseñado para ser ligero y eficiente:

*   `main.py`: El orquestador principal que escucha eventos de Slack en tiempo real.
*   `config.py`: Gestión de credenciales y configuración del cliente Slack.
*   `.env`: Almacenamiento seguro de tokens (Bot & App Tokens).

## 🧠 Lógica de Captura

El bot utiliza el **Socket Mode** de Slack para una comunicación bidireccional segura. Está programado específicamente para:
*   Identificar mensajes provenientes de **Workflows**.
*   Parsear bloques de texto y adjuntos.
*   Extraer campos clave como `Fecha` y `Turno`.

---
*Desarrollado por Daniel Cárdenas para la optimización de procesos de mantenimiento.*
