import tkinter as ventana
from tkinter import messagebox
import json
import os

from usuario import Usuario
from carro import Carro
from parqueadero import Parqueadero

registros = []

# ---------------- FUNCIONES ----------------

def actualizar_lista():
    lb_registros.delete(0, ventana.END)
    for idx, reg in enumerate(registros):
        p = reg["parqueadero"]
        resumen = f"{idx+1}. {p.puesto} - {reg['carro'].placa} ({p.estado})"
        lb_registros.insert(ventana.END, resumen)


def mostrar_detalle(event=None):
    sel = lb_registros.curselection()
    if not sel:
        return

    idx = sel[0]
    reg = registros[idx]

    u = reg["usuario"]
    c = reg["carro"]
    p = reg["parqueadero"]

    detalle = (
        f"Usuario:\n"
        f"  Nombre: {u.nombre}\n"
        f"  Cédula: {u.cedula}\n"
        f"  Tipo: {u.tipo_usuario}\n\n"
        f"Carro:\n"
        f"  Placa: {c.placa}\n"
        f"  Marca: {c.marca}\n"
        f"  Color: {c.color}\n\n"
        f"Parqueadero:\n"
        f"  Puesto: {p.puesto}\n"
        f"  Fecha entrada: {p.fecha_entrada}\n"
        f"  Hora entrada: {p.hora_entrada}\n"
        f"  Hora salida: {p.hora_salida}\n"
        f"  Estado: {p.estado}"
    )

    txt_detalle.config(state=ventana.NORMAL)
    txt_detalle.delete(1.0, ventana.END)
    txt_detalle.insert(ventana.END, detalle)
    txt_detalle.config(state=ventana.DISABLED)


def guardar_datos():
    datos = []
    for reg in registros:
        datos.append({
            "usuario": reg["usuario"].__dict__,
            "carro": reg["carro"].__dict__,
            "parqueadero": reg["parqueadero"].__dict__
        })

    with open("registros.json", "w") as archivo:
        json.dump(datos, archivo, indent=4)


def cargar_datos():
    if os.path.exists("registros.json"):
        with open("registros.json", "r") as archivo:
            datos = json.load(archivo)

            for item in datos:
                usuario = Usuario(**item["usuario"])
                carro = Carro(**item["carro"])

                p_data = item["parqueadero"]
                parqueadero = Parqueadero(
                    p_data["puesto"],
                    p_data["fecha_entrada"],
                    p_data["hora_entrada"]
                )
                parqueadero.hora_salida = p_data["hora_salida"]
                parqueadero.estado = p_data["estado"]

                registros.append({
                    "usuario": usuario,
                    "carro": carro,
                    "parqueadero": parqueadero
                })

        actualizar_lista()


def agregar_registro():
    nombre = ent_nombre.get().strip()
    cedula = ent_cedula.get().strip()
    tipo = ent_tipo.get().strip()
    placa = ent_placa.get().strip()
    marca = ent_marca.get().strip()
    color = ent_color.get().strip()
    puesto = ent_puesto.get().strip()
    fecha = ent_fecha.get().strip()
    hora = ent_hora.get().strip()

    if not (nombre and cedula and tipo and placa and marca and color and puesto and fecha and hora):
        messagebox.showwarning("Campos incompletos", "Completa todos los campos.")
        return

    usuario = Usuario(nombre, cedula, tipo)
    carro = Carro(placa, marca, color)
    parqueadero = Parqueadero(puesto, fecha, hora)

    registros.append({
        "usuario": usuario,
        "carro": carro,
        "parqueadero": parqueadero
    })

    guardar_datos()
    actualizar_lista()
    limpiar_campos()


def limpiar_campos():
    for campo in [ent_nombre, ent_cedula, ent_tipo, ent_placa,
                   ent_marca, ent_color, ent_puesto, ent_fecha, ent_hora]:
        campo.delete(0, ventana.END)


def registrar_salida():
    sel = lb_registros.curselection()
    if not sel:
        messagebox.showinfo("Seleccionar", "Selecciona un registro.")
        return

    hora_s = ent_hora_salida.get().strip()
    if not hora_s:
        messagebox.showwarning("Hora salida", "Ingresa la hora de salida.")
        return

    idx = sel[0]
    registros[idx]["parqueadero"].registrar_salida(hora_s)

    guardar_datos()
    actualizar_lista()
    mostrar_detalle()

# ---------------- INTERFAZ ----------------

root = ventana.Tk()
root.title("Sistema de Parqueadero")
root.geometry("900x500")

frm_entrada = ventana.Frame(root, padx=10, pady=10)
frm_entrada.pack(side=ventana.TOP, fill=ventana.X)

labels = ["Nombre:", "Cédula:", "Tipo usuario:", "Placa:", "Marca:", "Color:", "Puesto:", "Fecha entrada:", "Hora entrada:"]
entries = []

for i, texto in enumerate(labels):
    fila = i // 2
    col = (i % 2) * 2

    lbl = ventana.Label(frm_entrada, text=texto)
    lbl.grid(row=fila, column=col, sticky=ventana.W)

    ent = ventana.Entry(frm_entrada)
    ent.grid(row=fila, column=col+1)
    entries.append(ent)

(ent_nombre, ent_cedula, ent_tipo, ent_placa, ent_marca,
 ent_color, ent_puesto, ent_fecha, ent_hora) = entries

btn_agregar = ventana.Button(frm_entrada, text="Agregar registro", command=agregar_registro)
btn_agregar.grid(row=5, column=3, pady=5)

frm_lista = ventana.Frame(root, padx=10, pady=10)
frm_lista.pack(side=ventana.LEFT, fill=ventana.BOTH, expand=True)

lb_registros = ventana.Listbox(frm_lista, width=40, height=15)
lb_registros.pack(fill=ventana.BOTH, expand=True)
lb_registros.bind("<<ListboxSelect>>", mostrar_detalle)

frm_detalle = ventana.Frame(root, padx=10, pady=10)
frm_detalle.pack(side=ventana.RIGHT, fill=ventana.BOTH, expand=True)

txt_detalle = ventana.Text(frm_detalle, width=50, height=15, state=ventana.DISABLED)
txt_detalle.pack()

ventana.Label(frm_detalle, text="Hora salida:").pack(anchor=ventana.W)
ent_hora_salida = ventana.Entry(frm_detalle)
ent_hora_salida.pack(anchor=ventana.W)

btn_salida = ventana.Button(frm_detalle, text="Registrar salida", command=registrar_salida)
btn_salida.pack(pady=5)

# Cargar datos al iniciar
cargar_datos()

root.mainloop()