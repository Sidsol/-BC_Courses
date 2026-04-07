# Assignment: Quotation and WorkItem Classes
# Class: DEV 128
# Date: 06/24/2025
# Author: Jonah Martinez
# Description:
#############################################################################
# Program to represent getting quotations for a work item
# main function provides the client code
# Implement Quotation and  WorkItem classes and make it work as shown in the sample run
#############################################################################
class Quotation:
    # Class variable to track the next quotation ID
    _next_quotation_id = 1

    def __init__(self, name, amount):
        self.name = name
        self.amount = amount
        self.quotationId = Quotation._next_quotation_id
        Quotation._next_quotation_id += 1

    def __str__(self):
        return f"Bidder: {self.name} Quotation Id: {self.quotationId} Ammount: ${self.amount}"


class WorkItem:
    # Static attributes
    _lastWorkID = 12345
    maxQuotation = 50000
    
    def __init__(self, workName):
        # Use the property setter which already has validation
        self.workName = workName
        self._work_id = WorkItem._lastWorkID
        WorkItem._lastWorkID += 1
        self._quotations = {}  # Dictionary to store quotations (bidder_name -> Quotation object)
        self._next_quotation_id = 1  # Private attribute for unique quotation IDs
    
    # Properties
    @property
    def workName(self):
        return self._work_name
    
    @workName.setter
    def workName(self, value):
        if not value or value.strip() == "":
            raise ValueError("Work name cannot be empty")
        self._work_name = value
    
    @property
    def workId(self):
        return self._work_id
    
    @property
    def count(self):
        return len(self._quotations)
    
    # Methods
    def addQuotation(self, bidder_name, quotation_amount):
        # Validate quotation amount
        if quotation_amount <= 0:
            raise ValueError("Quotation amount must be positive")
        if quotation_amount > WorkItem.maxQuotation:
            raise ValueError(f"Quotation amount exceeds maximum allowed ({WorkItem.maxQuotation})")
        
        # Check if bidder already exists and if new quotation is lower
        if bidder_name in self._quotations:
            existing_quotation = self._quotations[bidder_name]
            if quotation_amount < existing_quotation.quotation_amount:
                # Create new quotation with new ID for lower amount
                new_quotation = Quotation(bidder_name, quotation_amount)
                new_quotation.quotation_id = self._next_quotation_id
                self._next_quotation_id += 1
                self._quotations[bidder_name] = new_quotation
        else:
            # New bidder, create new quotation
            new_quotation = Quotation(bidder_name, quotation_amount)
            new_quotation.quotation_id = self._next_quotation_id
            self._next_quotation_id += 1
            self._quotations[bidder_name] = new_quotation
    
    def getWinningQuotation(self):
        if not self._quotations:
            return None
        
        # Find the quotation with the lowest amount
        min_amount = min(q.quotation_amount for q in self._quotations.values())
        
        # In case of tie, get the one with lowest quotation ID
        candidates = [q for q in self._quotations.values() if q.quotation_amount == min_amount]
        winner = min(candidates, key=lambda q: q.quotation_id)
        
        return winner
    
    def printQuotations(self):
        if not self._quotations:
            print("\tNo quotations submitted yet")
        else:
            for quotation in self._quotations.values():
                print(f"\t{quotation}")
    
    def __str__(self):
        return f"Work Item: {self._work_name} (Id: {self._work_id}) ({self.count} quotations)"

def main():
    ####################################################################
    # Client code: Implementing WorkItem class
    # Make sure the code works as shown in the sample run
    ####################################################################
    print("Welcome to Public Works Department")
    # data for different quotations to be submitted
    data = [
        ["AB constructions", 28000],
        ["John's company", 37500],
        ["Lin Road Repairs", -11000],
        ["Jenny's company", 51000],
        ["RRR Repairs", 26000],
        ["Molly's company", 62800],
        ["RRR Repairs", 37200],
        ["AB constructions", 26000],
    ]
    separator = "-" * 50
    WorkItem.maxQuotation = 60000
    print(separator)
    workItem1 = WorkItem("Restoration of MG Road")
    print("workItem1:")
    print(f"\t {workItem1}")
    print("Current bidders:")
    workItem1.printQuotations()
    print("Current Winner:")
    winner_quotation = workItem1.getWinningQuotation()
    if not winner_quotation:
        print("\tNo winner!")
    else:
        print(f"\t{winner_quotation}")

    print(separator)
    print("Adding quotations")
    for row in data:
        try:
            name, sc = row
            print("Adding quotation by...", name, end="  ")
            workItem1.addQuotation(row[0], row[1])
            print("....Success")
            ##workItem1.printQuotations()
        except ValueError as e:
            print(f"ERROR:{e}")
    print(workItem1)
    print("Current bidders:")
    workItem1.printQuotations()
    print("Current Winner:")
    winner_quotation = workItem1.getWinningQuotation()
    if not winner_quotation:
        print("\tNo winner")
    else:
        print(f"\t{winner_quotation}")

    print(separator)
    try:
        workItem2 = WorkItem("")  # should raise an exception
        print("workItem2 created successfully")
        print(f"\t {workItem2}")
    except Exception as e:
        print(f"workItem2 ERROR:{e}")
    print(separator)
    try:
        workItem3 = WorkItem("Beautification of Park")
        print("workItem3 created successfully:")
        print(f"\t {workItem3}")
        workItem3.workName = ""  # should raise an exception
        print("workItem3 name changed to empty successfully:")
        print(f"\t {workItem3}")
    except Exception as e:
        print(f"workItem3 ERROR:{e}")
    print(separator)
    print("Goodbye")


if __name__ == "__main__":
    main()
