
ds_students = ["abin","hari","revin","helvin","sreerag"]
da_students = ["kishore","jiny","hari","jhon","revin"]

ds_stds_set = set(ds_students)
da_stds_set = set(da_students)

common_students = ds_stds_set.intersection(da_stds_set)
print("Common students : ",common_students)
