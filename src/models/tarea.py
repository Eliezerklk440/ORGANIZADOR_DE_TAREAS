from dataclasses import dataclass, field
from typing import Optional
from uuid import uuid4, UUID


@dataclass
class Tarea:
    descripcion: str
    completada: bool = False
    # uuid del proyecto al que pertenece (None = sin proyecto)
    proyecto_uuid: Optional[UUID] = None
    uuid: UUID = field(default_factory=uuid4)