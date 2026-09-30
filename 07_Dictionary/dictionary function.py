student={"name":"muhammad farooq",
         "marks":{"english":"80",
                  "phy":"75",
                  "chem":"78"}
                  }

print(student.keys())
print(list(student.keys()))
print(len(list(student.keys())))
print(student.values())
print(list(student.values()))
print(len(list(student.values())))
print(student.items())
print(list(student.items()))
print(student["name"])
print(student.get("name"))
student.update({"city":"bahawalpur"})
print(student)