from models.tarea import Tarea
from repositories.repositorio_proyecto import UUID_UNIVERSIDAD, UUID_PERSONAL


class RepositorioTarea:
    # Simula una base de datos de tareas

    def __init__(self):
        self.tareas = [
            Tarea("Hacer la tarea de Lenguaje", False, UUID_UNIVERSIDAD),
            Tarea("Estudiar para el examen", False, UUID_UNIVERSIDAD),
            Tarea("Entregar el informe", True, UUID_UNIVERSIDAD),
            Tarea("Comprar viveres", False, UUID_PERSONAL),
        ]

    def buscar_todas(self):
        return self.tareas

    def crear_una(self, tarea):
        self.tareas.append(tarea)

    def actualizar_una(self, uuid_tarea, descripcion, completada, uuid_proyecto):
        for tarea in self.tareas:
            if tarea.uuid == uuid_tarea:
                tarea.descripcion = descripcion
                tarea.completada = completada
                tarea.proyecto_uuid = uuid_proyecto

    def eliminar_una(self, uuid_tarea):
        # Armo una lista nueva con todas menos la que quiero eliminar
        nueva_lista = []
        for tarea in self.tareas:
            if tarea.uuid != uuid_tarea:
                nueva_lista.append(tarea)
        self.tareas = nueva_lista

    def marcar_completada(self, uuid_tarea):
        for tarea in self.tareas:
            if tarea.uuid == uuid_tarea:
                tarea.completada = True

    def quitar_proyecto(self, uuid_proyecto):
        # Las tareas de ese proyecto se quedan sin proyecto
        for tarea in self.tareas:
            if tarea.proyecto_uuid == uuid_proyecto:
                tarea.proyecto_uuid = None