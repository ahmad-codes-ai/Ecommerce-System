from services import *
from analytics import *


ADMIN_TOOLS = {
    # Analytics - Finance
    'show_total_spent': {
        'function': show_total_spent,
        'schema': {
            'name': 'show_total_spent',
            'description': 'Get the total amount spent from finance records',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'show_total_revenu': {
        'function': show_total_revenu,
        'schema': {
            'name': 'show_total_revenu',
            'description': 'Get the total revenue from finance records',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'show_total_profits': {
        'function': show_total_profits,
        'schema': {
            'name': 'show_total_profits',
            'description': 'Get the total profit from finance records',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'show_all_logs': {
        'function': show_all_logs,
        'schema': {
            'name': 'show_all_logs',
            'description': 'Get all financial transaction logs',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    # Analytics - Orders
    'get_total_orders': {
        'function': get_total_orders,
        'schema': {
            'name': 'get_total_orders',
            'description': 'Get the total number of orders',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'get_pending_orders': {
        'function': get_pending_orders,
        'schema': {
            'name': 'get_pending_orders',
            'description': 'Get a list of all pending orders with their totals',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'get_delivered_orders': {
        'function': get_delivered_orders,
        'schema': {
            'name': 'get_delivered_orders',
            'description': 'Get a list of all delivered orders with their totals',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'get_assigned_orders': {
        'function': get_assigned_orders,
        'schema': {
            'name': 'get_assigned_orders',
            'description': 'Get a list of all assigned orders with their totals',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    # Analytics - Products
    'total_number_of_products': {
        'function': total_number_of_products,
        'schema': {
            'name': 'total_number_of_products',
            'description': 'Get the total number of products in the inventory',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'get_low_stock_products': {
        'function': get_low_stock_products,
        'schema': {
            'name': 'get_low_stock_products',
            'description': 'Get IDs of products with quantity less than 5',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'get_out_of_stock_products': {
        'function': get_out_of_stock_products,
        'schema': {
            'name': 'get_out_of_stock_products',
            'description': 'Get IDs of products that are out of stock (quantity is 0)',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'get_total_inventory_value': {
        'function': get_total_inventory_value,
        'schema': {
            'name': 'get_total_inventory_value',
            'description': 'Calculate the total selling value of all products in inventory',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'get_top_sold_products': {
        'function': get_top_sold_products,
        'schema': {
            'name': 'get_top_sold_products',
            'description': 'Get the top n most sold product IDs',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'n': {
                        'type': 'INTEGER',
                        'description': 'The number of top sold products to return'
                    }
                },
                'required': ['n']
            }
        }
    },
    'most_sold_product': {
        'function': most_sold_product,
        'schema': {
            'name': 'most_sold_product',
            'description': 'Get the single most sold product ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    # Services - Products & Inventory
    'add_product': {
        'function': add_product,
        'schema': {
            'name': 'add_product',
            'description': 'Add a new product to inventory if admin can afford the cost',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'name': {
                        'type': 'STRING',
                        'description': 'The name of the product'
                    },
                    'cp': {
                        'type': 'NUMBER',
                        'description': 'The cost price of the product'
                    },
                    'sp': {
                        'type': 'NUMBER',
                        'description': 'The selling price of the product'
                    },
                    'quan': {
                        'type': 'INTEGER',
                        'description': 'The initial stock quantity of the product'
                    }
                },
                'required': ['name', 'cp', 'sp', 'quan']
            }
        }
    },
    'restock_product': {
        'function': restock_product,
        'schema': {
            'name': 'restock_product',
            'description': 'Restock an existing product by ID if admin can afford the cost',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the product to restock'
                    },
                    'quan': {
                        'type': 'INTEGER',
                        'description': 'The quantity to add to stock'
                    }
                },
                'required': ['id', 'quan']
            }
        }
    },
    'sell_prod': {
        'function': sell_prod,
        'schema': {
            'name': 'sell_prod',
            'description': 'Sell a specified quantity of a product and update finances',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the product to sell'
                    },
                    'quan': {
                        'type': 'INTEGER',
                        'description': 'The quantity to sell'
                    }
                },
                'required': ['id', 'quan']
            }
        }
    },
    'get_products': {
        'function': get_products,
        'schema': {
            'name': 'get_products',
            'description': 'Return all products with full details (id, name, cost_price, selling_price, quantity)',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'show_products': {
        'function': show_products,
        'schema': {
            'name': 'show_products',
            'description': 'Print all products with their IDs, names, and selling prices (prefer get_products to return data)',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'product_exist': {
        'function': product_exist,
        'schema': {
            'name': 'product_exist',
            'description': 'Check if a product exists by ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the product'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_product_stock': {
        'function': get_product_stock,
        'schema': {
            'name': 'get_product_stock',
            'description': 'Get the current stock quantity of a product by ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the product'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_product_sale_price': {
        'function': get_product_sale_price,
        'schema': {
            'name': 'get_product_sale_price',
            'description': 'Get the selling price of a product by ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the product'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_product_cost_price': {
        'function': get_product_cost_price,
        'schema': {
            'name': 'get_product_cost_price',
            'description': 'Get the cost price of a product by ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the product'
                    }
                },
                'required': ['id']
            }
        }
    },
    # Services - Admin & Finance
    'get_admin_balance': {
        'function': get_admin_balance,
        'schema': {
            'name': 'get_admin_balance',
            'description': 'Get the current admin balance',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'update_admin_balance': {
        'function': update_admin_balance,
        'schema': {
            'name': 'update_admin_balance',
            'description': 'Update the admin balance to a new value',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'bal': {
                        'type': 'NUMBER',
                        'description': 'The new balance amount'
                    }
                },
                'required': ['bal']
            }
        }
    },
    'admin_can_afford': {
        'function': admin_can_afford,
        'schema': {
            'name': 'admin_can_afford',
            'description': 'Check whether the admin balance is sufficient to cover a given amount',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'amount': {
                        'type': 'NUMBER',
                        'description': 'The amount to check against admin balance'
                    }
                },
                'required': ['amount']
            }
        }
    },
    'add_log_finance': {
        'function': add_log_finance,
        'schema': {
            'name': 'add_log_finance',
            'description': 'Add a new transaction entry to the finance logs',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'task': {
                        'type': 'STRING',
                        'description': 'Description or type of the financial task'
                    },
                    'amount': {
                        'type': 'NUMBER',
                        'description': 'The transaction amount (negative for expenses, positive for income)'
                    }
                },
                'required': ['task', 'amount']
            }
        }
    },
    'add_total_spent_finance': {
        'function': add_total_spent_finance,
        'schema': {
            'name': 'add_total_spent_finance',
            'description': 'Add an amount to total_spent in finance records',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'amount': {
                        'type': 'NUMBER',
                        'description': 'The expense amount to add'
                    }
                },
                'required': ['amount']
            }
        }
    },
    'add_profit_finance': {
        'function': add_profit_finance,
        'schema': {
            'name': 'add_profit_finance',
            'description': 'Add an amount to total_profit in finance records',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'amount': {
                        'type': 'NUMBER',
                        'description': 'The profit amount to add'
                    }
                },
                'required': ['amount']
            }
        }
    },
    'add_revenu_finance': {
        'function': add_revenu_finance,
        'schema': {
            'name': 'add_revenu_finance',
            'description': 'Add an amount to total_revenu in finance records',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'amount': {
                        'type': 'NUMBER',
                        'description': 'The revenue amount to add'
                    }
                },
                'required': ['amount']
            }
        }
    },
    'put_sold_product': {
        'function': put_sold_product,
        'schema': {
            'name': 'put_sold_product',
            'description': 'Record the quantity sold for a product ID in finance sold_products_count',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the sold product'
                    },
                    'quan': {
                        'type': 'INTEGER',
                        'description': 'The quantity sold'
                    }
                },
                'required': ['id', 'quan']
            }
        }
    },
    # Services - Orders
    'show_order_details': {
        'function': show_order_details,
        'schema': {
            'name': 'show_order_details',
            'description': 'Get the details of an order by order ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'STRING',
                        'description': 'The ID of the order'
                    }
                },
                'required': ['id']
            }
        }
    },
    'show_all_orders': {
        'function': show_all_orders,
        'schema': {
            'name': 'show_all_orders',
            'description': 'Print all orders placed by a specific customer ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'customer_id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the customer whose orders to display'
                    }
                },
                'required': ['customer_id']
            }
        }
    },
    'order_exist': {
        'function': order_exist,
        'schema': {
            'name': 'order_exist',
            'description': 'Check if an order exists by order ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'STRING',
                        'description': 'The ID of the order'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_order_status': {
        'function': get_order_status,
        'schema': {
            'name': 'get_order_status',
            'description': 'Get the current status of an order by order ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'STRING',
                        'description': 'The ID of the order'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_orders_by_city': {
        'function': get_orders_by_city,
        'schema': {
            'name': 'get_orders_by_city',
            'description': 'Get a list of order IDs for a given city',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'location': {
                        'type': 'STRING',
                        'description': 'The city name to filter orders by'
                    }
                },
                'required': ['location']
            }
        }
    },
    # Services - Drivers
    'assign_driver_order': {
        'function': assign_driver_order,
        'schema': {
            'name': 'assign_driver_order',
            'description': 'Assign a pending order to a driver',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'order_id': {
                        'type': 'STRING',
                        'description': 'The ID of the order to assign'
                    },
                    'driver_id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the driver'
                    }
                },
                'required': ['order_id', 'driver_id']
            }
        }
    },
    'get_driver_active_orders_count': {
        'function': get_driver_active_orders_count,
        'schema': {
            'name': 'get_driver_active_orders_count',
            'description': 'Get the count of active orders for a driver',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the driver'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_driver_active_orders_details': {
        'function': get_driver_active_orders_details,
        'schema': {
            'name': 'get_driver_active_orders_details',
            'description': 'Get details of active assigned orders for a driver',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the driver'
                    }
                },
                'required': ['id']
            }
        }
    },
    'complete_delivery': {
        'function': complete_delivery,
        'schema': {
            'name': 'complete_delivery',
            'description': 'Mark an order as delivered and update driver earnings and admin finances',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'order_id': {
                        'type': 'STRING',
                        'description': 'The ID of the delivered order'
                    }
                },
                'required': ['order_id']
            }
        }
    },
    'update_driver_earning': {
        'function': update_driver_earning,
        'schema': {
            'name': 'update_driver_earning',
            'description': 'Add an earning amount to a driver',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the driver'
                    },
                    'amount': {
                        'type': 'NUMBER',
                        'description': 'The earning amount to add'
                    }
                },
                'required': ['id', 'amount']
            }
        }
    },
    'get_driver_earning': {
        'function': get_driver_earning,
        'schema': {
            'name': 'get_driver_earning',
            'description': 'Get the total earnings of a driver by ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the driver'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_completed_orders_rider': {
        'function': get_completed_orders_rider,
        'schema': {
            'name': 'get_completed_orders_rider',
            'description': 'Get all orders associated with a rider',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the rider'
                    }
                },
                'required': ['id']
            }
        }
    },
    # Services - Users & Carts
    'user_exist': {
        'function': user_exist,
        'schema': {
            'name': 'user_exist',
            'description': 'Check if a user exists by user ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'uid': {
                        'type': 'INTEGER',
                        'description': 'The ID of the user'
                    }
                },
                'required': ['uid']
            }
        }
    },
    'get_user_cart': {
        'function': get_user_cart,
        'schema': {
            'name': 'get_user_cart',
            'description': 'Get the cart dictionary for a specific user ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'uid': {
                        'type': 'INTEGER',
                        'description': 'The ID of the user'
                    }
                },
                'required': ['uid']
            }
        }
    }
}


CUSTOMER_TOOLS = {
    'get_products': {
        'function': get_products,
        'schema': {
            'name': 'get_products',
            'description': 'Return all products with their IDs, names, prices, and stock quantities',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'show_products': {
        'function': show_products,
        'schema': {
            'name': 'show_products',
            'description': 'Print all products with their IDs, names, and selling prices (prefer get_products to return data)',
            'parameters': {
                'type': 'OBJECT',
                'properties': {},
                'required': []
            }
        }
    },
    'get_product_sale_price': {
        'function': get_product_sale_price,
        'schema': {
            'name': 'get_product_sale_price',
            'description': 'Get the selling price of a product by ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the product'
                    }
                },
                'required': ['id']
            }
        }
    },
    'product_exist': {
        'function': product_exist,
        'schema': {
            'name': 'product_exist',
            'description': 'Check if a product exists by ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the product'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_product_stock': {
        'function': get_product_stock,
        'schema': {
            'name': 'get_product_stock',
            'description': 'Get the current stock quantity of a product by ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the product'
                    }
                },
                'required': ['id']
            }
        }
    },
    'user_exist': {
        'function': user_exist,
        'schema': {
            'name': 'user_exist',
            'description': 'Check if a user exists by user ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'uid': {
                        'type': 'INTEGER',
                        'description': 'The ID of the user'
                    }
                },
                'required': ['uid']
            }
        }
    },
    'get_user_cart': {
        'function': get_user_cart,
        'schema': {
            'name': 'get_user_cart',
            'description': 'Get the cart dictionary for a specific user ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'uid': {
                        'type': 'INTEGER',
                        'description': 'The ID of the user'
                    }
                },
                'required': ['uid']
            }
        }
    },
    'item_in_cart': {
        'function': item_in_cart,
        'schema': {
            'name': 'item_in_cart',
            'description': 'Check if a product is already in the user cart',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'uid': {
                        'type': 'INTEGER',
                        'description': 'The ID of the user'
                    },
                    'pid': {
                        'type': 'INTEGER',
                        'description': 'The ID of the product'
                    }
                },
                'required': ['uid', 'pid']
            }
        }
    },
    'get_cart_total': {
        'function': get_cart_total,
        'schema': {
            'name': 'get_cart_total',
            'description': 'Calculate the total selling price of items in a cart dictionary',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'cart': {
                        'type': 'OBJECT',
                        'description': 'The cart dictionary containing an items list of [product_id, quantity] pairs',
                        'properties': {
                            'items': {
                                'type': 'ARRAY',
                                'description': 'List of [product_id, quantity] pairs',
                                'items': {
                                    'type': 'ARRAY',
                                    'items': {
                                        'type': 'INTEGER'
                                    }
                                }
                            }
                        },
                        'required': ['items']
                    }
                },
                'required': ['cart']
            }
        }
    },
    'get_cart_cost': {
        'function': get_cart_cost,
        'schema': {
            'name': 'get_cart_cost',
            'description': 'Calculate the total cost price of items in a cart dictionary',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'cart': {
                        'type': 'OBJECT',
                        'description': 'The cart dictionary containing an items list of [product_id, quantity] pairs',
                        'properties': {
                            'items': {
                                'type': 'ARRAY',
                                'description': 'List of [product_id, quantity] pairs',
                                'items': {
                                    'type': 'ARRAY',
                                    'items': {
                                        'type': 'INTEGER'
                                    }
                                }
                            }
                        },
                        'required': ['items']
                    }
                },
                'required': ['cart']
            }
        }
    },
    'add_to_cart': {
        'function': add_to_cart,
        'schema': {
            'name': 'add_to_cart',
            'description': 'Add an item to the user cart',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'uid': {
                        'type': 'INTEGER',
                        'description': 'User ID'
                    },
                    'pid': {
                        'type': 'INTEGER',
                        'description': 'Product ID'
                    },
                    'quan': {
                        'type': 'INTEGER',
                        'description': 'Quantity to add'
                    }
                },
                'required': ['uid', 'pid', 'quan']
            }
        }
    },
    'increase_quantity_cart': {
        'function': increase_quantity_cart,
        'schema': {
            'name': 'increase_quantity_cart',
            'description': 'Increase the quantity of an existing product in the user cart',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'uid': {
                        'type': 'INTEGER',
                        'description': 'User ID'
                    },
                    'pid': {
                        'type': 'INTEGER',
                        'description': 'Product ID'
                    },
                    'quan': {
                        'type': 'INTEGER',
                        'description': 'Quantity to add'
                    }
                },
                'required': ['uid', 'pid', 'quan']
            }
        }
    },
    'update_user_cart': {
        'function': update_user_cart,
        'schema': {
            'name': 'update_user_cart',
            'description': 'Set the quantity of a product in the user cart (or add it if missing)',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'uid': {
                        'type': 'INTEGER',
                        'description': 'User ID'
                    },
                    'pid': {
                        'type': 'INTEGER',
                        'description': 'Product ID'
                    },
                    'quan': {
                        'type': 'INTEGER',
                        'description': 'New quantity for the product'
                    }
                },
                'required': ['uid', 'pid', 'quan']
            }
        }
    },
    'remove_item_from_cart': {
        'function': remove_item_from_cart,
        'schema': {
            'name': 'remove_item_from_cart',
            'description': 'Remove an item from the user cart',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'uid': {
                        'type': 'INTEGER',
                        'description': 'User ID'
                    },
                    'pid': {
                        'type': 'INTEGER',
                        'description': 'Product ID'
                    }
                },
                'required': ['uid', 'pid']
            }
        }
    },
    'clear_cart': {
        'function': clear_cart,
        'schema': {
            'name': 'clear_cart',
            'description': 'Clear the entire user cart',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'uid': {
                        'type': 'INTEGER',
                        'description': 'User ID'
                    }
                },
                'required': ['uid']
            }
        }
    },
    'checkout': {
        'function': checkout,
        'schema': {
            'name': 'checkout',
            'description': 'Process checkout for a customer, create an order, and update inventory and finances',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'user_id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the user checking out'
                    },
                    'user_location': {
                        'type': 'STRING',
                        'description': 'The city/location of the user for delivery'
                    }
                },
                'required': ['user_id', 'user_location']
            }
        }
    },
    'show_all_orders': {
        'function': show_all_orders,
        'schema': {
            'name': 'show_all_orders',
            'description': 'Print all orders placed by a specific customer ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'customer_id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the customer whose orders to display'
                    }
                },
                'required': ['customer_id']
            }
        }
    },
    'show_order_details': {
        'function': show_order_details,
        'schema': {
            'name': 'show_order_details',
            'description': 'Get the details of an order by order ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'STRING',
                        'description': 'The ID of the order'
                    }
                },
                'required': ['id']
            }
        }
    },
    'order_exist': {
        'function': order_exist,
        'schema': {
            'name': 'order_exist',
            'description': 'Check if an order exists by order ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'STRING',
                        'description': 'The ID of the order'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_order_status': {
        'function': get_order_status,
        'schema': {
            'name': 'get_order_status',
            'description': 'Get the current status of an order by order ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'STRING',
                        'description': 'The ID of the order'
                    }
                },
                'required': ['id']
            }
        }
    }
}


RIDER_TOOLS = {
    'get_orders_by_city': {
        'function': get_orders_by_city,
        'schema': {
            'name': 'get_orders_by_city',
            'description': 'Get a list of order IDs for a given city',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'location': {
                        'type': 'STRING',
                        'description': 'The city name to filter orders by'
                    }
                },
                'required': ['location']
            }
        }
    },
    'show_order_details': {
        'function': show_order_details,
        'schema': {
            'name': 'show_order_details',
            'description': 'Get the details of an order by order ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'STRING',
                        'description': 'The ID of the order'
                    }
                },
                'required': ['id']
            }
        }
    },
    'show_order': {
        'function': show_order,
        'schema': {
            'name': 'show_order',
            'description': 'Print and verify an order by order ID (prefer show_order_details to return data)',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'STRING',
                        'description': 'The ID of the order'
                    }
                },
                'required': ['id']
            }
        }
    },
    'order_exist': {
        'function': order_exist,
        'schema': {
            'name': 'order_exist',
            'description': 'Check if an order exists by order ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'STRING',
                        'description': 'The ID of the order'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_order_status': {
        'function': get_order_status,
        'schema': {
            'name': 'get_order_status',
            'description': 'Get the current status of an order by order ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'STRING',
                        'description': 'The ID of the order'
                    }
                },
                'required': ['id']
            }
        }
    },
    'assign_driver_order': {
        'function': assign_driver_order,
        'schema': {
            'name': 'assign_driver_order',
            'description': 'Assign a pending order to a driver',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'order_id': {
                        'type': 'STRING',
                        'description': 'The ID of the order to assign'
                    },
                    'driver_id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the driver'
                    }
                },
                'required': ['order_id', 'driver_id']
            }
        }
    },
    'get_driver_active_orders_count': {
        'function': get_driver_active_orders_count,
        'schema': {
            'name': 'get_driver_active_orders_count',
            'description': 'Get the count of active orders for a driver',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the driver'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_driver_active_orders_details': {
        'function': get_driver_active_orders_details,
        'schema': {
            'name': 'get_driver_active_orders_details',
            'description': 'Get details of active assigned orders for a driver',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the driver'
                    }
                },
                'required': ['id']
            }
        }
    },
    'complete_delivery': {
        'function': complete_delivery,
        'schema': {
            'name': 'complete_delivery',
            'description': 'Mark an order as delivered and update driver earnings and admin finances',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'order_id': {
                        'type': 'STRING',
                        'description': 'The ID of the delivered order'
                    }
                },
                'required': ['order_id']
            }
        }
    },
    'update_driver_earning': {
        'function': update_driver_earning,
        'schema': {
            'name': 'update_driver_earning',
            'description': 'Add an earning amount to a driver',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the driver'
                    },
                    'amount': {
                        'type': 'NUMBER',
                        'description': 'The earning amount to add'
                    }
                },
                'required': ['id', 'amount']
            }
        }
    },
    'get_driver_earning': {
        'function': get_driver_earning,
        'schema': {
            'name': 'get_driver_earning',
            'description': 'Get the total earnings of a driver by ID',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the driver'
                    }
                },
                'required': ['id']
            }
        }
    },
    'get_completed_orders_rider': {
        'function': get_completed_orders_rider,
        'schema': {
            'name': 'get_completed_orders_rider',
            'description': 'Get all orders associated with a rider',
            'parameters': {
                'type': 'OBJECT',
                'properties': {
                    'id': {
                        'type': 'INTEGER',
                        'description': 'The ID of the rider'
                    }
                },
                'required': ['id']
            }
        }
    }
}
