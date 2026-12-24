import tkinter as tk

from .arquivo import MenuArquivo
from .editar import MenuEditar
from .formatar import Formatar


class Menu(tk.Menu):
    def __init__(self, master=None, caixa_texto=None, fonte=None):
        # self.fonte_tupla = (fonte.actual()['family'], fonte.actual()['size'], 'bold')
        super().__init__(
            master,
            tearoff=0,
        )
        self.master = master
        #self.caixa_texto = caixa_texto
        menu_arquivo = MenuArquivo(self, caixa_texto=caixa_texto, pagina=master)
        menu_editar = MenuEditar(self, caixa_texto=caixa_texto, pagina=master)
        menu_formatar = Formatar(self, pagina=master)
        self.add_cascade(label="Arquivo", menu=menu_arquivo)
        self.add_cascade(label="Editar", menu=menu_editar)
        self.add_cascade(label="Formatar", menu=menu_formatar)