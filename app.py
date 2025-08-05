from flask import Flask, jsonify, request  # type: ignore
from products import products

app = Flask(__name__)

@app.route('/ping')
def ping():
  return jsonify({ "message": "Pong"})

@app.route('/products', methods=["GET"]) 
def getProducts():
  return jsonify({ "data": products })

@app.route('/products/<string:product_name>', methods=["GET"]) 
def getProduct(product_name):
    productFound = [product for product in products if product['name'] == product_name]
    if (len(productFound) > 0 ):
      return jsonify({ "data": productFound[0] })
    return jsonify({ "message": "Producto no encontrado." })

@app.route('/products', methods=["POST"]) 
def addProduct():
    new_product = {
      "name": request.json['name'],
      "price": request.json['price'],
      "quantity": request.json['quantity']
    }
    products.append(new_product)
    return jsonify({ "message": "Producto agregado correctamente." })

@app.route('/products/<string:product_name>', methods=['PUT'])
def editProduct(product_name):
  productFound = [product for product in products if product['name'] == product_name]
  if (len(productFound) > 0 ):
    productFound[0]['name'] = request.json['name']
    productFound[0]['price'] = request.json['price']
    productFound[0]['quantity'] = request.json['quantity']
    return jsonify({ "message": "Producto actualizado", "product": productFound[0] })
  return jsonify({ "message": "Producto no encontrado." })

@app.route('/products/<string:product_name>', methods=['DELETE'])
def deleteProduct(product_name):
  productFound = [product for product in products if product['name'] == product_name]
  if (len(productFound) > 0 ):
    products.remove(productFound[0])
    return jsonify({ "message": "Producto eliminado." })
  return jsonify({ "message": "Producto no encontrado." })

if __name__ == "__main__":
  app.run(debug=True, port=3000)