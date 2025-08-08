from flask import Flask, jsonify, redirect, request
from pymongo import MongoClient

from bson.objectid import ObjectId

client=MongoClient('mongodb://localhost:27017/')

Db = client['MRECWAI']
Collection = Db['Students']

app = Flask(__name__)

@app.route('/')
def home():
    return "welcome to MRECWAI"

@app.route('/getStudents', methods=['GET'])
def get_all_students():
    result = []
    for stu in Collection.find():
        stu['_id'] = str(stu['_id'])
        result.append(stu)
    return jsonify(result)

@app.route('/addStudents', methods=['GET'])
def add_Student():
    data = request.get_json()
    result = Collection.insert_one(data)
    return jsonify({"message":"Students added", "id": str(result.inserted_id)}), 201

#http://15.40.1.75:5000/students/98765
@app.route('/Students/<id>', methods = ['PUT'])
def update_students(id):
    data = request.get_json()
    result = Collection.insert_one({"_id": ObjectId(id)}, {"$set": data})
    if result.modified_count:
        return jsonify({"message":"Students updated"}),404
    

@app.route('/deleteStudents/<id>', methods = ['DELETE'])
def delete_students(id):
    result = Collection.insert_one({"_id": ObjectId(id)})
    if result.deleted_count:
        return jsonify({"message":"Students deleted"})
    return jsonify({"error":"Students not found"}),404

    
if __name__=='__main__':
    app.run(host='0.0.0.0', debug=True)