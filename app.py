'''this code will be work on raw JSON data and wil be used to create a food item and also to get the food item '''

from flask import Flask, app, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

#----------food_list--------------------------------------

foods = [
  {
    "id": 1001,
    "name": "Idly",
    "description": "A traditional South Indian steamed cake made from fermented rice and black lentils.",
    "price": 30,
    "category": "Breakfast",
    "ingredients": ["Rice", "Black Lentils", "Salt", "Water"],
    "calories": 150,
    "allergens": ["Gluten"]
  },
  {
    "id": 1002,
    "name": "Dosa",
    "description": "A thin, crispy South Indian pancake made from fermented rice and black lentils batter.",
    "price": 40,
    "category": "Breakfast",
    "ingredients": ["Rice", "Black Lentils", "Fenugreek Seeds", "Salt", "Water"],
    "calories": 200,
    "allergens": ["Gluten"]
  },
  {
    "id": 1003,
    "name": "Poori",
    "description": "A deep-fried South Indian bread made from unleavened wheat flour dough.",
    "price": 50,
    "category": "Breakfast",
    "ingredients": ["Wheat Flour", "Salt", "Water", "Oil"],
    "calories": 250,
    "allergens": []
  },
  {
    "id": 1004,
    "name": "Rice",
    "description": "Steamed rice, a staple for lunch.",
    "price": 50,
    "category": "Lunch",
    "ingredients": ["Rice", "Water"],
    "calories": 250,
    "allergens": []
  }
];
#-----reviews------------------------------------------------------------------------------------------------
reviews = [
  { "id": 1001, "foodId": 1001, "rating": 4.5, "comment": "Delicious dish!" },
  { "id": 1002, "foodId": 1001, "rating": 5, "comment": "Absolutely loved it!" },
  { "id": 1003, "foodId": 1002, "rating": 4, "comment": "Great taste!" },
  { "id": 1004, "foodId": 1004, "rating": 3.5, "comment": "Not bad, could be better." }
];

# ---------------- API ROUTES --------------------------------------------

@app.route('/foods', methods=['GET'])
def get_foods():
    category = request.args.get('category')
    if category:
        return jsonify(list(filter(lambda food: food['category'].lower() == category.lower())))
    return jsonify(foods) , 200

@app.route('/foods/<int:food_id>', methods=['GET'])
def specific_food(food_id):
    
    for food in foods:
        if food_id == food["id"]:
            return jsonify(food)
        return jsonify({"error":"we are not prepared for this food item"}), 404
    
@app.route('/foods/<int:food_id>/reviews', methods=['GET'])
def specific_foodReview(food_id):
    for review in reviews:
        if food_id == review["id"]:
            return jsonify(review)
        return jsonify({"error":"not available"}), 404
       
# create_A_new_food----------------------------------------

@app.route('/foods', methods=['POST'])
def createFood():
  new_food = request.get_json()
  if not new_food or not new_food.get('name'):
    return jsonify({"error": "enter a food name "}) , 400
  elif (not new_food.get('id')) or  any(int(new_food.get('id')) == f.get('id') for f in foods):
    return jsonify({"error": "enter a unique food id "}), 400
  else:
    foods.append(new_food)
    return "successfully created a new food item in menu" , 201
  
#update_existing_fooditems------------------------------------------------------

@app.route('/foods/<int:food_id>', methods=['PUT'])
def update_food(food_id):
  updated_food = request.get_json()
  for food in foods:
    if food['id'] == food_id: # or food['name'] == updated_food.get('name'):
      food.update(updated_food)
      return "succefully updated the food item" , 200
  return jsonify({"error": "food item not found"}), 404

#deleteFoodItem------------------------------------------------

@app.route('/foods/<int:food_id>', methods=['DELETE'])
def deleteFood(food_id):
    for food in foods:
      if food['id'] == food_id:
        foods.remove(food)
        return "successfully deleted the food item" , 200
    return jsonify({"error": "food item not found"}), 404
  
if __name__ == '__main__':
  app.run(port=3000, debug=True)