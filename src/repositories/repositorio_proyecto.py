from uuid import UUID

from models.proyecto import Proyecto

# uuid fijos para que las tareas de ejemplo puedan tener proyecto
UUID_UNIVERSIDAD = UUID("a1b2c3d4-0000-4000-8000-000000000001")
UUID_PERSONAL = UUID("a1b2c3d4-0000-4000-8000-000000000002")


class RepositorioProyecto:
    # Simula una base de datos de proyectos

    def __init__(self):
        self.proyectos = [
            Proyecto("Universidad", UUID_UNIVERSIDAD),
            Proyecto("Personal", UUID_PERSONAL),
        ]

    def buscar_todos(self):
        return self.proyectos

    def crear_uno(self, proyecto):
        self.proyectos.append(proyecto)

    def actualizar_uno(self, uuid_proyecto, nombre):
        for proyecto in self.proyectos:
            if proyecto.uuid == uuid_proyecto:
                proyecto.nombre = nombre

    def eliminar_uno(self, uuid_proyecto):
        # Armo una lista nueva con todos menos el que quiero eliminar
        nueva_lista = []
        for proyecto in self.proyectos:
            if proyecto.uuid != uuid_proyecto:
                nueva_lista.append(proyecto)
        self.proyectos = nueva_lista
        