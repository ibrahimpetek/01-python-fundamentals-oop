# def toplam (*args):
#     print(args)
#     print(type(args))
#     result = 0
#     for i in args:
#         result += i
#     return args    
# result = toplam(10,20)
# result = toplam(10,20,30)
# result = toplam(10,20,30,40)


def display_user(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} {value}")
    print("\n")    

display_user(username= "ibrahimpetek")
display_user(username= "ibrahimpetek", email="ibrahimpetek@gmail.com")

