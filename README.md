# Práctica 6: Implementación del Protocolo HTTP en Raspberry Pi Zero

### Universidad Autónoma de Campeche - Facultad de Ingeniería
**Asignatura:** Sistemas Embebidos  
**Equipo:** 
- Gabriel Chi Vidal
- Alessandro Novelo Diaz
- Angel Antonio Perez Reyes
- Mauricio Sonda Cahuich 
- Jose Interian

---

## 1. Funcionamiento del Código

Este proyecto implementa una API RESTful utilizando el micro-framework **Flask** en Python para gestionar sensores. El sistema cumple con las especificaciones técnicas requeridas, manejando los métodos HTTP para la creación y eliminación de recursos.

### Características Principales:
* **Almacenamiento:** Se utiliza una estructura en memoria para gestionar los sensores.
* **Método POST (Crear):**
    * [cite_start]Procesa peticiones en formato JSON.
    * [cite_start]Valida campos obligatorios (`sensor_id`, `name`, `value`) y sus tipos de datos.
    * [cite_start]Genera marcas de tiempo automáticas (`created_at`).
    * [cite_start]Retorna código `201 Created` si la operación es exitosa[.
* **Método DELETE (Eliminar):**
    * [cite_start]Busca el recurso por su identificador en la URL.
    * [cite_start]Retorna `200 OK` junto con un JSON de confirmación si el sensor existe y es eliminado.
    * [cite_start]Retorna `404 Not Found` si el ID no existe.

---

## 2. Guía de Pruebas (Ejemplos)

A continuación se detallan los comandos para probar los dos métodos implementados.

### A. MÉTODO POST (Agregar un Sensor)
Este comando envía los datos del sensor al servidor. Si es exitoso, recibirás una confirmación con los datos guardados.

* **Comando para terminal:**
    ```bash
    curl -X POST http://localhost:5000/api/sensors \
      -H "Content-Type: application/json" \
      -d '{"sensor_id": "01", "name": "Sensor Temperatura", "value": 25.4, "unit": "Celsius", "location": "Laboratorio"}'
    ```

* **Respuesta esperada:**
    Un JSON con el mensaje "Recurso creado exitosamente" y los datos del sensor incluyendo la fecha de creación.

---

### B. MÉTODO DELETE (Eliminar un Sensor)
Este comando elimina el sensor que acabamos de crear (ID "01").

* **Comando para terminal:**
    ```bash
    curl -X DELETE http://localhost:5000/api/sensors/01
    ```

* **Respuesta esperada:**
    ```json
    {
      "deleted_id": "01",
      "message": "Recurso eliminado exitosamente",
      "timestamp": "2025-11-22T..."
    }
    ```

---

## 3. Ejecución

Para iniciar el servidor en la Raspberry Pi:

```bash
python app.py