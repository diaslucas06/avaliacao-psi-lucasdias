from flask import Flask, render_template, request

from dados import faixas
from radio import minutos_restantes
from radio import registrar

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def painel():
    aviso = None

    if request.method == "POST":
        # Substitua a resposta provisória. Revise também o restante da rota.
        codigo = request.form.get('codigo', '')
        aviso = registrar(faixas, codigo)
        minutos = minutos_restantes(faixas)

    minutos = minutos_restantes(faixas)
    return render_template("painel.html", faixas=faixas, minutos=minutos, aviso=aviso)


if __name__ == "__main__":
    app.run()
