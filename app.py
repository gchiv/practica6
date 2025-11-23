from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

sensors_db = []

# --- MÉTODO POST: Creación de recursos  ---
@app.route('/api/sensors', methods=['POST'])  
def create_sensor():
    data = request.get_json()
    
    if not data:
        return jsonify({"error": "Cuerpo de petición invalido o faltante"}), 400

    required_fields = ['sensor_id', 'name', 'value']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Falta el campo obligatorio: {field}"}), 400 # 

    if not isinstance(data['sensor_id'], str) or not isinstance(data['name'], str):
        return jsonify({"error": "sensor_id y name deben ser cadenas de texto (strings)"}), 400
    
    if not isinstance(data['value'], (int, float)):
        return jsonify({"error": "value debe ser numérico"}), 400

    for sensor in sensors_db:
        if sensor['sensor_id'] == data['sensor_id']:
            return jsonify({"error": "El sensor_id ya existe"}), 400

    current_time = datetime.now().isoformat()
    
    new_sensor = {
        "sensor_id": data['sensor_id'],
        "name": data['name'],
        "value": data['value'],
        "unit": data.get('unit', ''),
        "location": data.get('location', ''), 
        "created_at": current_time,
        "updated_at": current_time
    }

    sensors_db.append(new_sensor)

    response = {
        "message": "Recurso creado exitosamente",
        "sensor": new_sensor
    }
    return jsonify(response), 201


# --- MÉTODO DELETE: Eliminación de recursos  ---
@app.route('/api/sensors/<sensor_id>', methods=['DELETE'])
def delete_sensor(sensor_id):

    sensor_found = None
    for index, sensor in enumerate(sensors_db):
        if sensor['sensor_id'] == sensor_id:
            sensor_found = index
            break

    if sensor_found is None:
        return jsonify({"error": "El recurso especificado no existe"}), 404

    deleted_sensor = sensors_db.pop(sensor_found)

    response = {
        "message": "Recurso eliminado exitosamente", 
        "deleted_id": sensor_id,                    
        "timestamp": datetime.now().isoformat()     
    }
    
    return jsonify(response), 200 

if __name__ == '__main__':
    # Ejecutar en todas las interfaces para acceso en red local
    app.run(debug=True, host='0.0.0.0', port=5000)