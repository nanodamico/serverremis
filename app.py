# app.py
from flask import Flask, render_template, jsonify
import requests
import time
from config import APIKEY, USERNAME, PASSWORD, BASE_URL
from flask import Flask, request, jsonify
import json
from datetime import datetime

app = Flask(__name__)

TOKEN = ""
TOKEN_EXPIRES = 0

def get_token():
    global TOKEN, TOKEN_EXPIRES
    now = time.time()
    if TOKEN and now < TOKEN_EXPIRES:
        return TOKEN

    url = f"{BASE_URL}/gettoken"
    data = {
        'apikey': APIKEY,
        'token': '',
        'username': USERNAME,
        'password': PASSWORD
    }
    try:
        response = requests.post(url, data=data)
        if response.status_code == 200:
            result = response.json()
            if result.get("status") == 200:
                TOKEN = result["data"]
                TOKEN_EXPIRES = now + 3600 * 5.5  # 5.5 horas
                print("✅ Token obtenido correctamente")
                return TOKEN
    except Exception as e:
        print("❌ Error al obtener token:", str(e))
    return None

@app.route('/')
def index():
    return render_template('index.html')

# Diccionario para guardar el estado de cada unidad
driver_status = {}

@app.route('/update_status', methods=['POST'])
def update_status():
    data = request.get_json()
    unidad = data.get('unidad')
    estado = data.get('estado')  # libre, en_viaje, pausa, fuera

    if not unidad or not estado:
        return jsonify({'status': 'error', 'msg': 'Faltan datos'}), 400

    # Guardar estado
    driver_status[unidad] = {
        'estado': estado,
        'timestamp': datetime.now().strftime('%H:%M')
    }

    print(f"✅ Estado actualizado: {unidad} → {estado}")
    return jsonify({'status': 'ok', 'unidad': unidad, 'estado': estado})

@app.route('/get_status')
def get_status():
    return jsonify(driver_status)

@app.route('/api/vehicles')
def get_vehicles():
    token = get_token()
    if not token:
        print("❌ No se pudo obtener token")
        return jsonify([]), 200  # Devuelve array vacío, no error

    url = f"{BASE_URL}/getdata"
    data = {
        'apikey': APIKEY,
        'token': token,
        'sensores': '1'
    }
    try:
        response = requests.post(url, data=data)
        print("📡 Status de getdata:", response.status_code)
        if response.status_code == 200:
            result = response.json()
            if result.get("status") == 200 and isinstance(result.get("data"), list):
                print("✅ Datos obtenidos correctamente")
                return jsonify(result["data"])  # Solo el array
        print("❌ Error en API:", response.text[:200])
    except Exception as e:
        print("💥 Excepción:", str(e))
    
    return jsonify([]), 200  # Si falla, devuelve array vacío

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)