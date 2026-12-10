from ui.ventana_app import VentanaApp
from services.servicio_proyecto import ServicioProyecto
from services.servicio_tarea import ServicioTarea

if __name__ == "__main__":
    servicio_proyecto = ServicioProyecto()
    servicio_tarea = ServicioTarea()
    app = VentanaApp(servicio_proyecto, servicio_tarea)
    app.mainloop()