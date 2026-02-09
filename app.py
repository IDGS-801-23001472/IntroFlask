from flask import Flask, render_template, request
from flask import flash
from flask_wtf.csrf import CSRFProtect

import forms

app = Flask(__name__)
app.secret_key='clave secreta'

csrf=CSRFProtect()

@app.route("/")
def index():
    titulo="Flask IDGS801"
    lista=["Juan","Mario","Pedro","Dario"]
    return render_template("index.html",titulo=titulo,lista=lista)

@app.route("/operasBas", methods=["GET","POST"])
def operasBas():
    n1=0
    n2=0
    res=0
    if request.method=='POST':
        n1=request.form.get('n1')
        n2=request.form.get('n2')
        res=float(n1)+float(n2)
    return render_template("operasBas.html", n1=n1, n2=n2, res=res)

@app.route("/resultado", methods=["GET","POST"])
def resultado():
    n1=request.form.get('n1')
    n2=request.form.get('n2')
    tem=float(n1)+float(n2)
    return f"La suma es: {tem}"

@app.route("/alumnos")
def alumnos():
    return render_template("alumnos.html")

@app.route("/usuarios", methods=["GET","POST"])
def usuarios():
    mat=0
    nom=''
    apa=''
    ama=''
    email=''
    usuarios_class=forms.UserForm(request.form)
    if request.method=='POST' and usuarios_class.validate():
        mat=usuarios_class.matricula.data
        nom=usuarios_class.nombre.data
        apa=usuarios_class.apaterno.data
        ama=usuarios_class.amaterno.data
        email=usuarios_class.correo.data
        mensaje='Bienvenido {}'.format(nom)
        flash(mensaje)
    return render_template("usuarios.html", form=usuarios_class, mat=mat, nom=nom, apa=apa, ama=ama, email=email)

@app.route("/hola")
def hola():
    return "Hola, Mundo!"

@app.route("/user/<string:user>")
def user(user):
    return f"Hello, {user}!"

@app.route("/numero/<int:n>")
def numero(n):
    return f"<h1>El número es {n}</h1>"

@app.route("/user/<string:id>/<string:username>")
def username(id,username):
    return f"<h1>¡Hola, {username}! Tu ID es {id}"

@app.route("/default/<string:param>")
def suma(n1,n2):
    return f"<h1>La suma es {n1+n2}"

@app.route("/default/")
@app.route("/default/<string:param>>")
def func(param = "juan"):
    return f"<h1>¡Hola, {param}!</h1>"

@app.route("/operas")
def operas():
    return '''
        <form>
        <label for="name>Name:</label>
        <input type="text" id="name" name="name" required>
        </br>
        <label for="name">apaterno:</label>
        <input type="text" id="name" name="name" required>
        </form>
'''
@app.route("/distancia", methods=["GET","POST"])
def distancia():
    x1 = 0
    y1 = 0
    x2 = 0
    y2 = 0
    resultado = 0
    if request.method == "POST":
         x1 = float(request.form.get("x1"))
         y1 = float(request.form.get("y1")) 
         x2 = float(request.form.get("x2")) 
         y2 = float(request.form.get("y2")) 
         resultado = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    return render_template("distancia.html", resultado=resultado)

@app.route("/cinepolis", methods=["GET", "POST"])
def cinepolis():
    total = None
    error = None
    precio_boleto = 12000
    max_boletos = 7

    if request.method == "POST":
        nombre = (request.form.get("nombre") or "").strip()
        try:
            compradores = int(request.form.get("compradores", "0"))
            boletos = int(request.form.get("boletos", "0"))
        except ValueError:
            compradores = 0
            boletos = 0

        tarjeta = request.form.get("tarjeta", "no")

        if boletos > compradores * max_boletos:
            error = f"No puedes comprar más de {max_boletos} boletos por persona."
        else:
            total = boletos * precio_boleto

            if boletos > 5:
                total *= 0.85
            elif 3 <= boletos <= 5:
                total *= 0.90

            if tarjeta == "si":
                total *= 0.90

            total = round(total, 2)

    return render_template("cinepolis.html", total=total, error=error)

if __name__ == "__main__":
    csrf.init_app(app)
    app.run(debug=True)