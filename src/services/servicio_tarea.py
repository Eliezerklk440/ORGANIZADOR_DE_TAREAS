from models.tarea import Tarea
from repositories.repositorio_tarea import RepositorioTarea


class ServicioTarea:
    def __init__(self):
        self.repositorio_tarea = RepositorioTarea()

    def buscar_todas(self):
        return self.repositorio_tarea.buscar_todas()

    def buscar_una(self, uuid_tarea):
        for tarea in self.repositorio_tarea.buscar_todas():
            if tarea.uuid == uuid_tarea:
                return tarea
        return None

    def buscar_por_proyecto(self, uuid_proyecto):
        tareas_del_proyecto = []
        for tarea in self.repositorio_tarea.buscar_todas():
            if tarea.proyecto_uuid == uuid_proyecto:
                tareas_del_proyecto.append(tarea)
        return tareas_del_proyecto

    def crear_una(self, descripcion, completada, uuid_proyecto):
        descripcion = descripcion.strip()
        if descripcion == "":
            raise ValueError("La descripción es obligatoria.")

        tarea = Tarea(descripcion, completada, uuid_proyecto)
        self.repositorio_tarea.crear_una(tarea)

    def actualizar_una(self, uuid_tarea, descripcion, completada, uuid_proyecto):
        descripcion = descripcion.strip()
        if descripcion == "":
            raise ValueError("La descripción es obligatoria.")

        self.repositorio_tarea.actualizar_una(
            uuid_tarea, descripcion, completada, uuid_proyecto)

    def eliminar_una(self, uuid_tarea):
        self.repositorio_tarea.eliminar_una(uuid_tarea)

    def completar_una(self, uuid_tarea):
        self.repositorio_tarea.marcar_completada(uuid_tarea)

    def quitar_proyecto(self, uuid_proyecto):
        self.repositorio_tarea.quitar_proyecto(uuid_proyecto)