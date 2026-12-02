import csv

# filename = 'records.csv'
# filename = 'records_discount.csv'
filename = 'records_discount_semicolon.csv'

columns = []
rows = []

with open(filename, "r") as csv_f:
    dialect = csv.Sniffer().sniff(csv_f.read(1024))
    print(dialect.delimiter)
    print(dialect.quotechar)
    # ;
    # "
    # csv_reader = csv.reader(csv_f)

    csv_f.seek(0)  # zacznij czytać od początku pliku
    # csv_reader = csv.reader(csv_f, delimiter=";")
    csv_reader = csv.reader(csv_f, delimiter=dialect.delimiter)

    print(csv_reader)  # <_csv.reader object at 0x00000189BCB65660>

    # StopIteration - koniec danych
    columns = next(csv_reader)  # odczytaj i ustaw na następny

    for row in csv_reader:  # odczyt od kolejnego wiersza (tu od drugiego)
        rows.append(row)

print("Columns:", columns)  # Columns: ['name', 'branch', 'year', 'cgpa']
print("Rows:", rows)
# Rows: [['radek', 'coe', '3', '0']]
