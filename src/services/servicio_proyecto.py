from models.proyecto import Proyecto
from repositories.repositorio_proyecto import RepositorioProyecto


class ServicioProyecto:
    def __init__(self):
        self.repositorio_proyecto = RepositorioProyecto()

    def buscar_todos(self):
        return self.repositorio_proyecto.buscar_todos()

    def crear_uno(self, nombre):
        nombre = nombre.strip()
        if nombre == "":
            raise ValueError("El nombre del proyecto es obligatorio.")

        # No puede haber dos proyectos con el mismo nombre
        for proyecto in self.repositorio_proyecto.buscar_todos():
            if proyecto.nombre.lower() == nombre.lower():
                raise ValueError("Ya existe un proyecto con ese nombre.")

        self.repositorio_proyecto.crear_uno(Proyecto(nombre))

    def actualizar_uno(self, uuid_proyecto, nombre):
        nombre = nombre.strip()
        if nombre == "":
            raise ValueError("El nombre del proyecto es obligatorio.")

        # No puede repetirse el nombre de OTRO proyecto
        for proyecto in self.repositorio_proyecto.buscar_todos():
            if proyecto.uuid != uuid_proyecto and proyecto.nombre.lower() == nombre.lower():
                raise ValueError("Ya existe un proyecto con ese nombre.")

        self.repositorio_proyecto.actualizar_uno(uuid_proyecto, nombre)

    def eliminar_uno(self, uuid_proyecto):
        self.repositorio_proyecto.eliminar_uno(uuid_proyecto)