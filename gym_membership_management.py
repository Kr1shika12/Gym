import mysql.connector

# Database connection setup
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",
        database="gym_membership_management")

print("============================================================")
print("============================================================")
print("\t\t\tWelcome to Gym Membership Management System\t")
print("============================================================")
print("============================================================")
print("============================================================")
print("Looking for a system that handles all aspects of gym membership management?")
print("Congratulations, you have come to the right place!")
print("Please go through the menu options below to manage gym memberships, trainers, and sessions with ease:")
print("============================================================")
print("============================================================")

#------------------------------------------------------------------------------------------------------
# Add Operations
def add_member():
    conn = connect_db()
    cursor = conn.cursor()
    
    # Input member ID and details
    memberid = int(input("Enter member ID: "))
    name = input("Enter member name: ")
    age = int(input("Enter member age: "))
    contact = input("Enter member contact: ")
    start_date = input("Enter membership start date (YYYY-MM-DD): ")
    end_date = input("Enter membership end date (YYYY-MM-DD): ")
    
    # Insert member into the database
    cursor.execute("""
        INSERT INTO members (member_id, name, age, contact, membership_start_date, membership_end_date)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (memberid, name, age, contact, start_date, end_date))
    
    conn.commit()
    
    # Display success message and show the member's record
    print("Member added successfully!\n")
    print("{:<15} {:<20} {:<5} {:<15} {:<20} {:<20}".format("Member ID", "Name", "Age", "Contact", "Start Date", "End Date"))
    print("="*75)
    print("{:<15} {:<20} {:<5} {:<15} {:<20} {:<20}".format(memberid, name, age, contact, start_date, end_date))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
def add_trainer():
    conn = connect_db()
    cursor = conn.cursor()
    
    # Input trainer ID and details
    trainerid = int(input("Enter trainer ID: "))
    name = input("Enter trainer name: ")
    expertise = input("Enter trainer expertise: ")
    availability = input("Enter trainer availability: ")
    
    # Insert trainer into the database
    cursor.execute("""
        INSERT INTO trainers (trainer_id, name, expertise, availability)
        VALUES (%s, %s, %s, %s)
    """, (trainerid, name, expertise, availability))
    
    conn.commit()
    
    # Display success message and show the trainer's record
    print("Trainer added successfully!\n")
    print("{:<15} {:<20} {:<20} {:<20}".format("Trainer ID", "Name", "Expertise", "Availability"))
    print("="*75)
    print("{:<15} {:<20} {:<20} {:<20}".format(trainerid, name, expertise, availability))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
def add_session():
    conn = connect_db()
    cursor = conn.cursor()
    
    # Input session details
    session_id = int(input("Enter session ID: "))
    member_id = int(input("Enter member ID: "))
    trainer_id = int(input("Enter trainer ID: "))
    session_date = input("Enter session date (YYYY-MM-DD): ")
    session_time = input("Enter session time (HH:MM:SS): ")
    duration = int(input("Enter session duration (in minutes): "))
    training_type = input("Enter training type: ")
    
    # Insert session into the database
    cursor.execute("""
        INSERT INTO sessions (session_id, member_id, trainer_id, session_date, session_time, duration, training_type)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (session_id, member_id, trainer_id, session_date, session_time, duration, training_type))
    
    conn.commit()
    
    # Display success message and show the session's record
    print("Session added successfully!\n")
    print("{:<15} {:<15} {:<15} {:<20} {:<15} {:<10} {:<20}".format("Session ID", "Member ID", "Trainer ID", "Session Date", "Session Time", "Duration", "Training Type"))
    print("="*100)
    print("{:<15} {:<15} {:<15} {:<20} {:<15} {:<10} {:<20}".format(session_id, member_id, trainer_id, session_date, session_time, duration, training_type))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
# Update Operations
def update_member():
    conn = connect_db()
    cursor = conn.cursor()
    
    # Input member ID to update
    member_id = int(input("Enter member ID to update: "))
    
    # Input new member details
    name = input("Enter new name: ")
    age = int(input("Enter new age: "))
    contact = input("Enter new contact: ")
    start_date = input("Enter new membership start date (YYYY-MM-DD): ")
    end_date = input("Enter new membership end date (YYYY-MM-DD): ")
    
    # Update the member in the database
    cursor.execute("""
        UPDATE members
        SET name = %s, age = %s, contact = %s, membership_start_date = %s, membership_end_date = %s
        WHERE member_id = %s
    """, (name, age, contact, start_date, end_date, member_id))
    
    conn.commit()
    
    # Display success message and show the updated member's record
    print("Member updated successfully!\n")
    print("{:<15} {:<20} {:<5} {:<15} {:<20} {:<20}".format("Member ID", "Name", "Age", "Contact", "Start Date", "End Date"))
    print("="*75)
    print("{:<15} {:<20} {:<5} {:<15} {:<20} {:<20}".format(member_id, name, age, contact, start_date, end_date))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
def update_trainer():
    conn = connect_db()
    cursor = conn.cursor()
    
    # Input trainer ID to update
    trainer_id = int(input("Enter trainer ID to update: "))
    
    # Input new trainer details
    name = input("Enter new name: ")
    expertise = input("Enter new expertise: ")
    availability = input("Enter new availability: ")
    
    # Update the trainer in the database
    cursor.execute("""
        UPDATE trainers
        SET name = %s, expertise = %s, availability = %s
        WHERE trainer_id = %s
    """, (name, expertise, availability, trainer_id))
    
    conn.commit()
    
    # Display success message and show the updated trainer's record
    print("Trainer updated successfully!\n")
    print("{:<15} {:<20} {:<20} {:<20}".format("Trainer ID", "Name", "Expertise", "Availability"))
    print("="*75)
    print("{:<15} {:<20} {:<20} {:<20}".format(trainer_id, name, expertise, availability))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
def update_session():
    conn = connect_db()
    cursor = conn.cursor()
    
    # Input session ID to update
    session_id = int(input("Enter session ID to update: "))
    
    # Input new session details
    member_id = int(input("Enter new member ID: "))
    trainer_id = int(input("Enter new trainer ID: "))
    session_date = input("Enter new session date (YYYY-MM-DD): ")
    session_time = input("Enter new session time (HH:MM:SS): ")
    duration = int(input("Enter new duration (in minutes): "))
    training_type = input("Enter new training type: ")
    
    # Update the session in the database
    cursor.execute("""
        UPDATE sessions
        SET member_id = %s, trainer_id = %s, session_date = %s, session_time = %s, duration = %s, training_type = %s
        WHERE session_id = %s
    """, (member_id, trainer_id, session_date, session_time, duration, training_type, session_id))
    
    conn.commit()
    
    # Display success message and show the updated session's record
    print("Session updated successfully!\n")
    print("{:<15} {:<15} {:<15} {:<20} {:<15} {:<10} {:<20}".format("Session ID", "Member ID", "Trainer ID", "Session Date", "Session Time", "Duration", "Training Type"))
    print("="*100)
    print("{:<15} {:<15} {:<15} {:<20} {:<15} {:<10} {:<20}".format(session_id, member_id, trainer_id, session_date, session_time, duration, training_type))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
# Delete Operations
def delete_member():
    conn = connect_db()
    cursor = conn.cursor()
    member_id = int(input("Enter member ID to delete: "))
    
    # Fetch the member details before deleting
    cursor.execute("SELECT * FROM members WHERE member_id = %s", (member_id,))
    member = cursor.fetchone()
    
    if member:
        # Display the member details before deletion
        print("\nMember details before deletion:")
        print("{:<15} {:<20} {:<5} {:<15} {:<20} {:<20}".format("Member ID", "Name", "Age", "Contact", "Start Date", "End Date"))
        print("="*75)
        
        # Ensure proper formatting for date fields
        start_date = member[4] if isinstance(member[4], str) else member[4].strftime('%Y-%m-%d')
        end_date = member[5] if isinstance(member[5], str) else member[5].strftime('%Y-%m-%d')
        print("{:<15} {:<20} {:<5} {:<15} {:<20} {:<20}".format(member[0], member[1], member[2], member[3], start_date, end_date))
        
        # Delete dependent rows from the sessions table
        cursor.execute("DELETE FROM sessions WHERE member_id = %s", (member_id,))
        # Delete the member
        cursor.execute("DELETE FROM members WHERE member_id = %s", (member_id,))
        conn.commit()
        print(f"\nMember ID {member_id} and associated sessions have been deleted successfully!")
    else:
        print("Member not found.")
    conn.close()

#------------------------------------------------------------------------------------------------------
def delete_trainer():
    conn = connect_db()
    cursor = conn.cursor()
    
    # Input the trainer ID to delete
    trainer_id = int(input("Enter trainer ID to delete: "))
    
    # Fetch the trainer details before deleting
    cursor.execute("SELECT * FROM trainers WHERE trainer_id = %s", (trainer_id,))
    trainer = cursor.fetchone()
    
    # If the trainer exists, display details and delete
    if trainer:
        print("\nTrainer details being deleted:")
        print("{:<15} {:<20} {:<20} {:<20}".format("Trainer ID", "Name", "Expertise", "Availability"))
        print("="*75)
        print("{:<15} {:<20} {:<20} {:<20}".format(trainer[0], trainer[1], trainer[2], trainer[3]))
        
        # Delete dependent sessions associated with the trainer
        cursor.execute("DELETE FROM sessions WHERE trainer_id = %s", (trainer_id,))
        # Delete the trainer
        cursor.execute("DELETE FROM trainers WHERE trainer_id = %s", (trainer_id,))
        conn.commit()
        print("\nTrainer and associated sessions deleted successfully!")
    else:
        print(f"Trainer with ID {trainer_id} not found.")
    
    conn.close()

#------------------------------------------------------------------------------------------------------
def delete_session():
    conn = connect_db()
    cursor = conn.cursor()
    
    # Ask the user for the session ID to delete
    session_id = int(input("Enter session ID to delete: "))
    
    # Fetch session details from the database
    cursor.execute("SELECT * FROM sessions WHERE session_id = %s", (session_id,))
    session = cursor.fetchone()
    
    if session:
        # Print session details before deletion
        print("\nSession details before deletion:")
        print("{:<15} {:<15} {:<15} {:<15} {:<15} {:<15} {:<15}".format("Session ID", "Member ID", "Trainer ID", "Session Date", "Session Time", "Duration", "Training Type"))
        print("="*105)
        print("{:<15} {:<15} {:<15} {:<15} {:<15} {:<15} {:<15}".format(session[0], session[1], session[2], str(session[3]), str(session[4]), session[5], session[6]))
        
        # Delete the session from the database
        cursor.execute("DELETE FROM sessions WHERE session_id = %s", (session_id,))
        conn.commit()
        print(f"\nSession ID {session_id} deleted successfully!")
    else:
        print("Session not found.")
    
    conn.close()

#------------------------------------------------------------------------------------------------------
# Membership Expiration Tracking
def track_membership_expiration():
    conn = connect_db()
    cursor = conn.cursor()
    
    # Query to select members with expired memberships
    cursor.execute("SELECT member_id, name, membership_end_date FROM members WHERE membership_end_date < CURDATE()")
    expired_members = cursor.fetchall()
    
    # Checking if there are expired memberships and displaying them
    if expired_members:
        print("\nExpired Memberships:")
        print("{:<10} {:<20} {:<15}".format("ID", "Name", "End Date"))
        print("="*50)
        
        for member in expired_members:
            print("{:<10} {:<20} {:<15}".format(member[0], member[1], member[2]))
    else:
        print("No expired memberships.")
    
    conn.close()

#------------------------------------------------------------------------------------------------------
# Display operations
def show_all_members():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM members")
    members = cursor.fetchall()
    
    # Print the header
    print("{:<10} {:<20} {:<5} {:<15} {:<15} {:<15}".format('member_id', 'Name', 'Age', 'Contact', 'Start Date', 'End Date'))
    print("="*80)
    
    # Print the member data
    for member in members:
        print("{:<10} {:<20} {:<5} {:<15} {:<15} {:<15}".format(member[0], member[1], member[2], member[3], str(member[4]), str(member[5])))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
def show_all_sessions():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sessions")
    sessions = cursor.fetchall()
    
    # Print the header
    print("{:<12} {:<10} {:<10} {:<15} {:<15} {:<10} {:<15}".format("Session ID", "Member ID", "Trainer ID", "Session Date", "Session Time", "Duration", "Training Type"))
    print("=" * 90)
    
    # Print the session data
    for session in sessions:
        session_date = str(session[3])
        session_time = str(session[4])
        duration = str(session[5])
        training_type = session[6]
        print("{:<12} {:<10} {:<10} {:<15} {:<15} {:<10} {:<15}".format(session[0], session[1], session[2], session_date, session_time, duration, training_type))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
def show_all_trainers():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM trainers")
    trainers = cursor.fetchall()
    
    # Print the header
    print("{:<12} {:<20} {:<20} {:<20}".format('trainer_id', 'Name', 'Expertise', 'Availability'))
    print("="*80)
    
    # Print the trainer data
    for trainer in trainers:
        print("{:<12} {:<20} {:<20} {:<20}".format(trainer[0], trainer[1], trainer[2], trainer[3]))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
# Search operations
def search_member_by_name(name):
    conn = connect_db()
    cursor = conn.cursor()
    
    # Search for members where the name contains the input name
    cursor.execute("SELECT * FROM members WHERE name LIKE %s", ('%' + name + '%',))
    members = cursor.fetchall()
    
    # If members are found, display their details
    if members:
        # Print the table headers
        print("{:<10} {:<20} {:<5} {:<15} {:<15} {:<15}".format('Member ID', 'Name', 'Age', 'Contact', 'Start Date', 'End Date'))
        print("="*80)
        
        # Loop through all the members found
        for member in members:
            start_date = member[4].strftime('%Y-%m-%d') if member[4] else "N/A"
            end_date = member[5].strftime('%Y-%m-%d') if member[5] else "N/A"
            print("{:<10} {:<20} {:<5} {:<15} {:<15} {:<15}".format(member[0], member[1], member[2], member[3], start_date, end_date))
    else:
        print("No members found with the name '{}'.".format(name))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
def search_trainer_by_name(name):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM trainers WHERE name LIKE %s", ('%' + name + '%',))
    trainers = cursor.fetchall()
    
    if trainers:
        # Print the header
        print("{:<12} {:<20} {:<20} {:<20}".format('trainer_id', 'Name', 'Expertise', 'Availability'))
        print("="*80)
        
        # Print the matching trainer data
        for trainer in trainers:
            print("{:<12} {:<20} {:<20} {:<20}".format(trainer[0], trainer[1], trainer[2], trainer[3]))
    else:
        print("No trainers found with the name '{}'.".format(name))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
def search_session_by_date(date):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sessions WHERE session_date LIKE %s", ('%' + date + '%',))
    sessions = cursor.fetchall()
    
    if sessions:
        # Print the header
        print("{:<12} {:<10} {:<10} {:<15} {:<15} {:<10} {:<15}".format('session_id', 'member_id', 'trainer_id', 'Session Date', 'Session Time', 'Duration', 'Training Type'))
        print("="*100)
        
        # Print the matching session data
        for session in sessions:
            print("{:<12} {:<10} {:<10} {:<15} {:<15} {:<10} {:<15}".format(session[0], session[1], session[2], str(session[3]), str(session[4]), session[5], session[6]))
    else:
        print("No sessions found on the date '{}'.".format(date))
    
    conn.close()

#------------------------------------------------------------------------------------------------------
# Main Menu
def main_menu():
    while True:
        print("\n1. Add Member")
        print("2. Add Trainer")
        print("3. Add Session")
        print("4. Update Member")
        print("5. Update Trainer")
        print("6. Update Session")
        print("7. Delete Member")
        print("8. Delete Trainer")
        print("9. Delete Session")
        print("10. Show All Members")
        print("11. Search Member by Name")
        print("12. Show All Trainers")
        print("13. Search Trainer by Name")
        print("14. Show All Sessions")
        print("15. Search Session by Date")
        print("16. Track Membership Expiration")
        print("0. Exit")
        print("Please choose any of the above options")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_member()
        elif choice == "2":
            add_trainer()
        elif choice == "3":
            add_session()
        elif choice == "4":
            update_member()
        elif choice == "5":
            update_trainer()
        elif choice == "6":
            update_session()
        elif choice == "7":
            delete_member()
        elif choice == "8":
            delete_trainer()
        elif choice == "9":
            delete_session()
        elif choice == '10':
            show_all_members()
        elif choice == '11':
            name = input("Enter member name to search: ")
            search_member_by_name(name)
        elif choice == '12':
            show_all_trainers()
        elif choice == '13':
            name = input("Enter trainer name to search: ")
            search_trainer_by_name(name)
        elif choice == '14':
            show_all_sessions()
        elif choice == '15':
            date = input("Enter session date to search (YYYY-MM-DD): ")
            search_session_by_date(date)
        elif choice == "16":
            track_membership_expiration()
        elif choice == "0":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# Run the main menu
if __name__ == "__main__":
    main_menu()
