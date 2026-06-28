
#ExpenseTracker[name,phone,email,transactions:[{},{}], list_transaction, summary]

class ExpenseTracker:

    def __init__(self,name,phone,email):

        self.name = name
        self.phone = phone
        self.email = email
        self.transactions = list()

    def add_transactions(self,amount=None,mode=None,purpose=None):
        self.transactions.append({"amount":amount,"mode":mode,"purpose":purpose})

    def list_transactions(self):
        print(self.transactions)

    def summary(self):
        
        all_expences = [tr["amount"] for tr in self.transactions]
        print("Total Expence : ",sum(all_expences))

        transaction_summary = {}
        for tr in self.transactions:

            amount = tr["amount"] 
            purpose = tr["purpose"]
            
            if purpose in transaction_summary:

                transaction_summary[purpose] += amount

            else:

             transaction_summary[purpose] = amount

        print("Transactions purpose summary :", transaction_summary)

transaction1 = ExpenseTracker("Abhin",9856324214,"abhin97@gmail.com")
transaction1.add_transactions(1500,"cash","grocery")
transaction1.add_transactions(740,"gpay","food")
transaction1.add_transactions(370,"cash","fruits")
transaction1.add_transactions(2130,"gpay","medicine")
transaction1.add_transactions(1000,"card","fuel")
transaction1.add_transactions(4000,"gpay","clothing")
transaction1.add_transactions(1180,"gpay","grocery")
transaction1.add_transactions(1260,"cash","food")
transaction1.add_transactions(500,"card","fuel")

transaction1.list_transactions()
transaction1.summary()