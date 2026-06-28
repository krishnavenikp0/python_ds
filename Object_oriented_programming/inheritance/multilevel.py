

class GrandParents:

    def properties(self):

        print("Grand parent properties")

class Parents(GrandParents):

    def house(self):

        print("Parents house")

class Child(Parents):

    def social_media_account(self):

        print("Child social media account")

child_instance = Child()
child_instance.social_media_account()
child_instance.house()
child_instance.properties()
