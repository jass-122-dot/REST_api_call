What I implemented:

GET /foods to list all items (with an optional category filter)

GET /foods/<id> to fetch a single item

GET /foods/<id>/reviews to fetch reviews for a food

GET /foods/search?name= for case-insensitive partial search

POST /foods to add a new item, with validation for name and unique ID

PUT /foods/<id> to update an item

DELETE /foods/<id> to remove an item
