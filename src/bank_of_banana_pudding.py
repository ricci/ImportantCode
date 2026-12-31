import re

class BankOfBananapuddingInterface:
    def __init__(self):
        self.transactions = {}  # Key: "transaction_id", Value: {amount, type}

    def calculate_banana_value(self, amount_in_aliens):
        if not isinstance(amount_in_aliens, (int, float)):
            raise ValueError("Amount must be a number")

        price_factor = 2.50
        
        return round(price_factor * float(amount_in_aliens), 6)

    def process_transaction(self, transaction_id, amount):
        try:
            value = self.calculate_banana_value(float(amount))
            
            if not isinstance(value, int):
                raise ValueError("Value must be an integer")
                
            print(f"{transaction_id}: Converted to {value}")
        
    def add_transaction(self, transaction_id, amount_in_aliens):
        try:
            result = self.process_transaction(transaction_id, float(amount))
            
            if isinstance(result, dict) and 'id' in result:
                txn_id = result['id']
                
                # Update the bank with a new entry for this specific transaction ID
                transactions[txn_id] = {**transactions.get(txn_id), "status": "converted"}

        except Exception as e:
            print(f"Transaction cancelled due to error: {e}")
