import ttkbootstrap as tb
from ttkbootstrap.constants import *
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ======= APP PRINCIPAL =======
class GestaoFinanceiraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("💎 Gestão Financeira Profissional")
        self.root.state('zoomed')  # Tela cheia
        self.root.resizable(True, True)

        self.salario = tb.DoubleVar()
        self.despesas = []
        self.saldo_acumulado = 0
        self.historico_saldo = []

        self.criar_interface_principal()

    def criar_interface_principal(self):
        # ======= SALÁRIO =======
        frame_salario = tb.Frame(self.root, padding=15, bootstyle=INFO)
        frame_salario.pack(fill=X, padx=10, pady=5)
        tb.Label(frame_salario, text="💵 Salário:", font=("Arial", 14, "bold"), bootstyle=INFO).pack(side=LEFT, padx=10)
        tb.Entry(frame_salario, textvariable=self.salario, width=25, bootstyle="info").pack(side=LEFT, padx=10)

        # ======= DESPESAS =======
        frame_despesas = tb.Labelframe(self.root, text="Adicionar Despesas", padding=15, bootstyle=PRIMARY)
        frame_despesas.pack(fill=X, padx=10, pady=5)
        tb.Label(frame_despesas, text="Nome da despesa:", font=("Arial", 11, "bold")).grid(row=0, column=0, padx=5, pady=5)
        self.nome_despesa = tb.Entry(frame_despesas, width=25, bootstyle="primary")
        self.nome_despesa.grid(row=0, column=1, padx=5, pady=5)
        tb.Label(frame_despesas, text="Valor (R$):", font=("Arial", 11, "bold")).grid(row=1, column=0, padx=5, pady=5)
        self.valor_despesa = tb.Entry(frame_despesas, width=20, bootstyle="primary")
        self.valor_despesa.grid(row=1, column=1, padx=5, pady=5)
        tb.Label(frame_despesas, text="Categoria:", font=("Arial", 11, "bold")).grid(row=0, column=2, padx=5, pady=5)
        self.categoria_var = tb.StringVar(value="Fixas")
        tb.Combobox(frame_despesas, textvariable=self.categoria_var, values=["Fixas", "Variáveis", "Extras"], width=15, bootstyle="info").grid(row=0, column=3, padx=5, pady=5)
        tb.Button(frame_despesas, text="➕ Adicionar", bootstyle=SUCCESS, width=15, command=self.adicionar_despesa).grid(row=0, column=4, rowspan=2, padx=10)

        # ======= LISTA =======
        frame_lista = tb.Labelframe(self.root, text="Despesas Cadastradas", padding=15, bootstyle=INFO)
        frame_lista.pack(fill=BOTH, expand=True, padx=10, pady=5)
        self.tree = tb.Treeview(frame_lista, columns=("nome","valor","categoria"), show="headings", height=12, bootstyle="info")
        self.tree.heading("nome", text="Nome")
        self.tree.heading("valor", text="Valor (R$)")
        self.tree.heading("categoria", text="Categoria")
        self.tree.column("nome", width=400)
        self.tree.column("valor", width=150, anchor="e")
        self.tree.column("categoria", width=150, anchor="center")
        self.tree.pack(fill=BOTH, expand=True)
        self.tree.tag_configure('oddrow', background="#f0f0f0")
        self.tree.tag_configure('evenrow', background="#d9edf7")

        # ======= BOTOES =======
        frame_botoes = tb.Frame(self.root, padding=15)
        frame_botoes.pack(fill=X)
        tb.Button(frame_botoes, text="📊 Calcular & Acumular Saldo", bootstyle=PRIMARY, width=30, command=self.calcular_saldo).pack(side=LEFT, padx=10)
        tb.Button(frame_botoes, text="🗑 Remover Selecionado", bootstyle=DANGER, width=30, command=self.remover_despesa).pack(side=LEFT, padx=10)

        # ======= GRÁFICOS =======
        frame_grafico = tb.Labelframe(self.root, text="Dashboard", padding=15, bootstyle=SECONDARY)
        frame_grafico.pack(fill=BOTH, expand=True, padx=10, pady=5)
        self.fig, (self.ax1, self.ax2) = plt.subplots(1,2, figsize=(12,5))
        self.fig.tight_layout(pad=4)
        self.canvas = FigureCanvasTkAgg(self.fig, master=frame_grafico)
        self.canvas.get_tk_widget().pack(fill=BOTH, expand=True)

    # ======= FUNÇÕES =======
    def adicionar_despesa(self):
        nome = self.nome_despesa.get()
        categoria = self.categoria_var.get()
        try:
            valor = float(self.valor_despesa.get())
        except ValueError:
            messagebox.showerror("Erro", "Digite um valor numérico válido!")
            return
        if nome and valor >= 0:
            self.despesas.append((nome, valor, categoria))
            row_tag = 'evenrow' if len(self.tree.get_children()) % 2 == 0 else 'oddrow'
            self.tree.insert("", "end", values=(nome, f"{valor:.2f}", categoria), tags=(row_tag,))
            self.nome_despesa.delete(0,"end")
            self.valor_despesa.delete(0,"end")
        else:
            messagebox.showwarning("Atenção", "Preencha corretamente!")

    def remover_despesa(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Atenção", "Selecione uma despesa!")
            return
        for item in selected:
            valores = self.tree.item(item,"values")
            self.despesas.remove((valores[0], float(valores[1]), valores[2]))
            self.tree.delete(item)

    def calcular_saldo(self):
        salario = self.salario.get()
        total_despesas = sum(valor for _, valor, _ in self.despesas)
        saldo_atual = salario - total_despesas
        self.saldo_acumulado += saldo_atual
        self.historico_saldo.append(self.saldo_acumulado)

        messagebox.showinfo(
            "Resumo Financeiro",
            f"💰 Salário: R$ {salario:.2f}\n"
            f"📉 Total despesas: R$ {total_despesas:.2f}\n"
            f"📈 Saldo atual: R$ {saldo_atual:.2f}\n"
            f"💎 Saldo acumulado: R$ {self.saldo_acumulado:.2f}\n"
            f"{'✅ Positivo!' if self.saldo_acumulado >=0 else '⚠️ Negativo!'}"
        )

        self.atualizar_graficos()

    def atualizar_graficos(self):
        self.ax1.clear()
        self.ax2.clear()

        # Pizza por categoria
        categorias = {"Fixas":0, "Variáveis":0, "Extras":0}
        for _, valor, cat in self.despesas:
            categorias[cat] += valor
        valores = list(categorias.values())
        if sum(valores) > 0:
            self.ax1.pie(valores, labels=list(categorias.keys()), autopct="%1.1f%%", colors=["#FF6B6B","#FFD93D","#51CF66"])
            self.ax1.set_title("Despesas por Categoria")

        # Saldo acumulado
        if self.historico_saldo:
            self.ax2.plot(range(1,len(self.historico_saldo)+1), self.historico_saldo, marker="o", color="#3399FF")
            self.ax2.set_title("Saldo Acumulado")
            self.ax2.set_xlabel("Cálculos")
            self.ax2.set_ylabel("Saldo (R$)")

        self.canvas.draw()

# ======= RODAR APP =======
if __name__ == "__main__":
    root = tb.Window(themename="flatly")
    app = GestaoFinanceiraApp(root)
    root.mainloop()