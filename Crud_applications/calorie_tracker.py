
class CalorieTracker:

    def __init__(self):
        
        self.foodlog = []

    def post(self,**kwargs):

        self.foodlog.append(kwargs)
        print("Food logs has been added.")

    def get(self):
        print(self.foodlog)

    def retrieve(self,id=None):
        food_logs = [f for f in self.foodlog if f["id"] == id][0]
        print(food_logs)

    def put(self,id=None,**kwargs):
        data = [d for d in self.foodlog if d["id"] == id][0]
        data.update(kwargs)
        print("Food logs has been updated.")

    def delete(self,id=None):
        log = [l for l in self.foodlog if l["id"] == id][0]
        self.foodlog.remove(log)
        print("Food log has been deleted.")


calorie_instance = CalorieTracker()

calorie_instance.post(id=1,title="Dosa",meal_type="breakfast",calorie=120)
calorie_instance.post(id=2,title="Tea",meal_type="breakfast",calorie=80)
calorie_instance.post(id=3,title="Meals",meal_type="lunch",calorie=230)
calorie_instance.post(id=4,title="Cutlet",meal_type="snack",calorie=95)
calorie_instance.post(id=5,title="Biriyani",meal_type="dinner",calorie=280)

#calorie_instance.get()

#calorie_instance.retrieve(id=3)

calorie_instance.put(id=4,title="sandwich",calorie=105)
calorie_instance.retrieve(id=4)