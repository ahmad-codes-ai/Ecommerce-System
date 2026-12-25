import models



def add_product(name,cp,sp,quan):
    cost = cp * quan
    bal = get_admin_balance()
    if admin_can_afford(cost):
        product = models.Product(name,cp,sp,quan)
        product.save_product()

        update_admin_balance(bal-cost)
        add_log_finance('add_prod',-cost)
        add_total_spent_finance(cost)
        return True   # chnaged from returning the product
    return False


def restock_product(id,quan):
    print(f"I was called with id: {id} and quan: {quan}")
    bal = get_admin_balance()
    products = models.DB.load_products()
    for product in products['main_list']:
        if product['id'] == str(id):
            cp = product['cost_price']
            cost = cp * quan
            if admin_can_afford(cost):
                product['quantity']+=quan
                models.DB.put_products(products)

                update_admin_balance(bal - cost)
                add_log_finance('restock_prod',-cost)
                add_total_spent_finance(cost)

                print("Going to hit true in restock")
                return True
            else:
                print("Hitting the false on admin can afford")
                return False
    print("id never matched")
    return False



def sell_prod(id,quan):
    products = models.DB.load_products()

    for product in products['main_list']:
        if str(product['id']) == str(id):
            print("from sell prod i passed id check")
            if product['quantity'] - quan > 0:
                print("from sell prod i passed quan check")
                product['quantity']-=quan
                total = product['selling_price'] * quan
                cost = product['cost_price'] * quan
                models.DB.put_products(products)

                update_admin_balance(get_admin_balance() + total)    
                put_sold_product(id,quan)
                add_revenu_finance(total)
                add_log_finance('sold_prod',total)
                add_profit_finance(total - cost)
                return True
            else:
                print("in sell prod will hit false bcz of quan")
                return False
        
    print("in sell prod will hit false bcz of ")
    return False

        

def show_products():

    products = models.DB.load_products()
    
    for product in products['main_list']:
        print(f"{product['id']} \t \t {product['name']} \t \t {product['selling_price']}$")


def get_products():

    products = models.DB.load_products()

    return products



def get_admin_balance():
    data = models.DB.load_admin()
    return data['balance']

def update_admin_balance(bal):
    data = models.DB.load_admin()
    data['balance'] = bal
    models.DB.put_admin(data)

def add_log_finance(task,amount):
    finance = models.DB.load_finance()
    d = {'task':task,'amount':amount}
    finance['logs'].append(d)
    models.DB.put_finance(finance)


def add_total_spent_finance(amount):
    finance = models.DB.load_finance()
    finance['total_spent']+=amount
    models.DB.put_finance(finance)


def add_profit_finance(amount):
    finance = models.DB.load_finance()
    finance['total_profit']+=amount
    models.DB.put_finance(finance)

def add_revenu_finance(amount):
    finance = models.DB.load_finance()
    finance['total_revenu']+=amount
    models.DB.put_finance(finance)

def admin_can_afford(amount):
    balance = get_admin_balance()

    if balance >= amount:
        return True
    return False


def get_product_sale_price(id):
    products = models.DB.load_products()

    for product in products['main_list']:
        if str(product['id']) == str(id):
            return product['selling_price']
    return False 


def get_product_cost_price(id):
    products = models.DB.load_products()

    for product in products['main_list']:
        if str(product['id']) == str(id):
            return product['cost_price']
    return False 

 
def get_cart_total(cart):
    total = 0
    for id,quan in cart['items']:
        price = get_product_sale_price(id) * quan
        total+=price
    return total 


def get_cart_cost(cart):
    total = 0
    for id,quan in cart['items']:
        price = get_product_cost_price(id) * quan
        total+=price
    return total



def checkout(user_id,user_location,):   # Will get customer dict

    # This is returning false while creating the order and thats why finance and all is never runned but order created
    # Thats why ai says error occured while order has still been placed 


    user_cart = get_user_cart(user_id)

    if len(user_cart['items']) > 0:

        # Order Related Logic
        orders = models.DB.load_orders()
        cart_total = get_cart_total(user_cart)
        cart_cost = get_cart_cost(user_cart)
        order_id = f"{user_id}_{len(orders)}"

        for id,quan in user_cart['items']:
            result = sell_prod(str(id),quan)

        if result:
            # Selling and updating product and finance

            d = {'products':user_cart['items'],'total':cart_total,'status':'pending','driver_id':None,'city':user_location}
            orders[order_id] = d      
            models.DB.put_orders(orders)

            clear_cart(user_id) 
            return order_id
        
        else:
            return False

    return False


def product_exist(id):
    products = models.DB.load_products()

    for product in products['main_list']:
        if str(product['id']) == str(id):
            return True
    return False  


def get_product_stock(id):
    products = models.DB.load_products()

    for product in products['main_list']:
        if str(product['id']) == str(id):
            return product['quantity']
        return False


def show_all_orders(customer_id):

    orders = models.DB.load_orders()

    for order,details in orders.items():
        cust = order.split('_')
        if int(cust[0]) == customer_id:
            print(f"{order} - {orders[order]['total']} - {orders[order]['status']}")
            return {'order_id':order,'order_total':orders[order]['total'],'status':orders[order]['status']}



def show_order_details(id):
    orders = models.DB.load_orders()

    for order in orders:
        if order == id:
            return orders[order]
    return False


def put_sold_product(id,quan):
    finance = models.DB.load_finance()
    id = str(id)
    if id in finance['sold_products_count']:
        finance['sold_products_count'][id]+=quan
    else:
        finance['sold_products_count'][id] = quan
    models.DB.put_finance(finance)



# Driver Related Functions 

def get_orders_by_city(location):
    orders = models.DB.load_orders()
    result = []

    for order in orders:
        if orders[order]['city'].lower().strip() == location.lower().strip():
            result.append(order)
    return result



def show_order(id):
    orders = models.DB.load_orders()

    for order in orders:
        if order == id:
            print(orders[order])
            return True
    return False


def order_exist(id):
    orders = models.DB.load_orders()

    for order in orders:
        if order == id:
            return True
    return False


def get_order_status(id):
    if order_exist(id):
        orders = models.DB.load_orders()

        for order in orders:
            if order == id:
                return orders[order]['status']
    else:
        return False



def assign_driver_order(order_id,driver_id):
    orders = models.DB.load_orders()

    for order in orders:
        if order == order_id:
            if orders[order]['status'] == 'pending':
                orders[order]['status'] = 'assigned'
                orders[order]['driver_id'] = driver_id
    
    models.DB.put_orders(orders)


def get_driver_active_orders_count(id):
    orders = models.DB.load_orders()
    count = 0

    for order in orders:
        if order == id:
            count+=1
    return count


def get_driver_active_orders_details(id):
    orders = models.DB.load_orders()
    result = []

    for order in orders:
        if orders[order]['driver_id'] == id and orders[order]['status'] == 'assigned':
            result.append([order,[orders[order]['total']]])

    return result


def complete_delivery(order_id):
    orders = models.DB.load_orders()
    driver_earning = 7

    for order in orders:
        if order == order_id:
            orders[order]['status'] = 'delivered'  
            update_admin_balance(get_admin_balance() - driver_earning)
            add_log_finance('delivery_cost',-driver_earning)
            add_total_spent_finance(driver_earning)
            update_driver_earning(orders[order]['driver_id'],driver_earning)
    models.DB.put_orders(orders)
            

def update_driver_earning(id,amount):
    drivers = models.DB.load_drivers()
    
    for driver in drivers['main_list']:
        if driver['id'] == id:
            driver['earning']+=amount
            models.DB.put_drivers(drivers)
            return True
    return False 


def get_driver_earning(id):
    drivers = models.DB.load_drivers()

    for driver in drivers['main_list']:
        if driver['id'] == id:
            return driver['earning']
    return False


def get_completed_orders_rider(id):
    orders = models.DB.load_orders()
    result = []

    for order in orders:
        if orders[order]['driver_id'] == id:
            result.append([order,orders[order]['total']])

    return result



# User related new methods


def user_exist(uid):
    users = models.DB.load_users()

    for user in users['main_list']:
        if user['id'] == uid:
            return True
    return False


def get_user_cart(uid):
    carts = models.DB.load_carts()

    for cart in carts['main_list']:
        if cart['id'] == uid:
            return cart

    d = {'id':uid,'items':[]}
    carts['main_list'].append(d)
    models.DB.put_cart(carts)

    return d


def item_in_cart(uid,pid):

    user_cart = get_user_cart(uid)

    if user_exist(uid):
        for p,q in user_cart['items']:
            if p == pid:
                return True
        return False
    
    return False


def increase_quantity_cart(uid,pid,quan):

    if user_exist(uid):
        user_cart = get_user_cart(uid)
        idx = 0

        for p,q in user_cart['items']:
            idx+=1
            
            if p == pid:
                q += quan
                user_cart['items'][idx-1][-1] = q
                update_user_cart(uid,pid,q)

                # print(f"q new val: {q}")  # Need to put this back in the user_cart and then in main json file
                # print(f"The cart of user is right now : {user_cart}")
                # models.DB.put_cart(carts)
                return True
        return False
    return False


def update_user_cart(uid,pid,quan):   # This has problems
    carts = models.DB.load_carts()
    user_cart = get_user_cart(uid)
    if item_in_cart(uid,pid):

        for cart in carts['main_list']:
            if cart['id'] == uid:  
                for item in cart['items']:
                    if item[0] == pid:
                        item[1] = quan
                        models.DB.put_cart(carts)
                        return True                    
    else:

        for cart in carts['main_list']:
            if cart['id'] == uid:
                cart['items'].append([pid,quan])
                models.DB.put_cart(carts)
                return True
            
    return False



def add_to_cart(uid,pid,quan):
    carts = models.DB.load_carts()

    if user_exist(uid):
        user_cart = get_user_cart(uid)

        if item_in_cart(uid,pid):
            increase_quantity_cart(uid,pid,quan)   # This is not updating carts.json
            return True
        
        user_cart['items'].append([pid,quan])
        return update_user_cart(uid,pid,quan)
    else:
        return False

def remove_item_from_cart(uid,pid):
    carts = models.DB.load_carts()
    idx = 0
    for cart in carts['main_list']:
        if cart['id'] == uid:

            for product in cart['items']:
                idx+=1
                if product[0] == pid:
                    del cart['items'][idx-1]
                    models.DB.put_cart(carts)
                    return True
    return False


def clear_cart(uid):
    carts = models.DB.load_carts()
    for cart in carts['main_list']:
        if cart['id'] == uid:
            cart['items'] = []
            models.DB.put_cart(carts)
            return True
    return False


# In orders the cart total is 