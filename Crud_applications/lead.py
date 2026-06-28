
class Lead:

    def __init__(self):
        self.lead = []

    def post(self,**kwargs):
        self.lead.append(kwargs)
        print("Lead added !")

    def get(self):
        print(self.lead)

    def retrieve(self,id=None):
        lead_data = [l for l in self.lead if l["id"] == id][0]
        print(lead_data)

    def put(self,id=None,**kwargs):
        data = [d for d in self.lead if d["id"] == id][0]
        data.update(kwargs)
        print("Lead updated !")

    def delete(self,id=None):
        data = [d for d in self.lead if d["id"] == id][0]
        self.lead.remove(data)
        print("Lead deleted !")

