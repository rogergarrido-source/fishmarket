from flask import Flask, request, jsonify
from flask_cors import CORS
import pyodbc
import bcrypt

app = Flask(__name__)
CORS(app)  # Permite peticiones desde Flutter

# Configuración Azure SQL
server = 'fishmarketserver.database.windows.net'
database = 'usuarios'
username = 'administrador'
password = 'Rgradmin0'
driver = '{ODBC Driver 18 for SQL Server}'

conn = pyodbc.connect(f'DRIVER={driver};SERVER={server};DATABASE={database};UID={username};PWD={password}')

@app.route('/login', methods=['POST'])
def login():
    try:
        data = request.json
        user = data.get('username')
        pwd = data.get('password')

        if not user or not pwd:
            return jsonify({"status": "error", "message": "Faltan datos"}), 400

        cursor = conn.cursor()
        cursor.execute("SELECT password_hash FROM Usuarios WHERE username=?", (user,))
        row = cursor.fetchone()

        if row:
            stored_hash = row[0]
            # Verificar contraseña
            if bcrypt.checkpw(pwd.encode('utf-8'), stored_hash.encode('utf-8')):
                return jsonify({"status": "ok", "message": "Login exitoso"}), 200
            else:
                return jsonify({"status": "error", "message": "Contraseña incorrecta"}), 401
        else:
            return jsonify({"status": "error", "message": "Usuario no encontrado"}), 404
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# Endpoint para registrar usuarios (opcional)
@app.route('/register', methods=['POST'])
def register():
    try:
        data = request.json
        user = data.get('username')
        pwd = data.get('password')

        if not user or not pwd:
            return jsonify({"status": "error", "message": "Faltan datos"}), 400

        # Crear hash de contraseña
        hashed = bcrypt.hashpw(pwd.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        cursor = conn.cursor()
        cursor.execute("INSERT INTO Usuarios (username, password_hash) VALUES (?, ?)", (user, hashed))
        conn.commit()
        return jsonify({"status": "ok", "message": "Usuario registrado"}), 201
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
