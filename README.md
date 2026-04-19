# Asistente Jarvis IA

Compañero digital inteligente. Este asistente cuenta con reconocimiento facial, control por gestos, generación de modelos 3D y búsqueda web automatizada, todo potenciado por Google Gemini.

## Requisitos Previos

*   **Python 3.11**
*   **Node.js 18+** y **npm**
*   **Webcam**
*   **Gemini API Key** (Obtenla en Google AI Studio)

## Instalación Paso a Paso

1.  **Clonar el repositorio:**
    ```bash
    git clone https://github.com/TU-ORGANIZACION/asistente-jarvis-ia.git
    cd asistente-jarvis-ia
    ```

2.  **Configurar el Backend (Python):**
    ```bash
    # Se recomienda usar un entorno virtual
    python -m venv venv
    .\venv\Scripts\activate
    pip install -r requirements.txt
    playwright install chromium
    ```

3.  **Configurar el Frontend (Node.js):**
    ```bash
    npm install
    ```

4.  **Configurar API Key:**
    Crea un archivo `.env` en la raíz y añade:
    ```env
    GEMINI_API_KEY=tu_api_key_aqui
    ```

## Ejecución

Se recomienda abrir dos terminales:

**Terminal 1 (Backend):**
```bash
.\venv\Scripts\activate
python backend/server.py
```

**Terminal 2 (Frontend/App):**
```bash
npm run dev
```

### Funciones destacadas
*   **Voz:** Comandos naturales como "Hola Jarvis".
*   **Gestos:** Pinchar para hacer clic, cerrar el puño para mover ventanas.
*   **CAD:** Generación de modelos 3D mediante comandos de voz.

---
Proyecto desarrollado para la Casa Abierta UIDE.
