import json
import models



def sign_up(name,email,pas,loc,actor='user'):

    if actor == 'user':
        data = models.DB.load_users()

        for user in data['main_list']:
            if user['email'] == email:
                return False

        try:
            l = max(user['id'] for user in data['main_list'])
            uid = l + 1
        except ValueError:
            uid = 1

        d = {'id':uid,'name':name,'email':email,'password':pas,'location':loc}
        data['main_list'].append(d)
        models.DB.put_users(data)
        return True

    elif actor == 'driver':
        data = models.DB.load_drivers()

        for user in data['main_list']:
            if user['email'] == email:
                return False

        try:
            l = max(user['id'] for user in data['main_list'])
            uid = l + 1
        except ValueError:
            uid = 1

        d = {'id':uid,'name':name,'email':email,'password':pas,'location':loc,'earning':0}
        data['main_list'].append(d)
        models.DB.put_drivers(data)
        return True


def login(email,pas,actor='user'):

    if email == 'admin' and pas == 'admin123':
        return {'role':'admin','name':'Ahmad'}
    
    else:


        if actor == 'user':
            with open('Data/users.json','r') as f:
                data = json.load(f)
            for user in data['main_list']:
                if user['email'] == email:
                    if user['password'] == pas: # On each login a new user instance?
                        user_detail = {'name':user['name'], 'location':user['location'], 'uid':user['id'],'role':'user'}
                        return user_detail

                    else:
                        return False

        elif actor == 'driver':

            with open('Data/drivers.json','r') as f:
                data = json.load(f)
            for driver in data['main_list']:
                if driver['email'] == email:
                    if driver['password'] == pas:
                        d_details = {'name':driver['name'],'location':driver['location'],'uid':driver['id'],'role':'driver'}
                        return d_details
                    else:
                        return False

        elif actor is None:
            return False

