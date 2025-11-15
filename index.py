USSD_Code = input("Enter the USSD code: ")
while True:
# for i in range(1):
    if USSD_Code == "*312#":
        break
    else:
        print("Invalid Input") 
    break
def MTN_USSD():
    print("""
                Welcome to MTN
          Choose an option to continue
                1. Data plans
                2. Voice offers
                3. Roaming
                4. Borrow credits
                5. Recharge
                6. Gift data
                7. Video packs
                0. Exit

          """)
    option = input("Enter an option: ").strip()
    if option == "1":
        data_plans()
    elif option == "2":
        voice_offers()
    elif option == "3":
        roaming()
    elif option == "4":
        borrow_credit()
    elif option == "5":
        recharge()
    elif option == "6":
        gift_data()
    elif option == "7":
        video_packs()
    elif option == "0":
        print("Exiting...")
    else:
        print("Invalid option. Returning to main menu.")


def data_plans():
    while True:
        print("""
            1. Daily
            2. 2-3 Days
            3. Weekly
            4. Monthly
            5. Bimonthly
            6. Social Bundles
            7. Broadband
            8. Binge Bundles
            9. Hot Deals
            10. Always On
            0. Back
            """)
        option = input("Enter an option: ").strip()
        if option == "1":
            Daily()
        elif option == "2":
            two_three_days()
        elif option == "3":
            Weekly()
        elif option == "4":
            Monthly()
        elif option == "5":
            Bimonthly()
        elif option == "6":
            Social_Bundles()
        elif option == "7":
            Binge_Bundles()
        elif option == "8":
            Hot_Deals()
        elif option == "9":
            Always_on()
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def Daily():
    while True:
        print("""
        1. N75 = 75MB
        2. N100 = 110MB
        3. N200 = 230MB
        4. N350 = 500MB
        5. N500 = 1GB
        6. N750 = 2.5GB
        7. N75 = 500MB (Nightlife)
        8. N25 = 20MB (WhatsApp)
        0. Back
    """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N75 for the purchase of 75MB")
            print("You have sussccessfully suscribed 75MB, Valid for 1 day")
        elif option == "2":
            print("You will be charged N100 for the purchase of 110MB")
            print("You have sussccessfully suscribed 110MB, Valid for 1 day")
        elif option == "3":
            print("You will be charged N200 for the purchase of 230MB")
            print("You have sussccessfully suscribed 230MB, Valid for 1 day")
        elif option == "4":
            print("You will be charged N350 for the purchase of 500MB")
            print("You have sussccessfully suscribed 350MB, Valid for 1 day")
        elif option == "5":
            print("You will be charged N500 for the purchase of 1GB")
            print("You have sussccessfully suscribed 1GB, Valid for 1 day")
        elif option == "6":
            print("You will be charged N750 for the purchase of 2.5GB")
            print("You have sussccessfully suscribed 2.5MB, Valid for 2 days")
        elif option == "7":
            print("You will be charged N75 for the purchase of 500MB")
            print("You have sussccessfully suscribed 500MB Nightlife Bundle, Valid for 1 night")
        elif option == "8":
            print("You will be charged N25 for the purchase of 20MB WhatsApp daily plan")
            print("You have sussccessfully suscribed 20MB WhatsApp daily plan, Valid for 1 day")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def two_three_days():
    while True:
        print("""
        1: N600 = 1.5GB
        2. N750 = 2GB
        3. N900 = 2.5GB
        4. N1000 = 3.2GB
        5. N1800 = 7GB
        6. N300 = 1GB (pulse Stream)
        7. N450 = 750MB
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N600 for the purchase of 1.5GB")
            print("You have sussccessfully suscribed 1.5GB, Valid for 2 days")
        elif option == "2":
            print("You will be charged N750 for the purchase of 2GB")
            print("You have sussccessfully suscribed 2GB, Valid for 2 days")
        elif option == "3":
            print("You will be charged N900 for the purchase of 2.5GB")
            print("You have sussccessfully suscribed 2.5GB, Valid for 2 days")
        elif option == "4":
            print("You will be charged N1000 for the purchase of 3.2GB")
            print("You have sussccessfully suscribed 3.2GB, Valid for 2 days")
        elif option == "5":
            print("You will be charged N1800 for the purchase of 7GB")
            print("You have sussccessfully suscribed 7GB, Valid for 2 days")
        elif option == "6":
            print("You will be charged N300 for the purchase of 1GB")
            print("You have sussccessfully suscribed 1GB, Valid for 2 days")
        elif option == "7":
            print("You will be charged N450 for the purchase of 750MB")
            print("You have sussccessfully suscribed 750MB, Valid for 1 day")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def Weekly():
    while True:
        print("""
        1: N750 = 1.2GB + 1hr social
        2. N500 = 500MB
        3. N800 = 1GB
        4. N1000 = 1.5GB
        5. N1500 = 3.5GB
        6. N2500 = 6GB (pulse Stream)
        7. N5000 = 20GB
        8. N3500 = 11GB
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N750 for the purchase of 1.2GB + 1hr social")
            print("You have sussccessfully suscribed 1.2GB + 1hr social, Valid for 7 days")
        elif option == "2":
            print("You will be charged N500 for the purchase of 500MB")
            print("You have sussccessfully suscribed 500MB, Valid for 7 days")
        elif option == "3":
            print("You will be charged N800 for the purchase of 1GB")
            print("You have sussccessfully suscribed 1GB, Valid for 7 days")
        elif option == "4":
            print("You will be charged N1000 for the purchase of 1.5GB")
            print("You have sussccessfully suscribed 1.5GB, Valid for 7 days")
        elif option == "5":
            print("You will be charged N1500 for the purchase of 3.5GB")
            print("You have sussccessfully suscribed 3.5GB, Valid for 7 days")
        elif option == "6":
            print("You will be charged N2500 for the purchase of 6GB")
            print("You have sussccessfully suscribed 6GB, Valid for 7 days")
        elif option == "7":
            print("You will be charged N5000 for the purchase of 20GB")
            print("You have sussccessfully suscribed 20GB, Valid for 7 days")
        elif option == "8":
            print("You will be charged N3500 for the purchase of 11GB")
            print("You have sussccessfully suscribed 11GB, Valid for 7 days")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def Monthly():
    while True:
        print("""
        1: N1500 = 2GB + 2GB
        2. N2000 = 2.7GB + 2.7GB
        3. N2500 = 3.5GB + 2GB
        4. N3000 = 6.75GB
        5. N3500 = 7GB + 2GB
        6. N4500 = 10GB + 2GB
        7. N5000 = 14GB
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N1500 for the purchase of 2GB + 2GB")
            print("You have sussccessfully suscribed 2GB + 2GB, Valid for 30 days")
        elif option == "2":
            print("You will be charged N2000 for the purchase of 2.7GB + 2.7GB")
            print("You have sussccessfully suscribed 2.7GB + 2.7GB, Valid for 30 days")
        elif option == "3":
            print("You will be charged N2500 for the purchase of 3.5GB + 2GB")
            print("You have sussccessfully suscribed 3.5GB + 2GB, Valid for 30 days")
        elif option == "4":
            print("You will be charged N3000 for the purchase of 6.75GB")
            print("You have sussccessfully suscribed 6.75GB, Valid for 30 days")
        elif option == "5":
            print("You will be charged N3500 for the purchase of 7GB + 2GB")
            print("You have sussccessfully suscribed 7GB + 2GB, Valid for 30 days")
        elif option == "6":
            print("You will be charged N4500 for the purchase of 10GB + 2GB")
            print("You have sussccessfully suscribed 10GB + 2GB, Valid for 30 days")
        elif option == "7":
            print("You will be charged N5000 for the purchase of 14GB")
            print("You have sussccessfully suscribed 14GB, Valid for 30 days")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def Bimonthly():
    while True:
        print("""
        1: N25000 = 90GB/60Days
        2. N40000 = 150GB/60Days
        3. N90000 = 480GB/90Days
        4. N125000 = 800GB/365days
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N25000 for the purchase of 90GB")
            print("You have sussccessfully suscribed 90GB, Valid for 60 days")
        elif option == "2":
            print("You will be charged N40000 for the purchase of 150GB")
            print("You have sussccessfully suscribed 150GB, Valid for 60 days")
        elif option == "3":
            print("You will be charged NN90000 for the purchase of 280GB")
            print("You have sussccessfully suscribed 280GB, Valid for 90 days")
        elif option == "4":
            print("You will be charged N125000 for the purchase of 800GB")
            print("You have sussccessfully suscribed 800GB, Valid for 365 days")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def Social_Bundles():
    while True:
        print("""
        1. WhatsApp
        2. Facebook
        3. Instragram
        4. TikTok
        5. Ayoba
        6. All Social Bundles
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            whatsApp()
        elif option == "2":
            facebook()
        elif option == "3":
            instagram()
        elif option == "4":
            Tiktok()
        elif option == "5":
            ayoba()
        elif option == "6":
            all_socials()
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def whatsApp():
    while True:
        print("""
        1. Daily @ N25 for 20MB
        2. Weekly @ N50 for 40MB
        3. Monthly @ N150 for 120MB
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N25 for the purchase of 20MB WhatsApp Plan")
            print("You have sussccessfully suscribed 20MB WhatsApp Plan, Valid for 1 day")
        elif option == "2":
            print("You will be charged N50 for the purchase of 40MB WhatsApp Plan")
            print("You have sussccessfully suscribed 40MB WhatsApp plan, Valid for 7 days")
        elif option == "3":
            print("You will be charged N150 for the purchase of 120MB WhatsApp plan")
            print("You have sussccessfully suscribed 150MB WhatsApp, Valid for 30 days")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def facebook():
    while True:
        print("""
        1. Daily @ N25 for 20MB
        2. Weekly @ N50 for 40MB
        3. Monthly @ N150 for 120MB
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N25 for the purchase of 20MB Facebook Plan")
            print("You have sussccessfully suscribed 20MB Facebook Plan, Valid for 1 day")
        elif option == "2":
            print("You will be charged N50 for the purchase of 40MB Facebook Plan")
            print("You have sussccessfully suscribed 40MB Facebook Plan, Valid for 7 days")
        elif option == "3":
            print("You will be charged N150 for the purchase of 120MB Facebook Plan")
            print("You have sussccessfully suscribed 150MB Facebook Plan, Valid for 30 days")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def instagram():
    while True:
        print("""
        1. Daily @ N25 for 20MB
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N300 for the purchase of 1GB Instragram Plan")
            print("You have sussccessfully suscribed N1GB Instragram Plan, Valid for 1 day")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def all_socials():
    while True:
        print("""
            For Use on all Social Applications
        1. Daily @ N100 for 200MB
        2. Weekly @ N200 for 470MB
        3. Monthly @ N450 for 1.2GB
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N100 for the purchase of 200MB All Social Apps Plans")
            print("You have sussccessfully suscribed 20MB All Social Apps Plan, Valid for 1 day")
        elif option == "2":
            print("You will be charged N200 for the purchase of 470MB All Social Apps Plans")
            print("You have sussccessfully suscribed 470MB All Social Apps Plan, Valid for 7 days")
        elif option == "3":
            print("You will be charged N450 for the purchase of 470MB All Social Apps Plans")
            print("You have sussccessfully suscribed 1.2GB All Social Apps Plan, Valid for 30 days")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def ayoba():
    while True:
        print("""
            For Use on all Social Applications
        1. Daily @ N100 for 200MB
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N50 for the purchase of 40MB Ayoba Plan")
            print("You have sussccessfully suscribed 20MB Ayoba Plan, Valid for 7 days")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def Tiktok():
    while True:
        print("""
            For Use on all Social Applications
        1. N50 for 150MB/1 day
        2. N400 for 2GB/7 days
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N50 for the purchase of 150MB TikTok Plan")
            print("You have sussccessfully suscribed 150MB TikTok Plan, Valid for 1 day")
        elif option == "2":
            print("You will be charged N400 for the purchase of 2GB TikTok Plan")
            print("You have sussccessfully suscribed 2GB TikTok plan, Valid for 7 days")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def Binge_Bundles():
    while True:
        print("""
        1: N500 = 1GB
        2. N600 = 1.5GB
        3. N900 = 2.5GB
        4. N1000 = 3.2GB
        5. N2500 = 6GB
        6. N3500 = 11GB
        0. Back
    """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N500 for the purchase of 1GB")
            print("You have sussccessfully suscribed 1GB, Valid for 7 days")
        elif option == "2":
            print("You will be charged N600 for the purchase of 1.5GB")
            print("You have sussccessfully suscribed 1.5GB, Valid for 7 days")
        elif option == "3":
            print("You will be charged N900 for the purchase of 2.5GB")
            print("You have sussccessfully suscribed 1GB, Valid for 7 days")
        elif option == "4":
            print("You will be charged N1000 for the purchase of 3.2GB")
            print("You have sussccessfully suscribed 3.2GB, Valid for 7 days")
        elif option == "5":
            print("You will be charged N2500 for the purchase of 6GB")
            print("You have sussccessfully suscribed 3.5GB, Valid for 7 days")
        elif option == "6":
            print("You will be charged N3500 for the purchase of 11GB")
            print("You have sussccessfully suscribed 11GB, Valid for 14 days")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def Hot_Deals():
    while True:
        print("""
        1: N500 = 600MB + 2mins + 2SMS. Valid for 7days
        2. N1500 = 1.8GB + 6mins + 5 SMS. Valid for 30days
        3. N3000 = 5.5GB + 8mins + 7 SMS. Valid for 30days
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N500 for the purchase of 600MB + 2mins + 2SMS. Valid for 7days")
            print("You have sussccessfully suscribed 600MB + 2mins + 2SMS. Valid for 7days")
        elif option == "2":
            print("You will be charged N1500 for the purchase of 1.8GB + 6mins + 5 SMS. Valid for 30days")
            print("You have sussccessfully suscribed 1.8GB + 6mins + 5 SMS. Valid for 30days")
        elif option == "3":
            print("You will be charged N3000 for the purchase of 5.5GB + 8mins + 7 SMS. Valid for 30days")
            print("You have sussccessfully suscribed 5.5GB + 8mins + 7 SMS. Valid for 30days")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def Always_on():
    while True:
        print("""
        1: N5500 = 18.6GB/30 Days
        2. N9000 = 45GB/ 30 Days
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N5500 for the purchase of 18.6GB")
            print("You have sussccessfully suscribed 18.6GB, Valid for 30 days")
        elif option == "2":
            print("You will be charged N9000 for the purchase of 45GB")
            print("You have sussccessfully suscribed 45GB, Valid for 30 days")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def voice_offers():
    while True:
        print("""
          Enjoy 300% extra airtime @ 75k/sec

          1: N100 = N400
          2. N150 = N600
          3. N200 = N800
          4. N400 = N1600
          5. N500 = N2000
          6. N1000 = N4000
          7. N1500 = N6000
          8. N5000 = N20000
          0. Back
          
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N100 for the purchase of N400")
            print("You have sussccessfully purchased N400 bonus airtime")
        elif option == "2":
            print("You will be charged N150 for the purchase of 600MB")
            print("You have sussccessfully purchased N600 bonus airtime")
        elif option == "3":
            print("You will be charged N200 for the purchase of 800")
            print("You have sussccessfully purchased N400 bonus airtime")
        elif option == "4":
            print("You will be charged N400 for the purchase of 1600")
            print("You have sussccessfully purchased N400 bonus airtime")
        elif option == "5":
            print("You will be charged N500 for the purchase of 2000")
            print("You have sussccessfully purchased N400 bonus airtime")
        elif option == "6":
            print("You will be charged N1000 for the purchase of 4000")
            print("You have sussccessfully purchased N4000 bonus airtime")
        elif option == "7":
            print("You will be charged N1500 for the purchase of 6000")
            print("You have sussccessfully purchased N6000 bonus airtime")
        elif option == "8":
            print("You will be charged N5000 for the purchase of 20000")
            print("You have sussccessfully purchased N20000 bonus airtime")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def roaming():
    while True:
        print("""
          
          1: TravelOass pass
          2. Data Hybrid
          3. Free Incoming Roaminig Call
          4. International Calling Bundle
          5. Roaming Balance Check
          6. Premium Data Roaming
          0. Back
          
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You will be charged N100 for the purchase of N400")
            print("You have sussccessfully purchased N400 bonus airtime")
        elif option == "2":
            print("You will be charged N150 for the purchase of 600MB")
            print("You have sussccessfully purchased N600 bonus airtime")
        elif option == "3":
            print("You will be charged N200 for the purchase of 800")
            print("You have sussccessfully purchased N400 bonus airtime")
        elif option == "4":
            print("You will be charged N400 for the purchase of 1600")
            print("You have sussccessfully purchased N400 bonus airtime")
        elif option == "5":
            print("You will be charged N500 for the purchase of 2000")
            print("You have sussccessfully purchased N400 bonus airtime")
        elif option == "6":
            print("You will be charged N1000 for the purchase of 4000")
            print("You have sussccessfully purchased N4000 bonus airtime")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def borrow_credit():
    while True:
        print("""
                Welcome to MTN
          Choose an option to continue
                1. Borrow Airtime
                2. Borrow data
                0. Back
                
          """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("You are not eligible")
        elif option == "2":
            print("You are not eligible")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def gift_data():
    while True:
        print("""
                Welcome to MTN
          Choose an option to continue
                1. Transfer from Data Balance
                2. Buy for a Friend
                0. Back
                
          """)
        option = input("Enter an option: ").strip()
        if option == "1":
            transfer_amount = input("Enter the amount of data you want to transfer from your balance: ")
            transfer_account = input("Enter the number you want to transfer to: ")
            print(f" You have successfully transfered {transfer_amount} to {transfer_account}")
        elif option == "2":
            data_plans()
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def video_packs():
    while True:
        print("""
                Welcome to MTN
          Choose an option to continue
                1. Buffet Bundle
                2. Showmax Bundle
                0. Back
          """)
        option = input("Enter an option: ").strip()
        if option == "1":
            print("There are no available offers at the moment")
        elif option == "2":
            print("There are no available offers at the moment")
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


def recharge():
    while True:
        print("""
        Recharge Menu
        1. Recharge with voucher
        2. Buy data (go to Data Plans)
        0. Back
        """)
        option = input("Enter an option: ").strip()
        if option == "1":
            pin = input("Enter voucher PIN: ").strip()
            print("Recharge successful (simulated).")
        elif option == "2":
            data_plans()
        elif option == "0":
            return
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    while True:
        MTN_USSD()
        cont = input("Press 1 to return to Main Menu, or any other key to quit: ").strip()
        if cont != "1":
            print("Goodbye!")
            break
