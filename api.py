"""API REST de incidencias. Primera entrega: persistencia en memoria."""

from enum import Enum
from threading import Lock

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field


class Estado(str, Enum):
    ABIERTA = "abierta"
    EN_CURSO = "en_curso"
    CERRADA = "cerrada"


class IncidenciaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")
    titulo: str = Field(min_length=3, max_length=120)
    descripcion: str = Field(min_length=10, max_length=2000)


class IncidenciaSalida(IncidenciaEntrada):
    id: int
    estado: Estado


class CambioEstado(BaseModel):
    model_config = ConfigDict(extra="forbid")
    estado: Estado


class RepositorioMemoria:
    """Repositorio provisional; se reemplaza por una base de datos en la fase 2."""

    def __init__(self) -> None:
        self._datos: dict[int, IncidenciaSalida] = {}
        self._siguiente_id = 1
        self._lock = Lock()

    def listar(self) -> list[IncidenciaSalida]:
        with self._lock:
            return list(self._datos.values())

    def obtener(self, incidencia_id: int) -> IncidenciaSalida | None:
        with self._lock:
            return self._datos.get(incidencia_id)

    def crear(self, entrada: IncidenciaEntrada) -> IncidenciaSalida:
        with self._lock:
            incidencia = IncidenciaSalida(
                id=self._siguiente_id,
                titulo=entrada.titulo,
                descripcion=entrada.descripcion,
                estado=Estado.ABIERTA,
            )
            self._datos[incidencia.id] = incidencia
            self._siguiente_id += 1
            return incidencia

    def cambiar_estado(self, incidencia_id: int, cambio: CambioEstado) -> IncidenciaSalida | None:
        with self._lock:
            original = self._datos.get(incidencia_id)
            if original is None:
                return None
            actualizado = original.model_copy(update={"estado": cambio.estado})
            self._datos[incidencia_id] = actualizado
            return actualizado


def create_app() -> FastAPI:
    """Crea una instancia independiente, facilitando pruebas aisladas."""
    app = FastAPI(title="ServiceDesk Lab", version="0.1.0")
    repositorio = RepositorioMemoria()

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"estado": "ok"}

    @app.get("/incidencias", response_model=list[IncidenciaSalida])
    def listar_incidencias() -> list[IncidenciaSalida]:
        return repositorio.listar()

    @app.get("/incidencias/{incidencia_id}", response_model=IncidenciaSalida)
    def consultar_incidencia(incidencia_id: int) -> IncidenciaSalida:
        incidencia = repositorio.obtener(incidencia_id)
        if incidencia is None:
            raise HTTPException(status_code=404, detail="Incidencia no encontrada")
        return incidencia

    @app.post("/incidencias", response_model=IncidenciaSalida, status_code=status.HTTP_201_CREATED)
    def crear_incidencia(entrada: IncidenciaEntrada) -> IncidenciaSalida:
        return repositorio.crear(entrada)

    @app.patch("/incidencias/{incidencia_id}/estado", response_model=IncidenciaSalida)
    def actualizar_estado(incidencia_id: int, cambio: CambioEstado) -> IncidenciaSalida:
        incidencia = repositorio.cambiar_estado(incidencia_id, cambio)
        if incidencia is None:
            raise HTTPException(status_code=404, detail="Incidencia no encontrada")
        return incidencia

    return app


app = create_app()
