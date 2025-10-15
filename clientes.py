

from gestorbd import Gestor_baseDatos

class Clientes:
    def __init__(self, gestor: Gestor_baseDatos):
        self.gestor = gestor

    

    def crear_cliente(self, nombre, apellidos, email):
    
        query = "INSERT INTO clientes (nombre, apellidos, email, historial_compras) VALUES (%s, %s, %s, 0)"
        params = (nombre, apellidos, email)
        self.gestor.ejecutar_consulta(query, params)
        print(f"✅ Cliente '{nombre} {apellidos}' registrado correctamente.")

    def mostrar_clientes(self):
        query = "SELECT * FROM clientes ORDER BY id ASC"
        return self.gestor.obtener_datos(query)

    def actualizar_cliente(self, id_cliente, nombre=None, apellidos=None, email=None):
        campos = []
        valores = []

        if nombre is not None:
            campos.append("nombre = %s")
            valores.append(nombre)
        if apellidos is not None:
            campos.append("apellidos = %s")
            valores.append(apellidos)
        if email is not None:
            campos.append("email = %s")
            valores.append(email)

        if not campos:
            print("⚠️ No hay campos para actualizar.")
            return

        query = f"UPDATE clientes SET {', '.join(campos)} WHERE id = %s"
        valores.append(id_cliente)
        self.gestor.ejecutar_consulta(query, tuple(valores))
        print(f"✅ Cliente con ID {id_cliente} actualizado correctamente.")

    def eliminar_cliente(self, id_cliente):
        query = "DELETE FROM clientes WHERE id = %s"
        self.gestor.ejecutar_consulta(query, (id_cliente,))
        print(f"🗑️ Cliente con ID {id_cliente} eliminado correctamente.")

    

    def registrar_compra(self, cliente_id, producto_id, cantidad, valor_total):
    
        query_compra = """
            INSERT INTO compras (cliente_id, producto_id, cantidad, valor_total)
            VALUES (%s, %s, %s, %s)
        """
        self.gestor.ejecutar_consulta(query_compra, (cliente_id, producto_id, cantidad, valor_total))

        
        query_historial = """
            UPDATE clientes 
            SET historial_compras = historial_compras + %s
            WHERE id = %s
        """
        self.gestor.ejecutar_consulta(query_historial, (valor_total, cliente_id))
        print(f"🛒 Compra registrada para el cliente ID {cliente_id} por valor de {valor_total}")

    def historial_compras_cliente(self, cliente_id):
        query = """
            SELECT c.id, p.nombre AS producto, c.cantidad, c.valor_total, c.fecha
            FROM compras c
            INNER JOIN productos p ON c.producto_id = p.id
            WHERE c.cliente_id = %s
            ORDER BY c.fecha DESC
        """
        return self.gestor.obtener_datos(query, (cliente_id,))

    def total_compras_cliente(self, cliente_id):
        
        query = "SELECT historial_compras FROM clientes WHERE id = %s"
        resultado = self.gestor.obtener_datos(query, (cliente_id,))
        if resultado:
            return resultado[0]["historial_compras"]
        return 0

    def valor_total_compras(self):
        
        query = "SELECT SUM(valor_total) AS total FROM compras"
        resultado = self.gestor.obtener_datos(query)
        total = resultado[0]["total"] if resultado else 0
        return total or 0

    

    def buscar_cliente(self, nombre):
        
        query = "SELECT * FROM clientes WHERE nombre LIKE %s"
        return self.gestor.obtener_datos(query, (f"%{nombre}%",))
