from ninja import NinjaAPI
from devices.models import Devices , Location
from devices.schemas import DeviceSchema , LocationSchema
from django.shortcuts import get_object_or_404

app = NinjaAPI()

@app.get("devices/" , response=list[DeviceSchema])
def get_device(request):
    return Devices.objects.all()

@app.get("devices/{slug}/" , response=DeviceSchema)
def get_device(request , slug :str):
    device = get_object_or_404(Devices, slug=slug)
    return device


@app.get("location/" , response=list[LocationSchema])
def get_location(request):
    return Devices.objects.all()