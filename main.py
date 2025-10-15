
from interfaz import VentanaPrincipal

if __name__ == "__main__":
    try:
        app = VentanaPrincipal()
        app.mainloop()
    except Exception as e:
        print("⚠️ Error al iniciar la aplicación:", e)
