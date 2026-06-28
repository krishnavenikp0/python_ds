
class Vehicle:

    def __init__(self):

        self.vehicles = []

    def post(self,**kwargs):
        self.vehicles.append(kwargs)
        print("vehicle added !")

    def get(self):
        print(self.vehicles)

    def retrieve(self,id=None):
        veh_dict = [v for v in self.vehicles if v["id"] == id][0]
        print(veh_dict)

    def put(self,id=None,**kwargs):
        data = [v for v in self.vehicles if v["id"] == id][0]
        data.update(kwargs)
        print("Vehicle updated !")

    def delete(self,id=None):
        data = [d for d in self.vehicles if d["id"] == id][0]
        self.vehicles.remove(data)
        print("Vehicle deleted !") 

vehicle_instance = Vehicle()

vehicle_instance.post(id=101,name="activa",owner_type="first",running_km=8234,fuel_type="petrol",location="tcr",model=2019)
vehicle_instance.post(id=102,name="alto",owner_type="third",running_km=20637,fuel_type="petrol",location="tvm",model=2011)
vehicle_instance.post(id=103,name="cretta",owner_type="first",running_km=12573,fuel_type="diesel",location="kkd",model=2015)
vehicle_instance.post(id=104,name="duke_250",owner_type="second",running_km=5142,fuel_type="petrol",location="ekm",model=2017)
vehicle_instance.post(id=105,name="innova",owner_type="first",running_km=25481,fuel_type="diesel",location="tcr",model=2010)
vehicle_instance.post(id=106,name="thar",owner_type="first",running_km=15762,fuel_type="diesel",location="mlp",model=2020)

vehicle_instance.get()

vehicle_instance.retrieve(id=104)

vehicle_instance.put(id=106,owner_type="second",location="knr")

vehicle_instance.delete(id=102)

vehicle_instance.get()
