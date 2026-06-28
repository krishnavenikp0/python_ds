"""
Mobile Data Usage
A user has a 2GB/day data plan for 28 days.

Task:

 Calculate total data available in the month
* If the user consumes 1.5GB daily, calculate remaining data at the end

"""
data = 2
data_plan = 28

total_data = data_plan * data
print("Total data available in the month: ",total_data)

used_data = 1.5
total_used_data = used_data * data_plan
rem_data = total_data - total_used_data

print("Remaining data: ",rem_data)
