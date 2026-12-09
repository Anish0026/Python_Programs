name = input("Enter your name please: ")

if not name.isalpha():
    print("Your name is invalid; you can't proceed.")
else:
    pan_card_no = input("Enter your PAN card number: ").strip().upper()

    # Basic PAN format: 5 letters, 4 digits, 1 letter
    if (len(pan_card_no) != 10
            or not pan_card_no[:5].isalpha()
            or not pan_card_no[5:9].isdigit()
            or not pan_card_no[9].isalpha()):
        print("Your PAN card number is invalid; you can't proceed.")
    else:
        print(f"{name}, your PAN card number is: {pan_card_no}")
