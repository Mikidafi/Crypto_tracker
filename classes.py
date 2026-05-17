# class Pes:
# 	"""docstring for ClassName"""
# 	def __init__(self, name, breed):
# 		self.name = name
# 		self.breed = breed

# 	def stekaj(self):
# 		print(f"{self.name} hovori: Wuf wuf!")

# dunco = Pes("Dunco", "zmeska")
# dunco.stekaj()


		
# class Planet:
#     def __init__(self, name, planet_type, star):
#         self.name = name
#         self.planet_type = planet_type
#         self.star = star
#         if any (type(arg) is not str for arg in [name, planet_type, star]):
#             raise TypeError("name, planet type, and star must be strings")
#         if any(not arg.strip() for arg in[name, planet_type, star]):
#             raise ValueError("name, planet_type, and star must be non-empty strings")
        
#     def orbit(self):
#         return f"{self.name} is orbiting around {self.star}..."         
#     def __str__(self):
#         return f"Planet: {self.name} | Type: {self.planet_type} | Star: {self.star}"

import datetime

class Email:
    def __init__(self, sender, receiver, subject, body):
        self.sender = sender
        self.receiver = receiver
        self.subject = subject
        self.body = body
        self.timestamp = datetime.datetime.now()
        self.read = False

    def mark_as_read(self):
        self.read = True

    def display_full_email(self):
        self.mark_as_read()
        print('\n--- Email ---')
        print(f'From: {self.sender.name}')
        print(f'To: {self.receiver.name}')
        print(f'Subject: {self.subject}')
        print(f"Received: {self.timestamp.strftime('%Y-%m-%d %H:%M')}")
        print(f'Body: {self.body}')
        print('------------\n')

    def __str__(self):
        status = 'Read' if self.read else 'Unread'
        return f"[{status}] From: {self.sender.name} | Subject: {self.subject} | Time: {self.timestamp.strftime('%Y-%m-%d %H:%M')}"
class Inbox:
    def __init__(self):
        self.emails = []

    def receive_email(self, email):
        self.emails.append(email)

    def list_emails(self):
        if not self.emails:
            print('Your inbox is empty.\n')
            return
        print('\nYour Emails:')
        for i, email in enumerate(self.emails, start=1):
            print(f'{i}. {email}')


    def read_email(self, index):
        if not self.emails:
            print('Inbox is empty.\n')
            return
        actual_index = index - 1
        if actual_index < 0 or actual_index >= len(self.emails):
            print('Invalid email number.\n')
            return
        self.emails[actual_index].display_full_email()

    def delete_email(self, index):
        if not self.emails:
            print('Inbox is empty.\n')
            return
        actual_index = index - 1
        if actual_index < 0 or actual_index >= len(self.emails):
            print('Invalid email number.\n')
            return
        del self.emails[actual_index]
        print('Email deleted.\n')
        
class User:
    def __init__(self, name):
        self.name = name
        self.inbox = Inbox()

    def send_email(self, receiver, subject, body):
        email = Email(sender=self, receiver=receiver, subject=subject, body=body)
        receiver.inbox.receive_email(email)
        print(f'Email sent from {self.name} to {receiver.name}!\n')

    def check_inbox(self):
        print(f"\n{self.name}'s Inbox:")
        self.inbox.list_emails()

    def read_email(self, index):
        self.inbox.read_email(index)

    def delete_email(self, index):
        self.inbox.delete_email(index)

# def main():
#     tory = User('Tory')
#     ramy = User('Ramy')        
    
#     tory.send_email(ramy, 'Hello', 'Hi Ramy, just saying hello!')
#     ramy.send_email(tory, 'Re: Hello', 'Hi Tory, hope you are fine.')

#     ramy.check_inbox()
#     ramy.read_email(1)
#     ramy.check_inbox()
#     ramy.delete_email(1)
#     ramy.check_inbox()
    
    
# if __name__ == '__main__':
#     main()

def main():
    # Vytvoríme si testovacích používateľov
    moje_meno = User("Lukas")
    
    while True:
        print("\n--- Simulátor e-mailov ---")
        print("1. Poslať e-mail")
        print("2. Zobraziť doručenú poštu")
        print("3. Prečítať e-mail")
        print("4. Vymazať e-mail")
        print("0. Koniec")
        
        volba = input("Vyber si možnosť: ")
        
        if volba == "1":
            prijimatel = input("Komu: ")
            predmet = input("Predmet: ")
            text = input("Správa: ")
            # Tu by si musel mať logiku na vyhľadanie objektu používateľa
            print("Funkcia odosielania sa pripravuje...")
            
        elif volba == "2":
            moje_meno.inbox.list_emails()
            
        elif volba == "3":
            index = input("Zadaj číslo e-mailu na prečítanie: ")
            moje_meno.inbox.read_email(index)
            
        elif volba == "4":
            index = input("Zadaj číslo e-mailu na vymazanie: ")
            moje_meno.inbox.delete_email(index)
            
        elif volba == "0":
            print("Ukončujem program. Ahoj!")
            break  # Toto vyskočí z while cyklu a ukončí program
            
        else:
            print("Neplatná voľba, skús to znova.")

if __name__ == "__main__":
    main()





# planet_1 = Planet("Earth", "planet", "Moon")
# planet_2 = Planet("Saturn", "gas", "Andromeda")
# planet_3 = Planet("Uranus", "liquid", "Sun")

# print(planet_1.orbit())

# print(planet_1)

