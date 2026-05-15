from calculadoras.calculadoras import precoCombustivel
from analises.analises import analisarPrecoCombustivel

print("Calculadora Combustível")


precoLitroAlcool = float(input("Esreva o valor usando apenas numeros e ponto no lugar da vírgula e tecle ENTER:"))
precoLitroGasolina = float(input("Esreva o valor usando apenas numeros e ponto no lugar da vírgula e tecle ENTER:"))

precoCombustivel = precoCombustivel(precoLitroAlcool,precoLitroGasolina)

analisarPrecoCombustivel(precoCombustivel)