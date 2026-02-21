class user:
    def __init__(self,user_id,name,email,phone):
        self.user_id=user_id
        self.name=name
        self.email=email
        self.phone=phone
        self.accounts=[]
    def add_accounts(self,account):
        self.accounts.append(account)

    def get_accounts(self):
        return self.accounts
    
    def to_dict(self):
        return {
            "user_id":self.user_id,
            "name":self.name,
            "email":self.phone,
            "accounts": [acc.account_number for acc in self.accounts]
        }
    @classmethod
    def from_dict(cls,data):
        return cls(
            data["user_id"],
            data["name"],
            data["email"],
            data["phone"]
        )
