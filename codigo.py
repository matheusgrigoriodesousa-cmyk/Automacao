from turtle import pd
import pyautogui
import time

# pyautogui.click clica
# pyautogui.write escreve
# pyautogui.press aperta tecla
# pyautogui.hotkey atalho

#passo 1 abrir o navegador e entrar no site

pyautogui.PAUSE = 0.5 # tempo de espera entre cada comando em letra maiuscula
Link = "https://www.youtube.com/" #criar uma variavel utilizar para importa sem colocar o link 

pyautogui.press("win") # falar o que voce quer clicar
pyautogui.write("chrome") # nome para escrever
pyautogui.press("enter") # para entrar no local


pyautogui.write(Link) # nome para escrever onde ir
pyautogui.press("enter") # para entrar no local

#passo 2 clicar na barra de pesquisa e pesquisar o video
time.sleep(5) # tempo para esperar o site carregar
pyautogui.click(x=968, y=186) # clicar na barra de pesquisa
pyautogui.write("david guetta play hard ") # escrever o que quer pesquisar
pyautogui.press("enter") # apertar enter para pesquisar

#passo 3 clicar no video
time.sleep(5) # tempo para esperar os resultados aparecerem
pyautogui.click(x=584, y=681) # clicar no video

#passo 4 clicar no play
time.sleep(5) # tempo para esperar o video carregar






