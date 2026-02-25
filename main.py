# Scriviamo un codice python che modelli un semplice gestionale aziendale
# dovremo prevedere la possibilità di definire entità che modellano i prodotti, i clienti,
# offrire interfacce per calcolare i prezzi eventualmente scontati

# RIASSUNTO: abbiamo 3 tipi di metodi
# 1) metodi di un'istanza : self
# 2) metodi statici : riferiti a nulla nello specifico
# 3) metodi di classe : cls, riferiti a tutti

class Prodotto:
    aliquota_iva = 0.22 # variabile di classe, ovvero è la stessa per tutte le istanze che verranno create
    def __init__(self, name: str, price: float, quantity: int, supplier = None):
        # le variabili di istanza esistono solo nell'istanza
        self.name = name
        self._price = price
        self.quantity = quantity
        self.supplier = supplier

    def valore_netto(self):
        return self._price * self.quantity

    def valore_lordo(self):
        netto = self.valore_netto()
        lordo = netto*(1 + self.aliquota_iva)
        return lordo


    # questo è un metodo di classe quindi non si riferisce alla singola istanza, lo creo una volta sola
    # i metodi classmethod utilizzano cls anzichè self
    # richiama l'init e mi maschera uno dei parametri

    @classmethod
    def costruttore_con_quantita_uno(cls, name: str, price: float, supplier: str):
        cls(name, price, 1, supplier)

    # essendo metodo statico non scrivo nè self, nè cls
    @staticmethod
    def applica_sconto(prezzo, percentuale):
        return prezzo*(1 - percentuale)

    @property
    def price(self): #equivalente al getter in Java
        return self._price
    @price.setter
    def price(self, prezzo):
        if prezzo<0:
            raise ValueError("prezzo non valido")
            pass
        self._price = prezzo


myproduct1 = Prodotto(name="Laptop", price=1200.0, quantity=12, supplier="ABC")
print(f"Nome prodotto: {myproduct1.name} - prezzo prodotto: {myproduct1.price}")
print(f"Il totale lordo di myproduct1 è {myproduct1.valore_lordo()}") #uso metodo istanza
p3 = Prodotto.costruttore_con_quantita_uno("Auricolari", 200.0, "ABC") #metodo classe
print(f"Prezzo scontato di myproduct1 {Prodotto.applica_sconto(myproduct1.price, 0.15)}") #metodo statico
myproduct2 = Prodotto(name="Mouse", price=10.0, quantity=25, supplier="CDE")
print(f"Nome prodotto: {myproduct2.name} - prezzo prodotto: {myproduct2.price}")

# Scrivere classe cliente con campi: nome, cognome, email e categoria (gold, silver o bronze)
# Vorremmo che questa classe avesse un metodo "descrizione" che restituisce una stringa formattata
# Cliente Fulvio Bianchi (Gold) - fulvio@google.com

# Si modifichi la classe Cliente in maniera tale che la proprietà categoria sia "protetta"
# e accetti solo ("Gold", "Silver", "Bronze")

class Cliente:
    def __init__(self, name: str, email: str, categoria: str):
        self.name = name
        self.email = email
        self._categoria = None
        self.categoria = categoria

    def descrizione(self): #toString
        return f"{self.name} ({self.categoria})- {self.email}"

    @property
    def categoria(self):
        return self._categoria

    @categoria.setter
    def categoria(self, categoria):
        if categoria not in ["Gold", "Silver", "Bronze"]:
            raise ValueError("Categoria non valida")
        self._categoria = categoria

c1 = Cliente("Fulvio Bianchi", "fulvio@google.com", "Gold")
c2 = Cliente("Carlo Masone","carlo@gmali.com","Platinum")
print(c1.descrizione())

print(f"Valore lordo myproduct1: {myproduct1.valore_lordo()}")
Prodotto.aliquota_iva=0.24 #aggiorna iva
print(f"Valore lordo myproduct1: {myproduct1.valore_lordo()}")
