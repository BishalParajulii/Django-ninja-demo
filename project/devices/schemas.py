from ninja import ModelSchema
from devices.models import Devices , Location

class LocationSchema(ModelSchema):
    class Meta:
        model = Location
        fields = ('id' , 'name')
        
class DeviceSchema(ModelSchema):
    location : LocationSchema | None = None
    class Meta:
        model = Devices
        fields = ('id' , 'name' , 'slug' , 'location')