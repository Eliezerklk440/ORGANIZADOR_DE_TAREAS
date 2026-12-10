import tkinter as tk
from tkinter import ttk, messagebox
from uuid import UUID


class VentanaApp(tk.Tk):

    def __init__(self, servicio_proyecto, servicio_tarea):
        super().__init__()
        self.servicio_proyecto = servicio_proyecto
        self.servicio_tarea = servicio_tarea
        self.title("Gestor de Tareas Personales")
        self.geometry("700x780")

        self.crear_widgets()

    def crear_widgets(self):
        # ---------- PROYECTOS ----------
        tk.Label(self, text="PROYECTOS").pack(pady=(10, 0))

        # Lista donde se ven los proyectos
        self.lista_proyectos = tk.Listbox(self, height=4, exportselection=False)
        self.lista_proyectos.pack()
        # Cuando elijo un proyecto de la lista se ejecuta elegir_proyecto
        self.lista_proyectos.bind("<<ListboxSelect>>", self.elegir_proyecto)

        tk.Label(self, text="Nombre del proyecto:").pack()
        self.entrada_proyecto = tk.Entry(self)
        self.entrada_proyecto.pack()

        # Un Frame sirve para poner los botones uno al lado del otro
        botones_proyecto = tk.Frame(self)
        botones_proyecto.pack(pady=5)
        tk.Button(botones_proyecto, text="Crear proyecto",
                  command=self.crear_proyecto).pack(side="left", padx=3)
        tk.Button(botones_proyecto, text="Renombrar",
                  command=self.renombrar_proyecto).pack(side="left", padx=3)
        tk.Button(botones_proyecto, text="Eliminar",
                  command=self.eliminar_proyecto).pack(side="left", padx=3)

        # ---------- TAREAS ----------
        tk.Label(self, text="TAREAS").pack(pady=(10, 0))

        tk.Label(self, text="Descripción:").pack()
        self.entrada_descripcion = tk.Entry(self, width=40)
        self.entrada_descripcion.pack()

        tk.Label(self, text="Proyecto:").pack()
        self.combo_proyecto = ttk.Combobox(self, state="readonly", width=37)
        self.combo_proyecto.pack()

        self.var_completada = tk.BooleanVar()
        tk.Checkbutton(self, text="Completada",
                       variable=self.var_completada).pack()

        botones_tarea = tk.Frame(self)
        botones_tarea.pack(pady=5)
        tk.Button(botones_tarea, text="Crear tarea",
                  command=self.insertar_tarea).pack(side="left", padx=3)
        tk.Button(botones_tarea, text="Guardar cambios",
                  command=self.guardar_tarea).pack(side="left", padx=3)

        # ---------- FILTRO ----------
        tk.Label(self, text="Mostrar tareas del proyecto:").pack(pady=(10, 0))
        self.combo_filtro = ttk.Combobox(self, state="readonly", width=37)
        self.combo_filtro.pack()
        # Cuando elijo otro proyecto en el filtro se ejecuta filtrar_tareas
        self.combo_filtro.bind("<<ComboboxSelected>>", self.filtrar_tareas)

        # ---------- TABLA ----------
        self.tabla = ttk.Treeview(
            self,
            columns=("uuid", "descripcion", "proyecto", "completada"),
            show="headings",
            selectmode="browse",
            height=6,
        )

        self.tabla.column("uuid", anchor="center", width=80)
        self.tabla.column("descripcion", anchor="center", width=280)
        self.tabla.column("proyecto", anchor="center", width=130)
        self.tabla.column("completada", anchor="center", width=90)

        self.tabla.heading("uuid", text="UUID")
        self.tabla.heading("descripcion", text="Descripción")
        self.tabla.heading("proyecto", text="Proyecto")
        self.tabla.heading("completada", text="Completada")

        self.tabla.pack(pady=10)
        # Cuando elijo una fila se ejecuta elegir_tarea
        self.tabla.bind("<<TreeviewSelect>>", self.elegir_tarea)

        botones_tabla = tk.Frame(self)
        botones_tabla.pack()
        tk.Button(botones_tabla, text="Marcar como completada",
                  command=self.completar_tarea).pack(side="left", padx=3)
        tk.Button(botones_tabla, text="Eliminar tarea",
                  command=self.eliminar_tarea).pack(side="left", padx=3)

        # Al final lleno la lista, los combobox y la tabla con datos
        self.llenar_proyectos()
        self.actualizar_tabla()

    # ---------- Funciones para buscar datos de un proyecto ----------
    def buscar_uuid_proyecto(self, nombre):
        # Dado el nombre de un proyecto, devuelve su uuid
        for proyecto in self.servicio_proyecto.buscar_todos():
            if proyecto.nombre == nombre:
                return proyecto.uuid
        return None  # "Sin proyecto" o "Todos" no tienen uuid

    def buscar_nombre_proyecto(self, uuid_proyecto):
        # Dado el uuid de un proyecto, devuelve su nombre
        for proyecto in self.servicio_proyecto.buscar_todos():
            if proyecto.uuid == uuid_proyecto:
                return proyecto.nombre
        return "Sin proyecto"

    # ---------- Proyectos ----------
    def llenar_proyectos(self):
        # Llena la lista y los dos combobox con los proyectos actuales
        proyectos = self.servicio_proyecto.buscar_todos()

        self.lista_proyectos.delete(0, tk.END)
        nombres = []
        for proyecto in proyectos:
            self.lista_proyectos.insert(tk.END, proyecto.nombre)
            nombres.append(proyecto.nombre)

        self.combo_proyecto["values"] = ["Sin proyecto"] + nombres
        self.combo_filtro["values"] = ["Todos"] + nombres
        self.combo_proyecto.set("Sin proyecto")
        self.combo_filtro.set("Todos")

    def elegir_proyecto(self, evento):
        # Pasa el nombre del proyecto elegido al campo de texto
        seleccion = self.lista_proyectos.curselection()
        if len(seleccion) == 0:
            return
        proyectos = self.servicio_proyecto.buscar_todos()
        proyecto = proyectos[seleccion[0]]
        self.entrada_proyecto.delete(0, tk.END)
        self.entrada_proyecto.insert(0, proyecto.nombre)

    def crear_proyecto(self):
        nombre = self.entrada_proyecto.get()

        try:
            self.servicio_proyecto.crear_uno(nombre)
        except ValueError as error:
            messagebox.showerror("Dato inválido", str(error))
            return

        self.entrada_proyecto.delete(0, tk.END)
        self.llenar_proyectos()
        # Dejo el proyecto nuevo elegido para la próxima tarea
        self.combo_proyecto.set(nombre.strip())
        self.actualizar_tabla()

    def renombrar_proyecto(self):
        seleccion = self.lista_proyectos.curselection()
        if len(seleccion) == 0:
            messagebox.showinfo("Proyectos", "Selecciona un proyecto de la lista.")
            return

        proyectos = self.servicio_proyecto.buscar_todos()
        proyecto = proyectos[seleccion[0]]
        nuevo_nombre = self.entrada_proyecto.get()

        try:
            self.servicio_proyecto.actualizar_uno(proyecto.uuid, nuevo_nombre)
        except ValueError as error:
            messagebox.showerror("Dato inválido", str(error))
            return

        self.entrada_proyecto.delete(0, tk.END)
        self.llenar_proyectos()
        self.actualizar_tabla()

    def eliminar_proyecto(self):
        seleccion = self.lista_proyectos.curselection()
        if len(seleccion) == 0:
            messagebox.showinfo("Proyectos", "Selecciona un proyecto de la lista.")
            return

        proyectos = self.servicio_proyecto.buscar_todos()
        proyecto = proyectos[seleccion[0]]

        # Pregunto antes de eliminar
        respuesta = messagebox.askyesno(
            "Eliminar proyecto",
            "¿Eliminar el proyecto " + proyecto.nombre + "?\n"
            "Sus tareas quedarán sin proyecto.")
        if respuesta == False:
            return

        self.servicio_proyecto.eliminar_uno(proyecto.uuid)
        self.servicio_tarea.quitar_proyecto(proyecto.uuid)
        self.entrada_proyecto.delete(0, tk.END)
        self.llenar_proyectos()
        self.actualizar_tabla()

    # ---------- Tareas ----------
    def elegir_tarea(self, evento):
        # Pasa los datos de la tarea elegida al formulario para editarla
        seleccion = self.tabla.selection()
        if len(seleccion) == 0:
            return

        # El iid de la fila es el uuid de la tarea (como texto)
        tarea = self.servicio_tarea.buscar_una(UUID(seleccion[0]))
        if tarea is None:
            return

        self.entrada_descripcion.delete(0, tk.END)
        self.entrada_descripcion.insert(0, tarea.descripcion)
        self.var_completada.set(tarea.completada)
        nombre_proyecto = self.buscar_nombre_proyecto(tarea.proyecto_uuid)
        self.combo_proyecto.set(nombre_proyecto)

    def insertar_tarea(self):
        descripcion = self.entrada_descripcion.get()
        completada = self.var_completada.get()
        uuid_proyecto = self.buscar_uuid_proyecto(self.combo_proyecto.get())

        try:
            self.servicio_tarea.crear_una(descripcion, completada, uuid_proyecto)
        except ValueError as error:
            messagebox.showerror("Dato inválido", str(error))
            return

        self.limpiar_campos()
        self.actualizar_tabla()

    def guardar_tarea(self):
        seleccion = self.tabla.selection()
        if len(seleccion) == 0:
            messagebox.showinfo("Editar", "Selecciona una tarea de la tabla.")
            return

        descripcion = self.entrada_descripcion.get()
        completada = self.var_completada.get()
        uuid_proyecto = self.buscar_uuid_proyecto(self.combo_proyecto.get())

        try:
            self.servicio_tarea.actualizar_una(
                UUID(seleccion[0]), descripcion, completada, uuid_proyecto)
        except ValueError as error:
            messagebox.showerror("Dato inválido", str(error))
            return

        self.limpiar_campos()
        self.actualizar_tabla()

    def completar_tarea(self):
        seleccion = self.tabla.selection()
        if len(seleccion) == 0:
            messagebox.showinfo("Completar", "Selecciona una tarea de la tabla.")
            return

        self.servicio_tarea.completar_una(UUID(seleccion[0]))
        self.actualizar_tabla()

    def eliminar_tarea(self):
        seleccion = self.tabla.selection()
        if len(seleccion) == 0:
            messagebox.showinfo("Eliminar", "Selecciona una tarea de la tabla.")
            return

        respuesta = messagebox.askyesno("Eliminar tarea", "¿Eliminar la tarea?")
        if respuesta == False:
            return

        self.servicio_tarea.eliminar_una(UUID(seleccion[0]))
        self.limpiar_campos()
        self.actualizar_tabla()

    # ---------- Tabla y filtro ----------
    def filtrar_tareas(self, evento):
        self.actualizar_tabla()

    def actualizar_tabla(self):
        # Primero borro todas las filas de la tabla
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        # Veo qué proyecto está elegido en el filtro
        filtro = self.combo_filtro.get()
        if filtro == "Todos":
            tareas = self.servicio_tarea.buscar_todas()
        else:
            uuid_proyecto = self.buscar_uuid_proyecto(filtro)
            tareas = self.servicio_tarea.buscar_por_proyecto(uuid_proyecto)

        # Luego agrego una fila por cada tarea
        for tarea in tareas:
            nombre_proyecto = self.buscar_nombre_proyecto(tarea.proyecto_uuid)
            if tarea.completada:
                estado = "Sí"
            else:
                estado = "No"

            self.tabla.insert(
                "", "end", iid=str(tarea.uuid),
                values=(str(tarea.uuid)[:6], tarea.descripcion, nombre_proyecto, estado))

    def limpiar_campos(self):
        self.entrada_descripcion.delete(0, tk.END)
        self.var_completada.set(False)