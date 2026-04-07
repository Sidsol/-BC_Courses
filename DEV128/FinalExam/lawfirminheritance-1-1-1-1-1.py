# Assignment: Law Firm Employee Classes
# Class: DEV 128
# Date: 06/24/2025
# Author: Jonah Martinez
# Description:
# Program to represent Employee, Lawyer and Marketers in a Law Firm
# main function provides client code
# NO NEED TO CHANGE THE CLIENT CODE.
# ADD Employee, Lawyer and Marketer class definitions according to
# instructions and then uncomment the client code.


# Helper dictionary
MONTH_ORDER = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12,
}


class Employee:
    def __init__(self, name, startYear, startMonth):
        self.name = name
        self.startYear = startYear
        self.startMonth = startMonth

    def getBaseSalary(self):
        return 100000

    def __str__(self):
        return f"Name: {self.name} Start Date: {self.startMonth} {self.startYear}"

    def __lt__(self, other):
        # Compare by start date (year, month)
        if self.startYear == other.startYear:
            return MONTH_ORDER[self.startMonth] < MONTH_ORDER[other.startMonth]
        return self.startYear < other.startYear

class Lawyer(Employee):
    def __init__(self, name, startMonth, startYear, specialty):
        super().__init__(name, startYear, startMonth)
        self.specialty = specialty
    
    @property
    def salary(self):
        return self.getBaseSalary() + 15000
    
    def __str__(self):
        return f"Lawyer: {super().__str__()} ({self.specialty})"


class Marketer(Employee):
    def __init__(self, name, startMonth, startYear, region):
        super().__init__(name, startYear, startMonth)
        self.region = region
        
    @property
    def salary(self):
        return self.getBaseSalary() + 10000
    
    def __str__(self):
        return f"Marketer: {super().__str__()} ({self.region})"


def main():
   ####################################################################
   #Client code NO NEED TO CHANGE. ONLY UNCOMMENT ONCE YOU HAVE
   #   ADDED CLASS DEFINITIONS
   ####################################################################

   #Create objects for different employees
   maya = Lawyer( "Maya Moony", "July", 1990, "Civil" )
   jacky = Marketer( "Jacky Joseph", "February", 1998, "Eastside" )
   frank = Marketer( "Frank Feathers", "April", 1998, "Renton" )
   suzzy = Marketer( "Suzzy Stevens", "November", 2005, "Seattle" )
   brad = Lawyer( "Brad Bradwisch", "January", 2008, "Corporate" )
   allen = Lawyer( "Allen Ackerman", "January", 2017, "Criminal" )

   #Add them to the employeeList
   employeeList = [jacky, suzzy, frank, brad, maya, allen]

   # Display the employee directory before sorting them
   print("Employee Directory:\n\nBefore sorting...")
   for e in employeeList:
       print(e)
   print(f"Maya's salary: {maya.salary}");
   print(f"Suzzy's salary: {suzzy.salary}");

   # Uncomment after implementing sorting
   # Display the employee directory after sorting them
   employeeList.sort()
   print("\n\nAfter sorting...")
   for e in employeeList:
       print(e)

if __name__ == "__main__":
   main()
