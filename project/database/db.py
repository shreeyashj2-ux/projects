from database.db import mark_as_applied, update_status

job_id = input("Enter Job ID: ")

print("\n1. Applied")
print("2. Interview")
print("3. Accepted")
print("4. Rejected")

choice = input("Choose status: ")

if choice == "1":
    mark_as_applied(job_id)
elif choice == "2":
    update_status(job_id, "INTERVIEW")
elif choice == "3":
    update_status(job_id, "ACCEPTED")
elif choice == "4":
    update_status(job_id, "REJECTED")

print("Status updated successfully!")
