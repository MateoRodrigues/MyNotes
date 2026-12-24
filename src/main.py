import tkinter as tk
from pathlib import Path

from rich.traceback import install

from caixa_texto import CaixaTexto
from menu.menu import Menu

install()

class App(tk.Tk):
    def __init__(self, screenName = None, baseName = None, className = "MyNotes", useTk = True, sync = False, use = None):
        super().__init__(screenName, baseName, className, useTk, sync, use)
        # Tamanho da janela
        self.geometry("1000x500")
        # Configurando o ícone
        self.caminho_icone = Path(__file__).parent/"assets"/"icone de Bloco de Notas Amarelo.png"
        self.icon = tk.PhotoImage(file=str(self.caminho_icone))
        self.iconphoto(True, self.icon)
        # Configurando elementos da janela
        self.caixa_texto = CaixaTexto(self)
        self.menu = Menu(self, caixa_texto=self.caixa_texto)
        # Ordenando a página
        self.config(menu=self.menu)
        self.caixa_texto.pack(side=tk.BOTTOM, expand=True, fill="both")
       




def main():
    app = App()
    app.mainloop()

if __name__ == '__main__':
    main()

