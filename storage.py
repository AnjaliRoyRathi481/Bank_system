import json 
from account import Account
from bank import Bank

class Storage:
      
    
      def __init__(self,file_path):
            self.file_path=file_path
    
      def save (self,bank):
            data=self.bank_to_dict(bank) 
            with open(self.file_path,"w") as file:
                  json.dump(data,file,indent=4)


      def load(self):
           try:
              with open(self.file_path,"r") as file:
                data=json.load(file)
                return self.dict_to_bank(data)
           except FileNotFoundError:
                return Bank()
           
      def account_to_dict(self, account):
        return {
            "account_number": account.account_number,
            "account_type": account.account_type,
            "balance": account.balance,
            "transactions": account.transactions
        }

      def dict_to_account(self,account):
        return {
             "account_number":account.account_type,
             "account_type":account.account_type,
             "balance":account.balance,
             "transactions":account.transactions


        }
      def   bank_to_dict(self,data):
            return Account(
                 data["account_number"],
                 data["account_type"],
                 data["balance"],
                 data["transactions"]
            )
      def dict_to_bank(self,data):
           return Account(
                data["account_number"],
                data["account_type"],
                data["balance"]
           )
            
      def dict_to_account(self, data):
        return Account(
            data["account_number"],
            data["account_type"],
            data["balance"],
            data["transactions"]
        )

      def bank_to_dict(self, bank):
        accounts_data = []
        for account in bank.get_all_accounts():
            accounts_data.append(self.account_to_dict(account))
        return {"accounts": accounts_data}

      def dict_to_bank(self, data):
        bank = Bank()
        for account_data in data.get("accounts", []):
            account = self.dict_to_account(account_data)
            bank.add_account(account)
        return bank
           
           
            
                