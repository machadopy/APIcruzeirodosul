users_db = []

def get_next_id():

    if len(users_db) == 0:
        return 1
    
    maior_id = max(user["id"] for user in users_db)
    return maior_id + 1