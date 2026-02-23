from database.db import get_summary

summary = get_summary()

print("\nJob Application Summary:\n")
for status, count in summary:
    print(f"{status}: {count}")
