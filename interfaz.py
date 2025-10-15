
import tkinter as tk
from tkinter import ttk, messagebox
from gestorbd import Gestor_baseDatos
from productos import Productos
from clientes import Clientes



class VentanaProductos(tk.Toplevel):
    def __init__(self, master, gestor):
        super().__init__(master)
        self.title("Gestión de Productos")
        self.geometry("750x500")
        self.resizable(False, False)

        self.productos = Productos(gestor)

        
        self.lbl_nombre = tk.Label(self, text="Nombre:")
        self.lbl_nombre.grid(row=0, column=0, padx=5, pady=5)
        self.ent_nombre = tk.Entry(self)
        self.ent_nombre.grid(row=0, column=1)

        self.lbl_precio = tk.Label(self, text="Precio:")
        self.lbl_precio.grid(row=1, column=0, padx=5, pady=5)
        self.ent_precio = tk.Entry(self)
        self.ent_precio.grid(row=1, column=1)

        self.lbl_stock = tk.Label(self, text="Stock:")
        self.lbl_stock.grid(row=2, column=0, padx=5, pady=5)
        self.ent_stock = tk.Entry(self)
        self.ent_stock.grid(row=2, column=1)

        self.lbl_categoria = tk.Label(self, text="Categoría:")
        self.lbl_categoria.grid(row=3, column=0, padx=5, pady=5)
        self.ent_categoria = tk.Entry(self)
        self.ent_categoria.grid(row=3, column=1)

        
        tk.Button(self, text="Agregar", command=self.agregar).grid(row=0, column=3, padx=10)
        tk.Button(self, text="Actualizar", command=self.actualizar).grid(row=1, column=3, padx=10)
        tk.Button(self, text="Eliminar", command=self.eliminar).grid(row=2, column=3, padx=10)
        tk.Button(self, text="Refrescar", command=self.mostrar_productos).grid(row=3, column=3, padx=10)

        
        self.tree = ttk.Treeview(self, columns=("ID", "Nombre", "Precio", "Stock", "Categoria"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.grid(row=5, column=0, columnspan=5, padx=10, pady=10, sticky="nsew")

        
        frame_info = tk.Frame(self)
        frame_info.grid(row=6, column=0, columnspan=5, pady=10)
        tk.Button(frame_info, text="Valor total inventario", command=self.mostrar_valor_inventario).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_info, text="Valor por categoría", command=self.mostrar_valor_categoria).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_info, text="Stock bajo", command=self.mostrar_stock_bajo).pack(side=tk.LEFT, padx=5)

        self.mostrar_productos()

    def mostrar_productos(self):
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        for p in self.productos.mostrar_productos():
            self.tree.insert("", tk.END, values=(p["id"], p["nombre"], p["precio"], p["stock"], p["categoria"]))

    def agregar(self):
        try:
            self.productos.crear_producto(
                self.ent_nombre.get(),
                float(self.ent_precio.get()),
                int(self.ent_stock.get()),
                self.ent_categoria.get()
            )
            self.mostrar_productos()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def actualizar(self):
        try:
            seleccionado = self.tree.selection()
            if not seleccionado:
                messagebox.showwarning("Aviso", "Selecciona un producto.")
                return
            id_prod = self.tree.item(seleccionado)["values"][0]
            self.productos.actualizar_producto(
                id_prod,
                self.ent_nombre.get() or None,
                float(self.ent_precio.get()) if self.ent_precio.get() else None,
                int(self.ent_stock.get()) if self.ent_stock.get() else None,
                self.ent_categoria.get() or None
            )
            self.mostrar_productos()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def eliminar(self):
        try:
            seleccionado = self.tree.selection()
            if not seleccionado:
                messagebox.showwarning("Aviso", "Selecciona un producto.")
                return
            id_prod = self.tree.item(seleccionado)["values"][0]
            self.productos.eliminar_producto(id_prod)
            self.mostrar_productos()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def mostrar_valor_inventario(self):
        total = self.productos.valor_total_inventario()
        messagebox.showinfo("Valor total inventario", f"💰 Total: ${total:,.2f}")

    def mostrar_valor_categoria(self):
        datos = self.productos.valor_por_categoria()
        texto = "\n".join([f"{d['categoria']}: ${d['valor_categoria']:,.2f}" for d in datos])
        messagebox.showinfo("Valor por categoría", texto or "No hay datos")

    def mostrar_stock_bajo(self):
        datos = self.productos.stock_bajo()
        texto = "\n".join([f"{d['nombre']} (Stock: {d['stock']})" for d in datos])
        messagebox.showinfo("Productos con stock bajo", texto or "No hay productos con stock bajo.")



class VentanaClientes(tk.Toplevel):
    def __init__(self, master, gestor):
        super().__init__(master)
        self.title("Gestión de Clientes")
        self.geometry("750x500")
        self.resizable(False, False)

        self.clientes = Clientes(gestor)

        
        self.lbl_nombre = tk.Label(self, text="Nombre:")
        self.lbl_nombre.grid(row=0, column=0, padx=5, pady=5)
        self.ent_nombre = tk.Entry(self)
        self.ent_nombre.grid(row=0, column=1)

        self.lbl_apellidos = tk.Label(self, text="Apellidos:")
        self.lbl_apellidos.grid(row=1, column=0, padx=5, pady=5)
        self.ent_apellidos = tk.Entry(self)
        self.ent_apellidos.grid(row=1, column=1)

        self.lbl_email = tk.Label(self, text="Email:")
        self.lbl_email.grid(row=2, column=0, padx=5, pady=5)
        self.ent_email = tk.Entry(self)
        self.ent_email.grid(row=2, column=1)

        
        tk.Button(self, text="Agregar", command=self.agregar).grid(row=0, column=3, padx=10)
        tk.Button(self, text="Actualizar", command=self.actualizar).grid(row=1, column=3, padx=10)
        tk.Button(self, text="Eliminar", command=self.eliminar).grid(row=2, column=3, padx=10)
        tk.Button(self, text="Refrescar", command=self.mostrar_clientes).grid(row=3, column=3, padx=10)

        
        self.tree = ttk.Treeview(self, columns=("ID", "Nombre", "Apellidos", "Email", "Historial"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.grid(row=5, column=0, columnspan=5, padx=10, pady=10, sticky="nsew")

        
        frame_info = tk.Frame(self)
        frame_info.grid(row=6, column=0, columnspan=5, pady=10)
        tk.Button(frame_info, text="Total de compras por cliente", command=self.mostrar_total_cliente).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_info, text="Valor total de todas las compras", command=self.mostrar_total_compras).pack(side=tk.LEFT, padx=5)

        self.mostrar_clientes()

    def mostrar_clientes(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for c in self.clientes.mostrar_clientes():
            self.tree.insert("", tk.END, values=(c["id"], c["nombre"], c["apellidos"], c["email"], c["historial_compras"]))

    def agregar(self):
        try:
            self.clientes.crear_cliente(self.ent_nombre.get(), self.ent_apellidos.get(), self.ent_email.get())
            self.mostrar_clientes()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def actualizar(self):
        try:
            seleccionado = self.tree.selection()
            if not seleccionado:
                messagebox.showwarning("Aviso", "Selecciona un cliente.")
                return
            id_cliente = self.tree.item(seleccionado)["values"][0]
            self.clientes.actualizar_cliente(
                id_cliente,
                self.ent_nombre.get() or None,
                self.ent_apellidos.get() or None,
                self.ent_email.get() or None
            )
            self.mostrar_clientes()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def eliminar(self):
        try:
            seleccionado = self.tree.selection()
            if not seleccionado:
                messagebox.showwarning("Aviso", "Selecciona un cliente.")
                return
            id_cliente = self.tree.item(seleccionado)["values"][0]
            self.clientes.eliminar_cliente(id_cliente)
            self.mostrar_clientes()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def mostrar_total_cliente(self):
        seleccionado = self.tree.selection()
        if not seleccionado:
            messagebox.showwarning("Aviso", "Selecciona un cliente.")
            return
        id_cliente = self.tree.item(seleccionado)["values"][0]
        total = self.clientes.total_compras_cliente(id_cliente)
        messagebox.showinfo("Total de compras del cliente", f"💵 Total: ${total:,.2f}")

    def mostrar_total_compras(self):
        total = self.clientes.valor_total_compras()
        messagebox.showinfo("Valor total de compras", f"💰 Total general: ${total:,.2f}")



class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Gestión - Tienda 2025")
        self.geometry("400x250")
        self.resizable(False, False)

        
        self.gestor = Gestor_baseDatos(host='localhost', user='root', password='', database='tienda')

        tk.Label(self, text="Menú Principal", font=("Arial", 16, "bold")).pack(pady=15)
        tk.Button(self, text="Gestión de Productos", width=25, command=self.abrir_productos).pack(pady=10)
        tk.Button(self, text="Gestión de Clientes", width=25, command=self.abrir_clientes).pack(pady=10)
        tk.Button(self, text="Salir", width=25, command=self.destroy).pack(pady=10)

    def abrir_productos(self):
        VentanaProductos(self, self.gestor)

    def abrir_clientes(self):
        VentanaClientes(self, self.gestor)


if __name__ == "__main__":
    app = VentanaPrincipal()
    app.mainloop()
