#Find the top 3 highest-paid employees:
print(df.nlargest(3, "Salary"))

#Find the 3 lowest-paid employees:
print(df.nsmallest(3, "Salary"))