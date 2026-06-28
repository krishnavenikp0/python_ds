"""
Identify operator [is] : checks two objects pointing to same memory location or not
returns boolean value.
If the points to same memory location, it returns True. If not returns False.

"""

aswin_fav_food = ["biriyani, friedrice"]

anal_fav_food = ["biriyani, friedrice"]

print(aswin_fav_food is anal_fav_food)

person_from_tcr = "hari"

person_from_ekm = "hari"

print(person_from_ekm is person_from_tcr)
