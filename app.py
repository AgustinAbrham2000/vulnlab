from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return "<h1>VulnLab</h1><p>Mi laboratorio de vulnerabilidades web</p>"
@app.route("/about")
def about():
    return "<h1>Acerca de VulnLab</h1><p>Proyecto de portafolio - AppSec</p>"
@app.route("/usuario/<nombre>")
def usuario(nombre):
    return f"<h1>Perfil de {nombre}</h1><p>Bienvenido a VulnLab, {nombre}</p>"
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0",port=5000)
