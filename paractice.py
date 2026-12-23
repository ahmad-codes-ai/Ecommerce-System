# def add_to_cart(uid,pid,quan):
#     users = models.DB.load_users()
#     carts = models.DB.load_carts()

#     for user in users['main_list']:
#         if user['id'] == uid:
#             print("I entered inside")
#             for cart in carts['main_list']:
#                 print(f"The type of cart id and id = {type(cart['id'])} and {cart['id']} while needed {uid}")

#                 if cart['id'] == uid:
#                     cart['items'].append((pid,quan))
#                     models.DB.put_cart(carts)
#                     return True

#             c = {'id':uid,'items':[(pid,quan)]}
#             carts['main_list'].append(c)
#             models.DB.put_cart(carts)
#             return True
        
#     return False

