"""
Task 3: Hotel Room Allocation
Hill View Hotel tracked room occupancy as follows:

rooms = {"101": "Alice", "102": "Bob", "103": "Charlie"}

During the evening:
- A new guest "Daisy" was checked into room 104.
- Room 102 was vacated after Bob checked out.
- A last-minute cancellation happened for the most recently allocated room just after the manager backed up the current allocation.
"""
rooms = {"101": "Alice", "102": "Bob", "103": "Charlie"}

room2 = dict(rooms)
room2.update({"104"} ,{"Daisy"})
print(room2) 
room2.pop("102")
print(room2)
room2.pop("104")
print(room2)
