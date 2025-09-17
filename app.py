from flask import Flask, jsonify, request

app = Flask(__name__)

# Lista inicial de productos
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

# Ruta /
@app.route('/')
def inicio():
    return 'Bienvenido al sistema de productos.'

# Ruta /acerca
@app.route('/acerca')
def acerca():
    return jsonify({
        "aplicacion": "GESTION DE PRODUCTGOS ",
        "version": 1.0,
        "autor": "RODRIGO WALTER HERRERA CALLIZAYA"
    })

# Ruta /productos (GET)
@app.route('/productos', methods=['GET'])
def obtener_productos():
    return jsonify(productos)

# Ruta /productos/<id> (GET)
@app.route('/productos/<int:id>', methods=['GET'])
def obtener_producto(id):
    producto = next((p for p in productos if p['id'] == id), None)
    if producto:
        return jsonify(producto)
    return jsonify({"error": "Producto no encontrado"}), 404

# Ruta /productos (POST)
@app.route('/productos', methods=['POST'])
def agregar_producto():
    nuevo = request.get_json()
    nuevo_id = max([p['id'] for p in productos]) + 1 if productos else 1
    nuevo['id'] = nuevo_id
    productos.append(nuevo)
    return jsonify({"mensaje": "Producto agregado correctamente"})

# Ruta /productos/<id> (DELETE)
@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    global productos
    producto = next((p for p in productos if p['id'] == id), None)
    if producto:
        productos = [p for p in productos if p['id'] != id]
        return jsonify({"mensaje": "Producto eliminado correctamente"})
    return jsonify({"error": "Producto no encontrado"}), 404

if __name__ == '__main__':
    app.run(debug=True)



