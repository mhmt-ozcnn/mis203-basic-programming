

CATEGORIES = ("coffee","tea","food") #Creating categories tuple
#Creating class with related variables
class MenuItem: 
    def __init__(self,code,name,category,price,stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = float(price)
        self.stock = int(stock)
        

    def can_sell(self,quantity): #it works quantity equal to 1 or stock greater than quantity
            return quantity >= 1 and quantity <= self.stock
    
    def sell(self,quantity): #it decreases stock if related causes works
          if not (quantity >= 1 and quantity <= self.stock):
               return False
          self.stock -= quantity
          return True
    def to_line(self): #its map to Menu structure
         return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"
    def __str__(self):
         return f"[{self.code}] {self.name} ({self.category}) - {self.price} (Stock: {self.stock})"
#Creating class with related variables

class Order: 
    def __init__(self,order_id,customer,lines=None):
          self.order_id = order_id
          self.customer = customer
          self.lines = list(lines) if lines else []
    def add_line(self,code,name,quantity,line_total): #it adds customer's order total equality
         self.lines.append((code,name,int(quantity),float(line_total)))
    def add(self,item,quantity): #its calculate order total and added list
         if not item.sell(quantity):
              return False
         line_total = round(item.price * quantity, 2)
         self.lines.append((item.code, item.name, quantity, line_total))
         return True
    def subtotal(self): #its sum 3 index
         return sum(line[3] for line in self.lines)
    def discount(self): #its calculated discount 
         sub = self.subtotal()
         if sub >= 300:
              return sub *0.1
         return 0
    def total(self): #its calculated discounted final price
        return self.subtotal() - self.discount()

    def to_line(self):
         items_str = ",".join(f"{code}:{qty}" for code, _, qty, _ in self.lines) # "_," its a throwable variable because iteration checks tuple. tuple have 4 varibale its skip unncessary variable.
         return f"{self.order_id}|{self.customer}|{items_str}|{self.total():.2f}"
    def receipt(self): # shows receipt and receipts structre
         lines_out = [f"--- Order {self.order_id}: {self.customer} ---"]
         for _, name, quantity, line_total in self.lines:
              left = f"{quantity} x {name}"
              right = f"{line_total:.2f} TRY"
              lines_out.append(f"{left:<24}{right}")
         lines_out.append(f"Subtotal: {self.subtotal():.2f} TRY")
         lines_out.append(f"Discount: {self.discount():.2f} TRY")
         lines_out.append(f"Total: {self.total():.2f} TRY")
         return "\n".join(lines_out)
