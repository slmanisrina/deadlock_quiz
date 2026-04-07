import time

def fanmeet_deadlock():
    print("=== DEADLOCK AT SEVENTEEN'S FAN MEETING ===\n")

    fanmeet_room = None
    staff_manager = None

    # Step 1
    print("[STEP 1] Dino from SEVENTEEN enters the fan meeting room.")
    fanmeet_room = "Dino (SEVENTEEN)"
    time.sleep(1)

    # Step 2
    print("[STEP 2] Wonwoo from SEVENTEEN is using the staff manager.")
    staff_manager = "Wonwoo (SEVENTEEN)"
    time.sleep(1)

    # Step 3
    print("[STEP 3] Dino needs the staff manager.")
    if staff_manager is not None:
        print("The staff manager is currently with", staff_manager)
        print("Dino is waiting for the staff manager.")
    time.sleep(1)

    # Step 4
    print("\n[STEP 4] Wonwoo needs the fan meeting room.")
    if fanmeet_room is not None:
        print("The fan meeting room is currently used by", fanmeet_room)
        print("Wonwoo is waiting for the fan meeting room.")
    time.sleep(1)

    print("\n=== RESULT ===")
    print("Dino: holding the fan meeting room, waiting for the staff manager.")
    print("Wonwoo: holding the staff manager, waiting for the fan meeting room.")

    print("\n DEADLOCK HAS OCCURRED AT SEVENTEEN'S FAN MEETING!")


fanmeet_deadlock()