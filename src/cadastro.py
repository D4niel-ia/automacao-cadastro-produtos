import pandas as pd
import pyautogui
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "produtos.csv"

df = pd.read_csv(CSV_PATH)
print(df.head())  # visualizar os primeiros produtos
print(df.info())  # visualizar as informações produtos


# Abrir navegador e logar manualmente antes (ou automatizar login também)
time.sleep(5)  # tempo para você entrar no sistema

for linha in df.index:
    codigo = df.loc[linha, "codigo"]
    marca = df.loc[linha, "marca"]
    tipo = df.loc[linha, "tipo"]
    preco = df.loc[linha, "preco_unitario"]
    custo = df.loc[linha, "custo"]
    obs = df.loc[linha, "observacao"]

    # Exemplo de automação preenchendo os campos
    pyautogui.click(x=500, y=400)  # posição campo código
    pyautogui.write(str(codigo))
    pyautogui.press("tab")

    pyautogui.write(marca)
    pyautogui.press("tab")

    pyautogui.write(tipo)
    pyautogui.press("tab")

    pyautogui.write(str(preco))
    pyautogui.press("tab")

    pyautogui.write(str(custo))
    pyautogui.press("tab")

    pyautogui.write(str(obs))
    pyautogui.press("tab")

    pyautogui.press("enter")  # enviar cadastro

    time.sleep(1)  # pequena pausa entre cadastros
