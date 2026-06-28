
class Dietlens:

    def __init__(self,name,age,gender,height,weight):

        self.name = name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight
        self.food_log = list()

    def add_food_log(self,name=None,calorie=None,meal_type=None):
        self.food_log.append({"name":name,"calorie":calorie,"meal_type":meal_type})

    def list_food_log(self):
        print(self.food_log)

    def summary(self):
        all_calories = [log["calorie"] for log in self.food_log]
        print(sum(all_calories))

        meal_summary = {}
        for log in self.food_log:

            meal_type = log["meal_type"]
            calorie = log["calorie"]

            if meal_type in meal_summary:
                meal_summary[meal_type] += calorie
            else:
                meal_summary[meal_type] = calorie

        print("Meal type summary : ", meal_summary)

diet_lens_instance = Dietlens("aravind",23,"male",182,84)
diet_lens_instance.add_food_log(name="puttu",calorie=180,meal_type="breakfast")
diet_lens_instance.add_food_log(name="tea",calorie=80,meal_type="breakfast")
diet_lens_instance.add_food_log(name="biriyani",calorie=250,meal_type="lunch")
diet_lens_instance.add_food_log(name="friedrice",calorie=280,meal_type="lunch")
diet_lens_instance.add_food_log(name="sandwitch",calorie=210,meal_type="snack")
diet_lens_instance.add_food_log(name="meals",calorie=230,meal_type="dinner")
diet_lens_instance.add_food_log(name="manthi",calorie=310,meal_type="dinner")

diet_lens_instance.list_food_log()
diet_lens_instance.summary()
