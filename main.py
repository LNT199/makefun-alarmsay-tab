ENTRY = "Loan me nine minutes. Put it on tomorrow-me's tab — he still owes you for setting 6:00 like a man with a future."

print(ENTRY)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(ENTRY)
except OSError:
    pass
