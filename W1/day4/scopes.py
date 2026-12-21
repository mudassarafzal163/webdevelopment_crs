# Variables created inside a function only exist inside it
# Variables outside are global, readable inside

rate=280 # here rate was global variable
def to_pkr(usd):
    return  usd*rate
y=to_pkr(1)
print(y)
