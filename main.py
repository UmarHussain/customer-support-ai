print("AI Customer Support and Issue Management System")


complaint_id:int = 1001
customer_name:str = "Ahmed Khan"
customer_email:str = "ahmed.khan@gmail.com"
complaint_description:str = "My laptop has arrived"
order_amount:float = 123.0
is_resolved:bool = False
resolution:str|None = None
priority:str = 'HIGH'

print(type(customer_email))
print(type(customer_name))
print(type(is_resolved))
print(type(order_amount))

a = 100
b = a

print(id(a))
print(id(b))

a = 200

print(id(a))
print(id(b))

print(a)
print(b)


