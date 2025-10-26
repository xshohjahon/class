class Account:
    def __init__(self,owner,balans,accaount):
        self.__owner=owner
        self.__balans=balans
        self.__accaount=accaount
        self._balance()
        self._bigowner()
        self._acc()

    def _bigowner(self):
        if self.__owner.title()!=self.__owner:
            raise ValueError('Bosh harf bilan yozish kerak')
    
    def _balance(self):
        if type(self.__balans) == float or type(self.__balans)==int:
            return self.__balans
        else:
            raise ValueError('int yoki float bolishi kere')
    
    def _acc(self):
        if len(self.__accaount)!=8:
            raise ValueError('8 ta raqamdan iborat bolishi kerak')
    
    @property
    def owner(self):
        return self.__owner
    @owner.setter
    def owner(self, value):
        self.__owner=value
    @property
    def balans(self):
        return self.__balans

    @balans.setter
    def balans(self, value):
        self.__balans = value
    @property
    def acc(self):
        return self.__accaount
    @acc.setter
    def acc(self, value):
        self.__accaount=value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError('Summani musbat kiriting')
        self.__balans += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError('Summani musbat kiriting')
        if amount > self.__balans:
            raise ValueError('Balansda mablag yetarli emas')
        self.__balans -= amount

    def transfer(self, target_account, amount):
        self.withdraw(amount)
        target_account.deposit(amount)

    def get_info(self):
        return f'Owner: {self.__owner}, Balans: {self.__balans}, Account: {self.__accaount}'

class SavingAcc(Account):
    def __init__(self, owner, balans, accaount):
        super().__init__(owner, balans, accaount)

class BusinessAcc(Account):
    def __init__(self, owner, balans, accaount):
        super().__init__(owner, balans, accaount)



