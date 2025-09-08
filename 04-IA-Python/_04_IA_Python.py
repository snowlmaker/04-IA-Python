import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime
import os

class FormularioRegistro:
    def __init__(self, root):
        self.root = root
        self.root.title("Formulario de Registro")
        self.root.geometry("400x500")
        
        # Variables para almacenar datos
        self.genero = tk.StringVar()
        
        # Crear y posicionar widgets
        self.crear_widgets()
        
        # Configurar ruta de archivo (inicialmente vacía, se pedirá al guardar)
        self.ruta_archivo = ""
        
    def crear_widgets(self):
        # Etiquetas
        tk.Label(self.root, text="Nombre:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        tk.Label(self.root, text="Apellidos:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        tk.Label(self.root, text="Telefono:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        tk.Label(self.root, text="Edad:").grid(row=3, column=0, padx=10, pady=5, sticky="w")
        tk.Label(self.root, text="Estatura (cm):").grid(row=4, column=0, padx=10, pady=5, sticky="w")
        tk.Label(self.root, text="Genero:").grid(row=5, column=0, padx=10, pady=5, sticky="w")
        
        # Campos de entrada
        self.entry_nombre = tk.Entry(self.root, width=30)
        self.entry_nombre.grid(row=0, column=1, padx=10, pady=5)
        
        self.entry_apellidos = tk.Entry(self.root, width=30)
        self.entry_apellidos.grid(row=1, column=1, padx=10, pady=5)
        
        self.entry_telefono = tk.Entry(self.root, width=30)
        self.entry_telefono.grid(row=2, column=1, padx=10, pady=5)
        
        self.entry_edad = tk.Entry(self.root, width=30)
        self.entry_edad.grid(row=3, column=1, padx=10, pady=5)
        
        self.entry_estatura = tk.Entry(self.root, width=30)
        self.entry_estatura.grid(row=4, column=1, padx=10, pady=5)
        
        # Radio buttons para género
        frame_genero = tk.Frame(self.root)
        frame_genero.grid(row=5, column=1, padx=10, pady=5, sticky="w")
        
        tk.Radiobutton(frame_genero, text="Masculino", variable=self.genero, 
                      value="Masculino").pack(side="left")
        tk.Radiobutton(frame_genero, text="Femenino", variable=self.genero, 
                      value="Femenino").pack(side="left")
        
        # Botones
        btn_frame = tk.Frame(self.root)
        btn_frame.grid(row=6, column=0, columnspan=2, pady=20)
        
        tk.Button(btn_frame, text="Guardar", command=self.guardar_datos, 
                 width=10, bg="lightblue").pack(side="left", padx=10)
        tk.Button(btn_frame, text="Limpiar", command=self.limpiar_formulario, 
                 width=10, bg="lightcoral").pack(side="left", padx=10)
    
    def validar_campos(self):
        # Verificar que todos los campos obligatorios estén llenos
        if not self.entry_nombre.get().strip():
            messagebox.showerror("Error", "Por favor, ingrese el nombre.")
            return False
        if not self.entry_apellidos.get().strip():
            messagebox.showerror("Error", "Por favor, ingrese los apellidos.")
            return False
        if not self.entry_telefono.get().strip():
            messagebox.showerror("Error", "Por favor, ingrese el telefono.")
            return False
        if not self.entry_edad.get().strip():
            messagebox.showerror("Error", "Por favor, ingrese la edad.")
            return False
        if not self.genero.get():
            messagebox.showerror("Error", "Por favor, seleccione el genero.")
            return False
        return True
    
    def recopilar_datos(self):
        # Recopilar todos los datos del formulario
        nombre = self.entry_nombre.get().strip()
        apellidos = self.entry_apellidos.get().strip()
        telefono = self.entry_telefono.get().strip()
        edad = self.entry_edad.get().strip()
        estatura = self.entry_estatura.get().strip()
        genero = self.genero.get()
        
        datos = (f"Nombre: {nombre}\n"
                 f"Apellidos: {apellidos}\n"
                 f"Telefono: {telefono}\n"
                 f"Edad: {edad}\n"
                 f"Estatura: {estatura}\n"
                 f"Genero: {genero}\n"
                 f"Fecha de registro: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
                 f"{'-' * 30}")
        
        return datos
    
    def guardar_datos(self):
        if not self.validar_campos():
            return
        
        datos = self.recopilar_datos()
        
        # Mostrar datos en un messagebox
        messagebox.showinfo("Valores ingresados", datos)
        
        # Seleccionar ubicación para guardar el archivo
        if not self.ruta_archivo:
            self.ruta_archivo = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
                title="Guardar archivo de registro"
            )
            
            if not self.ruta_archivo:  # El usuario canceló
                return
        
        # Guardar en archivo
        try:
            modo = "a" if os.path.exists(self.ruta_archivo) else "w"
            with open(self.ruta_archivo, modo, encoding="utf-8") as archivo:
                if modo == "a":
                    archivo.write("\n")  # Línea en blanco para separar registros
                archivo.write(datos + "\n")
            
            messagebox.showinfo("Exito", f"Datos guardados correctamente en:\n{self.ruta_archivo}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{str(e)}")
    
    def limpiar_formulario(self):
        # Limpiar todos los campos del formulario
        self.entry_nombre.delete(0, tk.END)
        self.entry_apellidos.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)
        self.entry_edad.delete(0, tk.END)
        self.entry_estatura.delete(0, tk.END)
        self.genero.set("")
        self.entry_nombre.focus_set()

# Punto de entrada principal
if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = FormularioRegistro(root)
        root.mainloop()
    except Exception as e:
        print(f"Error al ejecutar la aplicacion: {e}")
        input("Presiona Enter para salir...")