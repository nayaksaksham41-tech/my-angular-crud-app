setx PATH "$env:PATH;C:\Program Files\Git\cmd"setx PATH "$env:PATH;C:\Program Files\Git\cmd"setx PATH "$env:PATH;C:\Program Files\Git\cmd"setx PATH "$env:PATH;C:\Program Files\Git\cmd"from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import uuid
from datetime import datetime
import os

app = Flask(__name__)

# SQLite Database Configuration
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'crud.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
CORS(app)

# Database Model
class Item(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

# Create tables
with app.app_context():
    db.create_all()

# CRUD Routes

@app.route('/', methods=['GET'])
def home():
    """Home endpoint - API info"""
    return jsonify({
        "message": "CRUD API is running with SQLite",
        "endpoints": {
            "GET /api/items": "Get all items",
            "GET /api/items/<id>": "Get a specific item",
            "POST /api/items": "Create a new item",
            "PUT /api/items/<id>": "Update an item",
            "DELETE /api/items/<id>": "Delete an item",
            "GET /api/health": "Health check"
        }
    }), 200

@app.route('/api/items', methods=['GET'])
def get_items():
    """Get all items"""
    items = Item.query.all()
    return jsonify([item.to_dict() for item in items]), 200

@app.route('/api/items/<item_id>', methods=['GET'])
def get_item(item_id):
    """Get a specific item"""
    item = Item.query.get(item_id)
    if item:
        return jsonify(item.to_dict()), 200
    return jsonify({"error": "Item not found"}), 404

@app.route('/api/items', methods=['POST'])
def create_item():
    """Create a new item"""
    data = request.get_json()
    
    if not data or 'name' not in data:
        return jsonify({"error": "Name is required"}), 400
    
    new_item = Item(
        name=data.get('name'),
        description=data.get('description', '')
    )
    
    db.session.add(new_item)
    db.session.commit()
    
    return jsonify(new_item.to_dict()), 201

@app.route('/api/items/<item_id>', methods=['PUT'])
def update_item(item_id):
    """Update an item"""
    item = Item.query.get(item_id)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    
    data = request.get_json()
    
    if 'name' in data:
        item.name = data['name']
    if 'description' in data:
        item.description = data['description']
    
    item.updated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify(item.to_dict()), 200

@app.route('/api/items/<item_id>', methods=['DELETE'])
def delete_item(item_id):
    """Delete an item"""
    item = Item.query.get(item_id)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    
    db.session.delete(item)
    db.session.commit()
    
    return jsonify(item.to_dict()), 200

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "ok", "database": "SQLite"}), 200

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000, use_reloader=False)
