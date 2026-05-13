# Sistema Integral de Gestión - Versión Python (Tkinter)

import tkinter as tk
from tkinter import messagebox

class Cliente:
    def __init__(self, id, nombre, email):
        if not nombre or not email:
            raise ValueError("Datos de cliente inválidos")

        self.id = id
        self.nombre = nombre
        self.email = email

    def info(self):
        return f"Cliente: {self.nombre} | Email: {self.email}"


class Servicio:
    def __init__(self, id):
        self.id = id

    def calcular_costo(self, horas):
        return 0

    def descripcion(self):
        return ""


class ReservaSala(Servicio):
    def calcular_costo(self, horas):
        return horas * 50

    def descripcion(self):
        return "Reserva de Sala"


class AlquilerEquipo(Servicio):
    def calcular_costo(self, horas):
        return horas * 30

    def descripcion(self):
        return "Alquiler de Equipo"


class Asesoria(Servicio):
    def calcular_costo(self, horas):
        return horas * 100

    def descripcion(self):
        return "Asesoría Especializada"


class Reserva:
    def __init__(self, cliente, servicio, horas):
        if horas <= 0:
            raise ValueError("Duración inválida")

        self.cliente = cliente
        self.servicio = servicio
        self.horas = horas
        self.confirmada = False

    def confirmar(self):
        self.confirmada = True
        agregar_log(f"Reserva confirmada: {self.servicio.descripcion()}")

    def info(self):
        estado = "Confirmada" if self.confirmada else "Pendiente"

        return (
            f"{self.cliente.info()} | "
            f"Servicio: {self.servicio.descripcion()} | "
            f"Horas: {self.horas} | "
            f"Costo: {self.servicio.calcular_costo(self.horas)} | "
            f"Estado: {estado}"
        )


clientes = []
reservas = []
id_cliente = 1


def agregar_log(mensaje):
    logs_text.insert(tk.END, mensaje + "\n")
    logs_text.see(tk.END)


def registrar_cliente():
    global id_cliente

    try:
        nombre = entry_nombre.get()
        email = entry_email.get()

        cliente = Cliente(id_cliente, nombre, email)

        clientes.append(cliente)
        id_cliente += 1

        mostrar_clientes()

        agregar_log(f"Cliente registrado: {nombre}")

        entry_nombre.delete(0, tk.END)
        entry_email.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror("Error", str(e))


def mostrar_clientes():
    clientes_text.delete(1.0, tk.END)

    for cliente in clientes:
        clientes_text.insert(tk.END, cliente.info() + "\n")


def crear_reserva():
    try:
        if len(clientes) == 0:
            raise ValueError("No hay clientes registrados.")

        servicio_sel = servicio_var.get()
        horas = int(entry_horas.get())

        cliente = clientes[0]

        if servicio_sel == "sala":
            servicio = ReservaSala(101)

        elif servicio_sel == "equipo":
            servicio = AlquilerEquipo(102)

        else:
            servicio = Asesoria(103)

        reserva = Reserva(cliente, servicio, horas)

        reserva.confirmar()

        reservas.append(reserva)

        mostrar_reservas()

    except Exception as e:
        messagebox.showerror("Error", str(e))


def mostrar_reservas():
    reservas_text.delete(1.0, tk.END)

    for reserva in reservas:
        reservas_text.insert(tk.END, reserva.info() + "\n")


ventana = tk.Tk()
ventana.title("Sistema Integral de Gestión")
ventana.geometry("900x700")


frame_cliente = tk.LabelFrame(ventana, text="Registrar Cliente", padx=10, pady=10)
frame_cliente.pack(fill="x", padx=10, pady=10)

tk.Label(frame_cliente, text="Nombre").grid(row=0, column=0)
entry_nombre = tk.Entry(frame_cliente, width=30)
entry_nombre.grid(row=0, column=1)

tk.Label(frame_cliente, text="Email").grid(row=1, column=0)
entry_email = tk.Entry(frame_cliente, width=30)
entry_email.grid(row=1, column=1)

btn_registrar = tk.Button(
    frame_cliente,
    text="Registrar",
    command=registrar_cliente
)

btn_registrar.grid(row=2, column=1, pady=10)

clientes_text = tk.Text(frame_cliente, height=5)
clientes_text.grid(row=3, column=0, columnspan=2, pady=10)


frame_reserva = tk.LabelFrame(ventana, text="Crear Reserva", padx=10, pady=10)
frame_reserva.pack(fill="x", padx=10, pady=10)

servicio_var = tk.StringVar()
servicio_var.set("sala")

tk.Label(frame_reserva, text="Servicio").grid(row=0, column=0)

opciones = tk.OptionMenu(
    frame_reserva,
    servicio_var,
    "sala",
    "equipo",
    "asesoria"
)

opciones.grid(row=0, column=1)

tk.Label(frame_reserva, text="Horas").grid(row=1, column=0)

entry_horas = tk.Entry(frame_reserva)
entry_horas.grid(row=1, column=1)

btn_reserva = tk.Button(
    frame_reserva,
    text="Reservar",
    command=crear_reserva
)

btn_reserva.grid(row=2, column=1, pady=10)

reservas_text = tk.Text(frame_reserva, height=7)
reservas_text.grid(row=3, column=0, columnspan=2, pady=10)


frame_logs = tk.LabelFrame(ventana, text="Logs", padx=10, pady=10)
frame_logs.pack(fill="both", expand=True, padx=10, pady=10)

logs_text = tk.Text(frame_logs, height=10)
logs_text.pack(fill="both", expand=True)


ventana.mainloop()
