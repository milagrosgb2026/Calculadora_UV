from flask import Flask , request

app=Flask(__name__)


@app.route("/")
def home():
    return '''

<h1> Aplicación Calculadora </h1>

<p> Opciones disponibles: </p>


<ul>
    <li>
        <a href="/suma?a=8&b=12"> 
            Suma 
        </a>
    </li>
    <li> 
    <a href="/resta?num1=10&num2=5">
        Resta 
        </a>
    </li>
    <li> <a href="/multiplicacion?n1=10&n2=5">
        Multiplicación 
        </a>
        </li>
    <li> <a href="/division?n1=7&n2=3">
        División 
        </a>
    </li>

    
</ul>

'''



#Esta es una ruta adicional en la aplicación
@app.route("/suma")
def ruta_suma():
    a=request.args.get("a", type=float)
    b=request.args.get("b", type=float)
    resultado= a + b
    return f'''
"La suma de los números {a} y {b} es:{resultado}"
<a href="/"> Volver al Home </a>
'''


@app.route("/resta")
def ruta_resta():
    num1=request.args.get("num1" , type=float)
    num2=request.args.get("num2" , type=float)
    resultado= num1 - num2
    return f"La resta de {num1} y {num2} es:{resultado}"


@app.route("/multiplicacion")
def ruta_multiplicacion():
    n1=request.args.get("n1" , type=float)
    n2=request.args.get("n2" , type=float)
    resultado= n1 * n2
    return f"La multiplicación de los números {n1} y {n2} es:{resultado}"


@app.route("/division")
def ruta_division():
    n1=request.args.get("n1" , type=float)
    n2=request.args.get("n2" , type=float)
    resultado= n1 / n2 #COMPLETAR
    return f"La División de los números {n1} y {n2} es:{resultado}"

#Esto nos permite actualizar rapidamente los cambios
if __name__=="__main__":
    app.run(debug=True)
