from shoppinglib.users import user_exists, create_user, get_user_password
from shoppinglib.shopping_list import ShoppingListManager


class App:

    def __init__(self):

        self.shopping = ShoppingListManager()

    def validate_login(self, login, password):
        if not user_exists(login):
            return False
        
        senha_salva = get_user_password(login)

        return senha_salva == password
    
    def validar_senha(self,senha):
        if len(senha) < 8:
            print( "A senha deve ter no mínimo 8 caracteres")
            return False

        tem_maiuscula = False
        tem_minuscula = False
        tem_numero = False

        for c in senha:
            if c.isupper():
                tem_maiuscula = True
            if c.islower():
                tem_minuscula = True
            if c.isdigit():
                tem_numero = True

        if not tem_maiuscula:
            print("A senha precisa ter pelo menos 1 letra maiúscula")
            return False

        if not tem_minuscula:
            print("A senha precisa ter pelo menos 1 letra minúscula")
            return False
        if not tem_numero:
            print("A senha precisa ter pelo menos 1 número")
            return False
        
        return True
        

    def register_user(self, username, password):

        if not username:
         print("login não pode estar vazio")
         return False

        if user_exists(username):
            print("Usuário já cadastrado")
            return False

        if not self.validar_senha(password):
            return False

        create_user(username, password)
        return True

    def create_list(self, name, market):
        self.shopping.create_list(name, market)

    def add_item(self, name, barcode, price, quantity):

        self.shopping.add_item(name,barcode,price,quantity)

    def get_items(self):

        return self.shopping.get_items()

    def get_item_by_barcode(self, barcode):
        pass

