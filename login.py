import customtkinter as ctk
from admin.dashboard import abrir_dashboard

app = ctk.CTk()
app.title("ElectroGestión")
app.geometry("700x550")
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")
app.configure(fg_color="#7c3aed")


tarjeta = ctk.CTkFrame(app, fg_color="white", corner_radius=16, width=420, height=480)
tarjeta.place(relx=0.5, rely=0.5, anchor="center")
tarjeta.pack_propagate(False)


icono = ctk.CTkLabel(tarjeta, text="⚡", font=("Arial", 30),
                     fg_color="#dbeafe", text_color="#2563eb",
                     width=60, height=60, corner_radius=30)
icono.pack(pady=(30, 10))


label_titulo = ctk.CTkLabel(tarjeta, text="ElectroGestión",
                             font=("Arial", 28, "bold"),
                             text_color="#1e293b")
label_titulo.pack(pady=(0, 5))


label_subtitulo = ctk.CTkLabel(tarjeta, text="Sistema de Gestión de Electrodomésticos",
                                font=("Arial", 12),
                                text_color="gray")
label_subtitulo.pack(pady=(0, 20))


formulario = ctk.CTkFrame(tarjeta, fg_color="transparent")
formulario.pack(fill="x", padx=50)


label_usuario = ctk.CTkLabel(formulario, text="Usuario",
                              font=("Arial", 13, "bold"),
                              text_color="#374151")
label_usuario.pack(anchor="w")

entrada_usuario = ctk.CTkEntry(formulario, placeholder_text="Ingrese su usuario",
                                height=45)
entrada_usuario.pack(fill="x", pady=(2, 15))


label_password = ctk.CTkLabel(formulario, text="Contraseña",
                               font=("Arial", 13, "bold"),
                               text_color="#374151")
label_password.pack(anchor="w")

entrada_password = ctk.CTkEntry(formulario, placeholder_text="Ingrese su contraseña",
                                 height=45, show="*")
entrada_password.pack(fill="x", pady=(2, 15))

boton_login = ctk.CTkButton(formulario, text="Iniciar Sesión",
                             height=45, font=("Arial", 15, "bold"),
                             fg_color="#4f46e5", hover_color="#4338ca")
boton_login.pack(fill="x", pady=(5, 0))

def iniciar_sesion():
    usuario = entrada_usuario.get()
    password = entrada_password.get()

    if usuario == "admin" and password == "admin123":
        abrir_dashboard(app)
    else:
        print("Credenciales incorrectas")
boton_login.configure(command=iniciar_sesion)

import os
import sys

def cerrar():
    app.destroy()
    os.kill(os.getpid(), 9)

app.protocol("WM_DELETE_WINDOW", cerrar)

app.mainloop()