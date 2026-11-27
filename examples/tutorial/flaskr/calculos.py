from flask import Blueprint
from flask import render_template
from flask import request

bp = Blueprint(
    "calculos",
    __name__,
    url_prefix="/calculos"
)


def calcular_irpf(salario):
    if salario <= 2259.20:
        return 0

    return salario * 0.075


def calcular_rescisao(salario, meses):
    return (salario / 12) * meses


@bp.route("/painel", methods=["GET", "POST"])
def painel():

    resultado_irpf = None
    resultado_rescisao = None

    if request.method == "POST":

        salario = float(request.form["salario"])

        resultado_irpf = calcular_irpf(salario)

        if "meses" in request.form and request.form["meses"]:

            meses = int(request.form["meses"])

            resultado_rescisao = calcular_rescisao(
                salario,
                meses
            )

    return render_template(
        "calculos/index.html",
        resultado_irpf=resultado_irpf,
        resultado_rescisao=resultado_rescisao
    )