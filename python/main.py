import serial
import time
import requests

# Configuración del puerto serie (actualizar COM de acuerdo al dispositivo físico)
arduino = serial.Serial('COM9', 9600)
time.sleep(2)  # Espera a que el puerto se estabilice

# URL del Google Apps Script (reemplaza con la tuya)
url = "https://script.google.com/macros/s/AKfycbwJBv7SrKGp6D533T-VfZ6m6vJukSOHoLdKWovLdFRIjtYThc4Bx7AuAEEVhzPaxHh46g/exec"

print("Enviando datos a Google Sheets...")

while True:
    if arduino.in_waiting > 0:
        linea = arduino.readline().decode().strip()
        try:
            # Se espera formato "temp,hum"
            temp, hum = linea.split(",")
            payload = {'temp': temp, 'hum': hum}
            r = requests.get(url, params=payload)
            print(f"Temp={temp} Hum={hum} -> Respuesta: {r.text}")
        except Exception as e:
            print("Error al procesar:", linea, "|", e)
    time.sleep(5)
