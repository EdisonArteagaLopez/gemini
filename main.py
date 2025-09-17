import os
import vertexai
from vertexai.generative_models import GenerativeModel

# --- 1. CONFIGURA TU LLAVE ---
# Asegúrate de que esta ruta sea la del archivo .json correcto.
ruta_credenciales = '/Users/edisonandresarteagalopez/IA/Proyect Gemini gestor/Credenciales/gestor-ia-nuevo-123456-27429fecfd33.json'
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = ruta_credenciales

def main():
    # --- 2. CONFIGURA TU PROYECTO ---
    project_id = "gestor-ia-nuevo-123456"  
    location = "us-central1"  # ✅ cambiado de us-east1 a us-central1 (región principal con soporte Gemini)
    model_name = "gemini-2.0-flash-001"  # ✅ cambiado de gemini-1.0-pro a gemini-2.0-flash-001 (modelo vigente)

    # --- CÓDIGO PARA LLAMAR A GEMINI ---
    vertexai.init(project=project_id, location=location)
    model = GenerativeModel(model_name)
    prompt = "Hola Mundo, dame un dato curioso sobre la programación."

    print(f"Preguntando a Gemini: {prompt}")
    response = model.generate_content(prompt)
    
    print("\nRespuesta de Gemini:")
    print(response.text)

if __name__ == "__main__":
    main()
