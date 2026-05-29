from flask import Flask,jsonify
from flask_cors import CORS

app=Flask(__name__)

CORS(app)

usuarios=[
    {
        "nome":"João",
        "email":"joao@gmail.com",
        "telefone":"14999999999"
    },
    {
        "nome":"Maria",
        "email":"maria@gmail.com",
        "telefone":"14988888888"
    },
    {
        "nome":"José",
        "email":"14977777777",
        "telefone":"14977777777"
    }
]


@app.route("/usuarios", methods=["GET"])
def buscar_usuarios():

    return jsonify(usuarios)


if __name__=="__main__":
    app.run(debug=True)