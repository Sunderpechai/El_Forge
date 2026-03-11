from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime
import json

app = Flask(__name__)
CORS(app)

MACHINES = [
    {"id": "ibh-1", "name": "IBH 550KW", "departmentId": "dept-forging", "subType": "IBH", "status": "Running", "product": "SHAFT", "customer": "TOYOTA", "rowNumber": 1},
    {"id": "press-1", "name": "2500T Press", "departmentId": "dept-forging", "subType": "Press", "status": "Running", "product": "CRANK", "customer": "HYUNDAI", "rowNumber": 1},
    {"id": "trimming-1", "name": "Trimming 400 TON", "departmentId": "dept-forging", "subType": "Trimming", "status": "Running", "product": "AXLE", "customer": "TATA", "rowNumber": 1},
    
    {"id": "ibh-2", "name": "IBH 400KW", "departmentId": "dept-forging", "subType": "IBH", "status": "Running", "product": "HUB", "customer": "MAHINDRA", "rowNumber": 2},
    {"id": "press-2", "name": "1600T Press", "departmentId": "dept-forging", "subType": "Press", "status": "Running", "product": "FLANGE", "customer": "MARUTI", "rowNumber": 2},
    {"id": "trimming-2", "name": "Trimming 400 TON", "departmentId": "dept-forging", "subType": "Trimming", "status": "Running", "product": "GEAR BOX", "customer": "FORD", "rowNumber": 2},
    
    {"id": "ibh-3", "name": "IBH 350KW", "departmentId": "dept-forging", "subType": "IBH", "status": "Running", "product": "SHAFT", "customer": "TATA", "rowNumber": 3},
    {"id": "press-3", "name": "1600T Press", "departmentId": "dept-forging", "subType": "Press", "status": "Running", "product": "CRANK", "customer": "HYUNDAI", "rowNumber": 3},
    {"id": "trimming-3", "name": "Trimming 315 TON", "departmentId": "dept-forging", "subType": "Trimming", "status": "Running", "product": "AXLE", "customer": "MARUTI", "rowNumber": 3},
    
    {"id": "ibh-4", "name": "IBH 250KW", "departmentId": "dept-forging", "subType": "IBH", "status": "Running", "product": "HUB", "customer": "TOYOTA", "rowNumber": 4},
    {"id": "press-4", "name": "1000T Press", "departmentId": "dept-forging", "subType": "Press", "status": "Running", "product": "FLANGE", "customer": "MAHINDRA", "rowNumber": 4},
    {"id": "trimming-4", "name": "Trimming 315 TON", "departmentId": "dept-forging", "subType": "Trimming", "status": "Running", "product": "GEAR BOX", "customer": "FORD", "rowNumber": 4},
    
    {"id": "ibh-5", "name": "IBH 250KW", "departmentId": "dept-forging", "subType": "IBH", "status": "Running", "product": "SHAFT", "customer": "TATA", "rowNumber": 5},
    {"id": "press-5", "name": "1000T Press", "departmentId": "dept-forging", "subType": "Press", "status": "Running", "product": "CRANK", "customer": "HYUNDAI", "rowNumber": 5},
    {"id": "trimming-5", "name": "Trimming 315 TON", "departmentId": "dept-forging", "subType": "Trimming", "status": "Running", "product": "AXLE", "customer": "MARUTI", "rowNumber": 5},
    
    {"id": "ibh-6", "name": "IBH 250KW", "departmentId": "dept-forging", "subType": "IBH", "status": "Running", "product": "HUB", "customer": "TOYOTA", "rowNumber": 6},
    {"id": "press-6", "name": "1000T Press", "departmentId": "dept-forging", "subType": "Press", "status": "Running", "product": "FLANGE", "customer": "MAHINDRA", "rowNumber": 6},
    {"id": "trimming-6", "name": "Trimming 315 TON", "departmentId": "dept-forging", "subType": "Trimming", "status": "Running", "product": "GEAR BOX", "customer": "FORD", "rowNumber": 6},
    
    {"id": "raw-1", "name": "Shearing Machine 250 T", "departmentId": "dept-raw", "status": "Running", "product": "SHAFT", "customer": "TATA"},
    {"id": "raw-2", "name": "Shearing Machine 250 T", "departmentId": "dept-raw", "status": "Tool Repair", "product": "AXLE", "customer": "MARUTI"},
    {"id": "raw-3", "name": "Shearing Machine 250 T", "departmentId": "dept-raw", "status": "Breakdown", "product": "HUB", "customer": "HYUNDAI"},
    {"id": "raw-4", "name": "Circular Sawing 80 D", "departmentId": "dept-raw", "status": "Running", "product": "FLANGE", "customer": "MAHINDRA"},
    
    {"id": "ht-1", "name": "Heat Treatment", "departmentId": "dept-ht", "subType": "HT", "status": "Running", "product": "SHAFT", "customer": "TOYOTA"},
    {"id": "ht-2", "name": "Heat Treatment", "departmentId": "dept-ht", "subType": "HT", "status": "Running", "product": "CRANK", "customer": "FORD"},
    {"id": "sb-1", "name": "Shot Blasting (DISA)", "departmentId": "dept-ht", "subType": "SB", "status": "Running", "product": "GEAR BOX", "customer": "TATA"},
    {"id": "sb-2", "name": "Shot Blasting", "departmentId": "dept-ht", "subType": "SB", "status": "Running", "product": "AXLE", "customer": "HYUNDAI"},
    {"id": "mpi-1", "name": "MPI Machine", "departmentId": "dept-ht", "subType": "MPI", "status": "Running", "product": "HUB", "customer": "MARUTI"},
    {"id": "mpi-2", "name": "MPI Machine", "departmentId": "dept-ht", "subType": "MPI", "status": "Running", "product": "FLANGE", "customer": "TOYOTA"},
    {"id": "mpi-3", "name": "MPI Machine", "departmentId": "dept-ht", "subType": "MPI", "status": "Running", "product": "CRANK", "customer": "MAHINDRA"},
    {"id": "mpi-4", "name": "MPI Machine", "departmentId": "dept-ht", "subType": "MPI", "status": "Running", "product": "SHAFT", "customer": "TATA"},
]

machine_data = {m["id"]: m for m in MACHINES}

@app.route("/api/machines", methods=["GET"])
def get_machines():
    return jsonify(list(machine_data.values()))

@app.route("/api/machines/<machine_id>", methods=["GET"])
def get_machine(machine_id):
    machine = machine_data.get(machine_id)
    if machine:
        return jsonify(machine)
    return jsonify({"error": "Machine not found"}), 404

@app.route("/api/machines/<machine_id>", methods=["PUT"])
def update_machine(machine_id):
    if machine_id not in machine_data:
        return jsonify({"error": "Machine not found"}), 404
    
    data = request.get_json()
    machine_data[machine_id].update({
        "status": data.get("status", machine_data[machine_id]["status"]),
        "product": data.get("product", machine_data[machine_id]["product"]),
        "customer": data.get("customer", machine_data[machine_id]["customer"]),
        "lastUpdated": datetime.now().isoformat()
    })
    
    return jsonify(machine_data[machine_id])

@app.route("/")
def index():
    from flask import render_template
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
