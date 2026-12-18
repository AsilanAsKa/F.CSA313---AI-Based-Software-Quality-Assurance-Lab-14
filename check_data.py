import csv
import re
import sys

REQUIRED_COLUMNS = ["name", "email", "age", "country", "role"]


def check_data(filename):
    errors = []
    emails = set()
    row_count = 0

    with open(filename, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != REQUIRED_COLUMNS:
            print("ERROR: CSV баганын бүтэц буруу байна.")
            return

        for line_number, row in enumerate(reader, start=2):
            row_count += 1

            # Хоосон утга шалгах
            for column in REQUIRED_COLUMNS:
                if not row[column] or not row[column].strip():
                    errors.append(
                        f"Мөр {line_number}: {column} хоосон байна."
                    )

            # Давхардсан email шалгах
            email = row["email"].strip().lower()
            if email in emails:
                errors.append(
                    f"Мөр {line_number}: email давхардсан ({email})."
                )
            emails.add(email)

            # Email формат шалгах
            if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
                errors.append(
                    f"Мөр {line_number}: email формат буруу ({email})."
                )

            # Нас шалгах
            try:
                age = int(row["age"])
                if not 0 < age < 120:
                    errors.append(
                        f"Мөр {line_number}: нас буруу ({age})."
                    )
            except ValueError:
                errors.append(
                    f"Мөр {line_number}: нас бүхэл тоо биш."
                )

    # Өгөгдлийн мөрийн тоо яг 20 байх ёстой
    if row_count != 20:
        errors.append(
            f"Мөрийн тоо буруу: 20 байх ёстой, харин {row_count} байна."
        )

    print(f"Нийт өгөгдлийн мөр: {row_count}")
    print(f"Илэрсэн алдааны тоо: {len(errors)}")

    for error in errors:
        print("-", error)

    if not errors:
        print("Амжилттай: Өгөгдөл шалгалтад тэнцлээ.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Хэрэглээ: python3 check_data.py <csv_file>")
        sys.exit(1)

    check_data(sys.argv[1])
