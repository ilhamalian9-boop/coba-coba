from flask import Flask, jsonify, request

app = Flask(__name__)


class Node:
    """Gambaran class perangkat IoT Node."""
    def __init__(self, node_id, name, location, status):
        self.id = int(node_id)
        self.name = str(name)
        self.location = str(location)
        self.status = str(status)

    def to_dict(self):
        """Mengubah object Node menjadi dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "location": self.location,
            "status": self.status
        }


# Penyimpanan sementara (In-Memory)
nodes_storage = {
    1: Node(1, "Sensor Suhu Lab 2.9", "Gedung GKB", "active"),
    2: Node(2, "Sensor Kelembapan Kantin", "Kantin QB", "maintenance")
}


VALID_STATUS = [
    "active",
    "inactive",
    "maintenance"
]


@app.route('/nodes25782012', methods=['GET'])
def get_all_nodes():
    """Mengambil seluruh data node"""
    all_nodes = [node.to_dict() for node in nodes_storage.values()]
    return jsonify(all_nodes), 200


@app.route('/nodes25782012/<int:node_id>', methods=['GET'])
def get_node(node_id):
    """Mengambil node berdasarkan ID"""
    node = nodes_storage.get(node_id)
    if node:
        return jsonify({
            "OK": node.to_dict()
        }), 200
    else:
        return jsonify({
            "NOT FOUND": "ID tidak ditemukan"
        }), 404


@app.route('/nodes25782012', methods=['POST'])
def post_node():
    """Menambahkan Post node"""

    # Validasi jika body kosong
    data = request.get_json()
    if not data:
        return jsonify({
            "error": "Body JSON cacat (kosong)"
        }), 400

    required_fields = ["id", "name", "location", "status"]

    # Validasi field wajib
    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"Field '{field}' wajib diisi"
            }), 400

    node_id = data["id"]

    if node_id in nodes_storage:
        return jsonify({
            "error": "ID node sudah digunakan"
        }), 400

    if data["status"] not in VALID_STATUS:
        return jsonify({
            "error": (
                "Status hanya boleh "
                "active, inactive, atau maintenance"
            )
        }), 400

    new_node = Node(
            data["id"],
            data["name"],
            data["location"],
            data["status"]
    )

    nodes_storage[node_id] = new_node

    return jsonify({
        "Node berhasil ditambahkan": new_node.to_dict()
    }), 201


@app.route('/nodes25782012/<int:node_id>', methods=['PUT'])
def put_node(node_id):
    """Mengupdate data node berdasarkan ID"""
    node = nodes_storage.get(node_id)
    if not node:
        return jsonify({
            "error": "ID tidak ditemukan"
        }), 404

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Body JSON cacat (kosong)"
        }), 400

    if "name" in data:
        node.name = data["name"]

    if "location" in data:
        node.location = data["location"]

    if "status" in data:
        node.status = data["status"]

    return jsonify({
        "message": "ID berhasil diupdate",
        "node": node.to_dict()
    }), 200


@app.route('/nodes25782012/<int:node_id>', methods=['DELETE'])
def delete_node(node_id):
    """Menghapus node berdasarkan ID"""
    node = nodes_storage.get(node_id)
    if not node:
        return jsonify({
            "error": "ID tidak ditemukan"
        }), 404

    del nodes_storage[node_id]

    return '', 204


if __name__ == '__main__':
    app.run(debug=True, port=5012)
