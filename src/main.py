vehicle = int(input("Enter vehicle type (1-Two-wheeler, 2-Car, 3-Bus): "))
hours = float(input("Enter parking hours: "))
weekend = int(input("Weekend? (0-No, 1-Yes): "))
membership = int(input("Membership type (0-Regular, 1-Premium): "))
entries = int(input("Enter number of entries today: "))

# Input validation
if hours <= 0 or entries <= 0:
    print("Invalid parking details")

elif weekend not in (0, 1) or membership not in (0, 1):
    print("Invalid weekend or membership selection")

else:
    # Determine base hourly rate
    if vehicle == 1:
        rate = 10
    elif vehicle == 2:
        rate = 30
    elif vehicle == 3:
        rate = 50
    else:
        rate = 0
        print("Invalid vehicle type")

    if rate > 0:

        # Calculate parking charge
        if hours > 8:
            parking_charge = rate * 12
            print("Full-day parking charge applied")
        else:
            parking_charge = rate * hours

        print("Base parking charge: ₹", parking_charge)

        # Weekend surcharge
        if weekend == 1:
            weekend_charge = parking_charge * 0.20
        else:
            weekend_charge = 0

        amount = parking_charge + weekend_charge

        # Multiple-entry surcharge
        if entries > 3:
            entry_surcharge = amount * 0.15
        else:
            entry_surcharge = 0

        amount = amount + entry_surcharge

        # Premium membership discount
        if membership == 1:
            if hours > 5:
                discount = amount * 0.10
            else:
                discount = 0
        else:
            discount = 0

        final_fee = amount - discount

        # Final parking report
        print("Weekend surcharge: ₹", weekend_charge)
        print("Multiple-entry surcharge: ₹", entry_surcharge)
        print("Premium discount: ₹", discount)
        print("Final parking fee: ₹", final_fee)

print()
