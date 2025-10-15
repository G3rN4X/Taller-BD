

from gestorbd import Gestor_baseDatos

class Productos:
    def __init__(self, gestor: Gestor_baseDatos):
        self.gestor = gestor

    

    def crear_producto(self, nombre, precio, stock, categoria):
        
        query = "INSERT INTO productos (nombre, precio, stock, categoria) VALUES (%s, %s, %s, %s)"
        params = (nombre, precio, stock, categoria)
        self.gestor.ejecutar_consulta(query, params)
        print(f"✅ Producto '{nombre}' registrado correctamente.")

    def mostrar_productos(self):
        
        query = "SELECT * FROM productos ORDER BY id ASC"
        return self.gestor.obtener_datos(query)

    def actualizar_producto(self, id_producto, nombre=None, precio=None, stock=None, categoria=None):
        
        campos = []
        valores = []

        if nombre is not None:
            campos.append("nombre = %s")
            valores.append(nombre)
        if precio is not None:
            campos.append("precio = %s")
            valores.append(precio)
        if stock is not None:
            campos.append("stock = %s")
            valores.append(stock)
        if categoria is not None:
            campos.append("categoria = %s")
            valores.append(categoria)

        if not campos:
            print("⚠️ No hay campos para actualizar.")
            return

        query = f"UPDATE productos SET {', '.join(campos)} WHERE id = %s"
        valores.append(id_producto)
        self.gestor.ejecutar_consulta(query, tuple(valores))
        print(f"✅ Producto con ID {id_producto} actualizado correctamente.")

    def eliminar_producto(self, id_producto):
        
        query = "DELETE FROM productos WHERE id = %s"
        self.gestor.ejecutar_consulta(query, (id_producto,))
        print(f"🗑️ Producto con ID {id_producto} eliminado correctamente.")

    

    def valor_total_inventario(self):
        
        query = "SELECT SUM(precio * stock) AS total_inventario FROM productos"
        resultado = self.gestor.obtener_datos(query)
        total = resultado[0]["total_inventario"] if resultado else 0
        return total or 0

    def valor_por_categoria(self):
        
        query = """
            SELECT categoria, SUM(precio * stock) AS valor_categoria
            FROM productos
            GROUP BY categoria
        """
        return self.gestor.obtener_datos(query)

    def stock_bajo(self, limite=5):
        
        query = "SELECT * FROM productos WHERE stock < %s ORDER BY stock ASC"
        return self.gestor.obtener_datos(query, (limite,))

    

    def buscar_producto(self, nombre):
        
        query = "SELECT * FROM productos WHERE nombre LIKE %s"
        return self.gestor.obtener_datos(query, (f"%{nombre}%",))
