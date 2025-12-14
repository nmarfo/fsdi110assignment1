from flask import Flask, jsonify , request
from http import HTTPStatus
app = Flask(__name__)

@app.route("/", methods=["GEt"])
def index():
    return "Welcome to Flask Framework"

@app.route("/user", methods=["GET"])
def get_user():

    user_information = {
        "name": "Nana",
        "role": "Student",
        "is_active": True,
        "favorite_technologies":["python", "django"]
    }
    return user_information, HTTPStatus.OK

#path paramerte
#is dynamic part of the url used to identify a specific item or resource iwthing an API.
@app.route("/greet/<string:name>")
def greet(name):
    return {"message": f"Hello {name}"}


#---------------------------PRODUCTS ---------------------------------------

products = [
  {
    "_id": 1,
    "title": "Nintendo Switch",
    "price": 299.99,
    "category": "Entertainment",
    "image": "https://picsum.photos/seed/1/300/300"
  },
  {
    "_id": 2,
    "title": "Smart Refrigerator",
    "price": 999.99,
    "category": "Kitchen",
    "image": "https://picsum.photos/seed/2/300/300"
  },
  {
    "_id": 3,
    "title": "Bluetooth Speaker",
    "price": 79.99,
    "category": "Electronics",
    "image": "https://picsum.photos/seed/3/300/300"
  }
]


from flask import Flask, jsonify
from http import HTTPStatus

app = Flask(__name__)

# Sample coupons list
coupons = [
    {"_id": 1, "code": "WELCOME10", "discount": 10},
    {"_id": 2, "code": "SPOOKY25", "discount": 25},
    {"_id": 3, "code": "VIP50", "discount": 50}
]
#Assingment number 1
#1 GET /api/coupons → returns all coupons
@app.route("/api/coupons", methods=["GET"])
def get_coupons():
    return ({
        "success": True,
        "message": "Coupons retrieved successfully",
        "data": coupons
    }), HTTPStatus.OK

#2 GET /api/coupons/count → returns number of coupons
@app.route("/api/coupons/count", methods=["GET"])
def get_coupon_count():
    return ({
        "success": True,
        "message": "Coupon count retrieved successfully",
        "count": len(coupons)
    }), HTTPStatus.OK

# GET /api/products endpooint that return a list of products
@app.route("/api/products", methods=["GET"])
def get_products():
    return jsonify({
        "success":True,
        "message": "Products retrieved successfully",
        "data": products
        }), HTTPStatus.OK

# GET /api/products/2
    
@app.route("/api/products/<int:product_id>", methods=["GET"])
def get_product_by_id(product_id):
    for product in products:
        if product["_id"] == product_id:
            return jsonify({
                "success": True,
                "message": "Product retrieved successfully",
                "data": product
            }), HTTPStatus.OK
    return jsonify({
        "success":False,
        "message": "Product not found"

    }) ,HTTPStatus.NOT_FOUND


#POST /api/products
@app.route("/api/products", methods=["POST"])
def create_product():
    print(request.get_json())
    new_product = request.get_json()
    products.append(new_product)
    return jsonify({
        "success": True,
        "message": "Product successfully created",
        "data": new_product
    }), HTTPStatus.CREATED

@app.route("/api/coupons", methods=["POST"])
def create_coupon():
    new_coupon = request.get_json()
    print(new_coupon["discount"])
    if new_coupon["discount"] > 50:
        return "Coupon not allowed"
    return "Coupon created successfully" 
 
 #DELETE /api/products/2
@app.route("/api/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    for index, product in enumerate(products):
        if product["_id"] == product_id:
            products.pop(index)
            return jsonify({
        "success": True,
        "message": "Product deletedsuccessfully ",
        
    }), HTTPStatus.OK
    return jsonify({
        "success": False,
        "message": "Product Not Found"
    }), HTTPStatus.NOT_FOUND #404

#PUT /api/products/2
@app.route("/api/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    data = request.get_json()

    for product in products:
        if product["_id"] == product_id:
            product["title"] = data["title"]
            product["price"] = data["price"]
            product["category"] = data["category"]
            product["image"] = data["image"]
            return jsonify({
                "success": True,
                "message": "Product updated successfully",
                "data": data
            }), HTTPStatus.OK #200

    return jsonify({
                "success": False,
                "message": "Product not found",
                "data": data
            }), HTTPStatus.NOT_FOUND.OK #404
  

if __name__ == "__main__":
    app.run(debug=True)


