
class Expense:

    def __init__(self):
        self.expenses = []

    def post(self,**exp):
        self.expenses.append(exp)
        print("Expense added !")

    def get(self):
        print(self.expenses)

    def retrieve(self,id=None):
        exp_data = [e for e in self.expenses if e["id"] == id][0]
        print(exp_data)

    def put(self,id=None,**exp):
        data = [d for d in self.expenses if d["id"] == id][0]
        data.update(exp)
        print("Expense updated !")

    def delete(self,id=None):
        data = [d for d in self.expenses if d["id"] == id][0]
        self.expenses.remove(data)
        print("Expense deleted !")

expense_instance = Expense()

expense_instance.post(id=1,amt=1500,pay_mode="cash",category="grocery")
expense_instance.post(id=2,amt=740,pay_mode="gpay",category="food")
expense_instance.post(id=3,amt=370,pay_mode="cash",category="fruits")
expense_instance.post(id=4,amt=2130,pay_mode="gpay",category="medicine")
expense_instance.post(id=5,amt=1000,pay_mode="card",category="fuel")
expense_instance.post(id=6,amt=4000,pay_mode="gpay",category="clothing")
expense_instance.post(id=7,amt=1180,pay_mode="gpay",category="grocery")
expense_instance.post(id=8,amt=1260,pay_mode="cash",category="food")
expense_instance.post(id=9,amt=500,pay_mode="card",category="fuel")

expense_instance.get()

expense_instance.retrieve(id=5)

expense_instance.put(id=6,pay_mode="card")

expense_instance.delete(id=9)

expense_instance.get()
