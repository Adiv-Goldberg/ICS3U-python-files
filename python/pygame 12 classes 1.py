
from termios import N_STRIP


class RECORD:
    def __init__(self,f_name,l_name,grade,avg,iep):
        self.first_name = f_name
        self.last_name = l_name
        self.grade = grade
        self.average = avg
        self.has_iep = iep
        
    def print_info(self):
        print(self.first_name)
        print(self.last_name)
        print(self.grade)
        print(self.average)
        print(self.has_iep, "\n")
        
    def print_name(self):
        print(f"{self.last_name}, {self.first_name}")

"""
rec1 = RECORD("fname1", "lname1",1,100,False)
rec2 = RECORD("fname2", "lname2",2,200,True)

rec1.print_info()
rec2.print_info()

rec1.print_name()
rec2.print_name()
"""
n_students = 10
student_records = [RECORD("","",0,0,None) for i in range(N_STRIP)]

for rec in student_records:
    rec.print_info()