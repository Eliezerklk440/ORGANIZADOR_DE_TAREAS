from dataclasses import dataclass, field
from uuid import uuid4, UUID


@dataclass
class Proyecto:
    nombre: str
    uuid: UUID = field(default_factory=uuid4)