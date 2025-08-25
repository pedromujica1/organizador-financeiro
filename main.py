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
soma_despesas = ""
soma_resgates = "=4"
soma_receitas = "="
soma_receitas_poup = "="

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
