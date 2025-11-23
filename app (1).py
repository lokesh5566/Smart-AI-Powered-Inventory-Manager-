from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Initialize SQLite database
def init_db():
    conn = sqlite3.connect('inventory.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS inventory 
                 (id INTEGER PRIMARY KEY, name TEXT, quantity INTEGER)''')
    # Add some sample data if table is empty
    c.execute("INSERT OR IGNORE INTO inventory (id, name, quantity) VALUES (1, 'Laptop', 10)")
    c.execute("INSERT OR IGNORE INTO inventory (id, name, quantity) VALUES (2, 'Mouse', 50)")
    conn.commit()
    conn.close()

# Home route
@app.route('/')
def index():
    conn = sqlite3.connect('inventory.db')
    c = conn.cursor()
    c.execute("SELECT * FROM inventory")
    items = c.fetchall()
    conn.close()
    return render_template('index.html', items=items)

# Add item to inventory
@app.route('/add', methods=['POST'])
def add_item():
    name = request.form['name']
    quantity = int(request.form['quantity'])
    conn = sqlite3.connect('inventory.db')
    c = conn.cursor()
    c.execute("INSERT INTO inventory (name, quantity) VALUES (?, ?)", (name, quantity))
    conn.commit()
    conn.close()
    return jsonify({'status': 'success'})

# Chatbot endpoint
@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json['message'].lower()
    conn = sqlite3.connect('inventory.db')
    c = conn.cursor()
    
    # Simple rule-based chatbot responses
    if 'stock' in user_message or 'quantity' in user_message:
        item_name = user_message.split()[-1]  # Assumes item name is last word
        c.execute("SELECT quantity FROM inventory WHERE name=?", (item_name,))
        result = c.fetchone()
        if result:
            response = f"The stock for {item_name} is {result[0]}."
        else:
            response = f"Sorry, {item_name} is not in the inventory."
    elif 'add' in user_message:
        response = "Please use the form to add an item."
    else:
        response = "I can help with inventory queries! Ask about stock or adding items."
    
    conn.close()
    return jsonify({'response': response})

if __name__ == '__main__':
    init_db()
    app.run(debug=True)