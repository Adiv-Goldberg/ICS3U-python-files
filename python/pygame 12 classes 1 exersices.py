import random


class TICKET:
    def __init__(self):
        self.s_num = random.randint(1,30)
        self.s_row = chr(random.randint(65, 74))
        self.price = 65
        self.refundable = random.choice([True, False])
        
    def print_info(self):
        print(f"Seat Number: {self.s_num}, Seat Row: {self.s_row}")
        print(f"Price: {self.price}")
        print(f"Refundable: {self.refundable} \n")
        
tix1 = TICKET()
tix1.print_info()

tickets = [TICKET() for _ in range(10)]

[ticket.print_info() for ticket in tickets]
         