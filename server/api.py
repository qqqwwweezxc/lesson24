from ninja import Router
from typing import List

from .models import Server, Metric
from .schema import *

router = Router()


@router.get("/", response=List[ServerSchema])
def get_servers(request):
    return Server.objects.all()


@router.post("/")
def create_server(
        request,
        payload: ServerCreateSchema
):

    server = Server.objects.create(
        name=payload.name,
        ip_address=payload.ip_address
    )

    return {
        "success": True,
        "id": server.id
    }


@router.get("/{server_id}")
def get_server(
        request,
        server_id: int
):

    return Server.objects.get(
        id=server_id
    )


@router.put("/{server_id}/status")
def update_status(
        request,
        server_id: int,
        status: str
):

    server = Server.objects.get(
        id=server_id
    )

    server.status = status
    server.save()

    return {"success": True}


@router.delete("/{server_id}")
def delete_server(
        request,
        server_id: int
):

    Server.objects.get(
        id=server_id
    ).delete()

    return {"success": True}


@router.post("/{server_id}/metrics")
def add_metric(
        request,
        server_id: int,
        payload: MetricCreateSchema
):

    metric = Metric.objects.create(
        server_id=server_id,
        cpu_usage=payload.cpu_usage,
        memory_usage=payload.memory_usage,
        load_average=payload.load_average
    )

    alert = None

    if payload.cpu_usage > 90:
        alert = "CPU critical"

    if payload.memory_usage > 90:
        alert = "Memory critical"

    return {
        "success": True,
        "alert": alert
    }


@router.get(
    "/{server_id}/metrics",
    response=List[MetricSchema]
)
def get_metrics(
        request,
        server_id: int
):

    return Metric.objects.filter(
        server_id=server_id
    )


