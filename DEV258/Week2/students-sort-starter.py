#Program to sort a students list in descending order by the sum of credits
#accumulated by students, so as to have the best student at position 0.

#print the list one row at a time
def printStudents(students):
    print()
    for r in students:
        print(r)
    print()


#Given the dicionary of a student, return a tuple of the form:
#       (sum of all the credits, student)
def addCreditsSum(student):
    creditsList = student["credits"]
    creditsValues = creditsList.values()
    creditsSum = sum(creditsValues)
    return (creditsSum, student)

#return the second element of the input tuple (this will be the original
# student element
def removeCreditsSum(student):
    return student[1]

def main():

    #  list of dictionaries giving student information
    students = [
    dict(id=0, credits=dict(math=9, physics=6, history=7)),
    dict(id=1, credits=dict(math=6, physics=7, latin=10)),
    dict(id=2, credits=dict(history=8, physics=9, chemistry=10)),
    dict(id=3, credits=dict(math=5, physics=5, geography=7)),
    ]

    print("Students before addCreditsSum")
    printStudents(students)


    ########################################################################
    # Add code that uses map and list functions to apply addCreditsSum to each student
    # and create the new students list
    students = list(map(addCreditsSum, students))
    
    print("Students after addCreditsSum")
    printStudents(students)
    ########################################################################

    ########################################################################
    # Add code that sorts the list of students, use the reverse = True option
    # to sort so that student with highest sum of credits is first
    students = sorted(students, reverse=True)

    print("Students after sorting")
    printStudents(students)
    ########################################################################


    
    ########################################################################
    # Add code that uses list and map functions to apply removeCreditsSum function to each element
    # by selecting just the second element from the students list.    
    students = list(map(removeCreditsSum, students))

    print("Students after sum of credits removed")
    printStudents(students)
    ########################################################################


##    # Use the alternate way to sort the students.
##    # Use the sortStudents function that sorts the students in a more pythonic way
##    sortStudents(students)
    print("Goodbye!")    

#sort the students list in pythonic way
def sortStudents(students):
    students = sorted(list(map(lambda x: (sum(x['credits'].values()),x), students)),reverse=True)
    students = list(map(lambda x: x[1], students))
    printStudents(students)

if __name__ == "__main__":
    main()
