#!/usr/bin/env python3
"""Busca combinaciones de medidas completas a partir del inventario de Veril."""
import argparse
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re

parser = argparse.ArgumentParser(description='Combina las medidas disponibles de Veril, en mL.')
parser.add_argument('cantidad', help='Volumen deseado en mL, por ejemplo 262,5')
args = parser.parse_args()
try:
    objetivo = Decimal(args.cantidad.replace(',', '.'))
    if not objetivo.is_finite() or objetivo < 0 or objetivo > 10000:
        raise ValueError
except (InvalidOperation, ValueError):
    parser.error('Indica un volumen entre 0 y 10.000 mL.')

ficha = Path(__file__).resolve().parents[3] / 'quimica/medicion/cazos-y-cucharas-medidoras/cazos-y-cucharas-medidoras-unidad.md'
texto = ficha.read_text(encoding='utf-8')
valores = [Decimal(x.replace(',', '.')) for x in re.findall(r'^\| [\d,]+ mL \| ([\d,]+) \|$', texto, flags=re.M)]
if not valores or any(v * 4 != (v * 4).to_integral_value() for v in valores):
    raise SystemExit('No se pudieron leer las capacidades en múltiplos de 0,25 mL.')
valores.sort(reverse=True)
medidas = [int(v * 4) for v in valores]
limite = int((objetivo * 4).to_integral_value(rounding='ROUND_CEILING')) + max(medidas)
mejor = [None] * (limite + 1)
mejor[0] = (0, None, None)
for i in range(1, limite + 1):
    for medida in medidas:
        if medida <= i and mejor[i-medida] is not None:
            count = mejor[i-medida][0] + 1
            if mejor[i] is None or count < mejor[i][0]:
                mejor[i] = (count, i-medida, medida)
solucion = min((i for i in range(limite + 1) if mejor[i] is not None), key=lambda i: (abs(Decimal(i)/4 - objetivo), mejor[i][0], Decimal(i)/4 > objetivo))
conteo = {}
i = solucion
while i:
    _, previo, medida = mejor[i]
    conteo[medida] = conteo.get(medida, 0) + 1
    i = previo

def fmt(n):
    return format(n.normalize(), 'f').replace('.', ',')

print(f'Objetivo: {fmt(objetivo)} mL')
print('Combinación: ' + (' + '.join(f'{cantidad} × {fmt(Decimal(medida)/4)} mL' for medida, cantidad in sorted(conteo.items(), reverse=True)) or 'ninguna'))
total = Decimal(solucion) / 4
print(f'Total: {fmt(total)} mL; diferencia: {fmt(total - objetivo)} mL; llenados: {mejor[solucion][0]}')
print('Capacidades nominales; puede reutilizarse cada medida.')
