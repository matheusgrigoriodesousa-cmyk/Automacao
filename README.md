# Automação de Navegador no YouTube com PyAutoGUI

## Descrição
Este projeto é composto por scripts de automação desenvolvidos em Python que controlam o rato e o teclado para realizar tarefas repetitivas. O fluxo principal consiste em abrir o navegador Google Chrome, aceder ao YouTube, procurar por um videoclipe específico ("david guetta play hard ") e selecioná-lo para reprodução.

## Ficheiros do Projeto

* **`codigo.py`**: Este é o script principal que executa a automação. Ele utiliza a biblioteca `pyautogui` para efetuar os seguintes passos:
    * Abre o menu do Windows, digita "chrome" e prime a tecla Enter para iniciar o navegador.
    * Acede ao link "https://www.youtube.com/".
    * Aguarda pelo carregamento da página e clica na barra de pesquisa usando as coordenadas x=968, y=186.
    * Digita o termo de pesquisa, prime Enter e aguarda que os resultados surjam.
    * Clica no vídeo pretendido através das coordenadas x=584, y=681.

* **`auxiliar.py`**: Um script utilitário essencial para calibrar o projeto consoante a resolução do seu ecrã. O código possui um intervalo de espera de 10 segundos (`time.sleep(10)`) e, de seguida, exibe a posição atual (coordenadas X e Y) do cursor do rato.

## Tecnologias Utilizadas e Pré-requisitos
* **Python 3.x**
* **PyAutoGUI**: Biblioteca de automação multiplataforma.

Para instalar as dependências necessárias, execute o seguinte comando no seu terminal:
```bash
pip install pyautogui
