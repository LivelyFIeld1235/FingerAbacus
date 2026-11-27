import random
import time
from time import sleep
import random
import tkinter as tk


def nums():
    return [random.randint(1, 9),1]
def choice():
    return [random.choice([10,20,30,40,50,60,70,80,90,23,85,95,65]),2]

def nums99():
    return [random.randint(1, 99),4]

def numpad():
    def generate_line():
        preset = random.choice(presets)

        values = {
            "a": random.randint(1, 99),
            "b": random.randint(1, 99),
            "c": random.randint(1, 99)
        }

        return preset.format(**values)
    presets = [
        "{a} + {b}",
        "{a} - {b}",
        "{a} * {b}",
        "{a} ÷ {b}",
        "{a} × {b}",
        "{a}% ",
        "{a} + {b} = {c}",
        "{a} × {b} = {c}",
        "α + β",
        "α - β",
        "ß + α",
        "λ × θ",
        "Θ = {a}°",
        "π × r²",
        "φ + θ = {a}°",
        "Σ({a})",
        "√{a}",
        "x + y = z",
        "A / B = {a}",
        "R = Σ({a})",
        "α × β = {a}",
        "θ + φ",
        "λ, θ, φ",
        "Δ = {a}",
        "Ω = {a}%",
        "∑ x = {a}",
        "∞ + {a}",
        "({a} + {b}) × {c}",
        "{a} : {b}",
        "{a} = {b} × {c}",
        "√({a} + {b})",
        "π = 3.14159",
        "Θ = 90° : α + β",
        "{a} × 3 + {b}",
        "{a} ÷ {b} = {c}",
        "x² + y² = {a}",
        "Δ + Σ = {a}",
        "α + β : Θ = 90°",
        "{a} * {b} + {c}",
        "({a} - {b}) ÷ {c}",
    ]
    return [generate_line(), 4]



while True:
#Counting finger abacus
    num = 2
    match num:
        case 1:
            print((nums()[0]))
            sleep(nums()[1])

        case 3:
            print(numpad()[0])
            sleep(numpad()[1])

        case 2:
            print(choice()[0])
            sleep(choice()[1])