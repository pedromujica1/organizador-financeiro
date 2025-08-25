import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import pandas as pd

# Função para carregar CSV
def carregar_csv():
    caminho_arquivo = filedialog.askopenfilename(
        title="Selecione o arquivo CSV",
        filetypes=[("CSV Files", "*.csv")]
    )
    if not caminho_arquivo:
        return
    
    try:
        df = pd.read_csv(caminho_arquivo,encoding='latin1')
        
        # Limpar tabela antiga
        for item in tree.get_children():
            tree.delete(item)
        
        # Atualizar colunas
        tree["columns"] = list(df.columns)
        tree["show"] = "headings"
        
        for col in df.columns:
            tree.heading(col, text=col)
            tree.column(col, width=100, anchor="center")
        
        # Inserir linhas
        for _, row in df.iterrows():
            tree.insert("", "end", values=list(row))
    
    except Exception as e:
        messagebox.showerror("Erro", f"Não foi possível carregar o arquivo:\n{e}")


# Configuração da janela principal
root = tk.Tk()
root.title("Organizador Financeiro - Python/Excel")
root.config(bg="skyblue")
root.geometry("800x600")

# Frame principal
frame = tk.Frame(root, bg="skyblue")
frame.pack(fill="both", expand=True, padx=10, pady=10)

# Botão para upload
btn_upload = tk.Button(frame, text="Carregar CSV", command=carregar_csv, bg="white")
btn_upload.pack(pady=10)

# Frame para a tabela
table_frame = tk.Frame(frame)
table_frame.pack(fill="both", expand=True)

# Tabela com Treeview
tree = ttk.Treeview(table_frame)
tree.pack(fill="both", expand=True)

# Scrollbars para a tabela
scroll_x = ttk.Scrollbar(table_frame, orient="horizontal", command=tree.xview)
scroll_x.pack(side="bottom", fill="x")

scroll_y = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
scroll_y.pack(side="right", fill="y")

tree.configure(xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)



# Strings
soma_despesas = "=4.0+7.96+35.0+7.93+56.17+15.68+8.92+8.0+4.0+34.0+37.0+19.0+2.0+2.0+4.0+10.0+100.0+13.98+4.0+7.0+8.0+3.0+4.0+46.7+24.0+2.48+10.0+9.97+14.96+850.0+15.94+21.92+27.97+24.0+24.9+7.9+4.0+13.92+40.0+4.0+25.9+7.91+12.94+26.26+9.98+2.0+18.0+24.0+44.38+4.0+4.0+8.0+7.92+50.0+6.5+11.0+4.0+11.97+4.0+20.0+33.83+9.0+26.0+16.0+8.98+4.0+4.0+7.95+64.29+34.0+4.0+16.0+6.0+4.0+14.0+5.0+26.0+6.5+4.0+26.0+13.0+25.9+12.25"
soma_resgates = "=46.96+7.93+270.0+400.0+250.0+693.63+114.72+50.75+56.23+55.56+68.5+26.97+66.83+50.98+15.95+124.29+23.0+36.5+77.15"
soma_receitas = "=0.0+877.63+700.0+13.42+0.01+0.01+2.84+2.84+2.84+2.84+2.84+2.62+7.92+0.0"
soma_receitas_poup = "=1.41+4.10+3.11+9.07+5.95+17.52+1.44+4.52+0.58+1.68+0.08+0.24+0.36+1.05+1.36+3.87"

# Labels para mostrar na tela
tk.Label(root, text="String Soma Despesas:", font=("Arial", 12, "bold"), bg="skyblue").pack(anchor="w", padx=10, pady=5)
tk.Label(root, text=soma_despesas, wraplength=850, justify="left", bg="white").pack(fill="x", padx=10)

tk.Label(root, text="String Soma Resgates-Poupança:", font=("Arial", 12, "bold"), bg="skyblue").pack(anchor="w", padx=10, pady=5)
tk.Label(root, text=soma_resgates, wraplength=850, justify="left", bg="white").pack(fill="x", padx=10)

tk.Label(root, text="String Soma Receitas:", font=("Arial", 12, "bold"), bg="skyblue").pack(anchor="w", padx=10, pady=5)
tk.Label(root, text=soma_receitas, wraplength=850, justify="left", bg="white").pack(fill="x", padx=10)

tk.Label(root, text="String Soma Receitas da Poupança:", font=("Arial", 12, "bold"), bg="skyblue").pack(anchor="w", padx=10, pady=5)
tk.Label(root, text=soma_receitas_poup, wraplength=850, justify="left", bg="white").pack(fill="x", padx=10)


root.mainloop()
