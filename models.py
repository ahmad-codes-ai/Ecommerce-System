import json


class User():
    def __init__(self,id,name,email,pas,loc):
        self.id = id
        self.name = name
        self.email = email
        self.password = pas 
        self.location = loc

        
class Driver():
    def __init__(self,id,name,email,pas,loc):
        self.id = id
        self.name = name
        self.email = email
        self.password = pas 
        self.location = loc
        self.balance = 0
        self.status = None


class Product():
    def __init__(self,name,cp,sp,quan=0):
        self.name = name
        self.cost_price = cp
        self.selling_price = sp
        self.quantity = quan 
        self.id = self.get_id()

    def get_id(self):
        data = DB.load_products()
        try:
            l = len(data["main_list"])
            p = l+1
            return str(p)
        except:
            p = 1
            return str(p)
        
    def save_product(self):

        d = {'name': self.name,
             'cost_price': self.cost_price,
             'selling_price': self.selling_price,
             'quantity': self.quantity,
             'id': self.id}
        
        data = DB.load_products()

        data["main_list"].append(d)

        DB.put_products(data)


class DB():

    @staticmethod
    def load_products():
        with open('Data/products.json','r') as f:
            data = json.load(f)
        return data

    @staticmethod
    def load_drivers():
        with open('Data/drivers.json','r') as f:
            data = json.load(f)
        return data

    @staticmethod
    def load_users():
        with open('Data/users.json','r') as f:
            data = json.load(f)
        return data

    @staticmethod
    def load_finance():
        with open('Data/finance.json','r') as f:
            data = json.load(f)
        return data

    @staticmethod
    def load_carts():
        with open('Data/carts.json','r') as f:
            data = json.load(f)
        return data

    @staticmethod
    def load_admin():
        with open('Data/admin.json','r') as f:
            data = json.load(f)
        return data

    @staticmethod
    def load_orders():
        with open('Data/orders.json','r') as f:
            data = json.load(f)
        return data

    @staticmethod
    def put_products(data):
        with open('Data/products.json','w') as f:
            json.dump(data,f,indent=4)

    @staticmethod
    def put_drivers(data):
        with open('Data/drivers.json','w') as f:
            json.dump(data,f,indent=4)

    @staticmethod
    def put_users(data):
        with open('Data/users.json','w') as f:
            json.dump(data,f,indent=4)

    @staticmethod
    def put_cart(data):
        print("The put cart is called")
        with open('Data/carts.json','w') as f:
            json.dump(data,f,indent=4)

    @staticmethod
    def put_admin(data):
        with open('Data/admin.json','w') as f:
            json.dump(data,f,indent=4)

    @staticmethod
    def put_finance(data):
        with open('Data/finance.json','w') as f:
            json.dump(data,f,indent=4)

    @staticmethod
    def put_orders(data):
        with open('Data/orders.json','w') as f:
            json.dump(data,f,indent=4)

