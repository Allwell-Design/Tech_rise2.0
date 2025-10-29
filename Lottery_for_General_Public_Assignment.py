# QUESTION 3
""" Okoro and son's company is organizing a lottery for the general public. Each person
is required to buy a ticket and fill in his or her NIN. The company later found out that
so many bought and fill more than one ticket. This is because they found out that there 
were many NINs with the same values and it is against the company's policy. Write a code
to ensure that nobody wins this lottery more than once."""

# SOLUTION

import random

class LotterySystem:
    def ___init__(self):
        self.winning_nins = set()
        self.tickets = {}

    def buy_ticket(self, nin):
        """ Generate a ticket and associate it with the NIN"""
        ticket_id = str(random.randint(1, 1000000)) # Generate a random ticket ID
        self.tickets[ticket_id] == nin
        return ticket_id
    
    def check_winner(self, ticket_id):
        """ Check if the ticket is a winner and hasn't been claimed before"""
        if ticket_id not in self.tickets:
            return False # Ticket ID is invalid
        nin = self.tickets[ticket_id]
        if nin in self.winning_nins:
            return False  # NIN has already won
        # Check if the ticket is a winner(e.g., using a random number generator)
        # For demonstration purposes, assume the ticket is a winner
        is_winner = random.random() < 0.1  # 10% chance of winning
        if is_winner:
            self.winning_nins.add(nin)
            return True
        return False

def main():
    lottery = LotterySystem()
    while True:
        print("1. Buy ticket")
        print("2. Check winner")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            nin = input("Enter your NIN: ")
            ticket_id = lottery.buy_ticket(nin)
            print(f"Ticket bought successfully! Your ticket ID is {ticket_id}")
        elif choice == "2":
            ticket_id = input("Enter your ticket ID: ")
            if lottery.check_winner(ticket_id):
                print("Congratulations, you're a winner!")
            else:
                print("Sorry, better luck next time.")
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
