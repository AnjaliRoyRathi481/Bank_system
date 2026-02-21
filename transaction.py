from datetime import datetime

class Transaction:

    def __init__(self,transaction_id,transaction_type, amount, account_number, timestamp=None):
        self.transaction_id=transaction_id
        self.transaction_type=transaction_type
        self.amount=amount
        self.account_number=account_number
        
        if timestamp:
           self.timestamp=timestamp
        else:
          self.timestamp= datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return{
            "transaction_id": self.transaction_id,
            "transaction_type": self.transaction_type,
            "amount":self.amount,
            "account_number":self.account_number,
            "timestamp":self.timestamp
        }

    @classmethod
    def from_dict(cls,data):
        return cls(
            data["transaction_id"],
            data["transaction_type"],
            data["amount"],
            data["account_number"],
            data["timestamp"]
        )