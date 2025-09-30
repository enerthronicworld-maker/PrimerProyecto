# Proyecto: DHT11 → Arduino Uno → Google Sheets

## 🚀 Pasos para usar

1. **Arduino**
   - Abre `arduino/dht11_serial.ino` en el IDE de Arduino.
   - Sube el código a tu Arduino Uno.
   - El Arduino enviará datos por serial cada 5 segundos.

2. **Google Sheets**
   - Crea una hoja llamada `DHT11_Datos`.
   - En la primera fila coloca:
     ```
     Fecha | Temperatura | Humedad
     ```
   - Activa **Google Sheets API** y **Google Drive API** en Google Cloud Console.
   - Crea una **cuenta de servicio** y descarga el JSON de credenciales.
   - Renombra el JSON como `credenciales.json` y colócalo en `python/`.

3. **Python**
   - Abre una terminal en la carpeta `python/`.
   - Instala dependencias:
     ```
     pip install -r requirements.txt
     ```
   - Conecta tu Arduino por USB y verifica el puerto (ej: `COM3` en Windows, `/dev/ttyUSB0` en Linux).
   - Ejecuta:
     ```
     python main.py
     ```

4. **Resultado**
   - Cada lectura aparecerá en consola y se guardará en Google Sheets en tiempo real.
