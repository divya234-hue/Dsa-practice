class student:
  def __init__(self,name,roll_no,marks):
    self.name = name
    self.roll_no = roll_no
    self.marks = marks
s1 = student("divya",21,89)
s2 = student("ritesh",21,87)
print(s1.name,s1.roll_no,s1.marks)
print(s2.name,s2.roll_no,s2.marks)