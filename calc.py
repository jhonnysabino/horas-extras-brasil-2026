#!/usr/bin/env python3
import sys

def calc(salario, horas, adicional):
    rate = salario / 220.0
    mult = 1.0 + adicional/100.0
    return rate, rate * horas * mult

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python3 calc.py <salario> <horas> [adicional=50]")
        sys.exit(1)
    salario = float(sys.argv[1])
    horas = float(sys.argv[2])
    adicional = float(sys.argv[3]) if len(sys.argv) > 3 else 50.0
    rate, valor = calc(salario, horas, adicional)
    print(f"Salário bruto: R$ {salario:,.2f}")
    print(f"Valor da hora: R$ {rate:,.2f}")
    print(f"Horas extras ({adicional:.0f}%): R$ {valor:,.2f}")
