# Jeremias Branger
# Date: 3/8/26
# This program shows a multiway decision and a nested decision.
# This program will display an insurance premium based on age input

# Define main function
def main():

    # Declare constants for insurance premiums
    # 1000 for 35 or under, 1500 for 35 - 59, and 2000 for 60+
    # Cut off ages of 35 and 59
    YOUNGINSCOSTSMOKER = 2000
    YOUNGINSCOSTNONSMOKER = 1000
    MIDLINSCOSTSMOKER = 2500
    MIDLINSCOSTNONSMOKER = 1500
    OLDINSCOSTSMOKER = 3000
    OLDINSCOSTNONSMOKER = 2000
    CUTOFFAGEYOUNG = 35
    CUTOFFAGEMID = 59
    HOUSEHOLDPEOPLEDISCOUNT = 3

    # Declare and initialize string for name and whole var for user age
    userName = smoker = ""
    userAge = household = 0

    # Display intro
    print("Welcome to the Insurance Quote program\n")

    # Prompt for name
    userName = input("Please enter your name: ")
    # Prompt for age
    userAge = int(input(f"Hello {userName}, how old are you?"))




    # Outer selection structure
    if userAge < 18:
        print("You must be 18 to buy insurance")
    else:
        # Prompt for people in household
        household = int(input(f"Hello {userName}, how many people are in your household?"))

        # Prompt user if they smoke
        smoker = input("Do you smoke, yes or no? ")

        if household >= HOUSEHOLDPEOPLEDISCOUNT:
            print("Wow!, you can get a discount!!")

        if smoker == "yes":
            print("Wow, you should quit!")

        # Display premium based on age
        # If the user is 35 or under display the premium is 1000
        # If the user is 36 - 59 display the premium is 1500
        # If the user is over 40 display the premium is 2000
        # A 2 way decision has an if and an else only
        # Create a condition to be evaluated as true or false
        # If the condition is true the body of the ifs will execute
        # If the condition is not true the body of the else will execute
        # But only 1 or the other can execute, never both

        # A mutli-way decision has only 1 if, as many elifs as needed, and only 1 else

        # A nested decision is one decision in the body of another
        # If the user is 35 or under
        # check to see if they smoke
        # if the user smokes display
        # if the user doesn't display
        # Else if userage is between 36 and 59 check to see if smoke and same thing
        # Else over 59 and see if smoke and same thing

        # Outer selection structure
        if userAge <= CUTOFFAGEYOUNG and smoker == "yes":
            print(f"\n Your insurance premium is ${YOUNGINSCOSTSMOKER:,.2f}")
        elif userAge <= CUTOFFAGEYOUNG and smoker == "no":
            print(f"\n Your insurance premium is ${YOUNGINSCOSTNONSMOKER:,.2f}")
        elif userAge <= CUTOFFAGEMID and smoker == "yes":
            print(f"\n Your insurance premium is ${MIDLINSCOSTSMOKER:,.2f}")
        elif userAge <= CUTOFFAGEMID and smoker == "no":
            print(f"\nYour insurance premium is ${MIDLINSCOSTNONSMOKER:,.2f}")
        elif userAge > CUTOFFAGEMID and smoker == "yes":
            print(f"\n Your insurance premium is ${OLDINSCOSTSMOKER:,.2f}")
        elif userAge > CUTOFFAGEMID and smoker == "no":
            print(f"\n Your insurance premium is ${OLDINSCOSTNONSMOKER:,.2f}")
        else:
            print("You must enter yes or no")

        # Display outro
        print(f"\nThank you , {userName}, for your business!")


# Call or invoke main function
main()

# Ask people in household
# If 3+ say they can get a discount
# Otherwise continue