#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    found = []
    seen_rows = set()
    seen_ids = {}

    for n, r in rows:
        # U1: бүх талбараараа ижил мөр
        key = tuple(r.values())
        if key in seen_rows:
            found.append((n, "U1 яг ижил мөр"))
        seen_rows.add(key)

        # U2: нэг ID өөр хүнд олгогдсон
        staff_id = r["staff_id"]
        person = (r["lastname"], r["firstname"])

        if staff_id in seen_ids:
            if seen_ids[staff_id] != person:
                found.append((n, "U2 staff_id өөр хүнд давхардсан"))
        else:
            seen_ids[staff_id] = person

    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    # TODO: заавал талбар хоосон; орлуулагч утгууд ('0', '-', 'мэдээлэл байхгүй' ...)
    found = []

    required = [
        "staff_id", "lastname", "firstname", "unit_id",
        "unit_name", "job_title", "education", "email",
        "hire_date", "updated_at"
    ]

    optional = ["ext_phone", "room"]

    placeholders = {"", "-", "0", "мэдээлэл байхгүй"}

    for n, r in rows:
        # C1: Заавал бөглөх талбарууд
        for field in required:
            value = (r.get(field) or "").strip()

            if value.casefold() in placeholders:
                found.append((n, f"C1 {field} утгагүй"))

        # C2: Заавал биш талбарын хоосон болон орлуулагч утга
        for field in optional:
            value = (r.get(field) or "").strip()

            if value.casefold() in placeholders:
                found.append((n, f"C2 {field} утгагүй"))

    return found

# ------------------------------------------------------------------ Validity
def check_validity(rows):
    # TODO: email формат, нэг нүдэнд олон email, огноо, утас/өрөөний формат
    found = []

    for n, r in rows:
        # V1: staff_id формат
        staff_id = r["staff_id"].strip()
        if staff_id and not re.fullmatch(r"S\d{5}", staff_id):
            found.append((n, "V1 staff_id формат буруу"))

        # V2: Email формат
        email = r["email"].strip()
        if email:
            if (
                email.count("@") != 1
                or re.search(r"[\s,;]", email)
                or not re.fullmatch(
                    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
                    email
                )
            ):
                found.append((n, "V2 email формат буруу"))

        # V3: Утасны дугаар — 4 оронтой
        phone = r["ext_phone"].strip()
        if phone and phone not in {"-", "0", "мэдээлэл байхгүй"}:
            if not re.fullmatch(r"\d{4}", phone):
                found.append((n, "V3 ext_phone формат буруу"))

        # V4: Өрөө — 3 орон + кирилл жижиг үсэг байж болно
        room = r["room"].strip()
        if room and room not in {"-", "0", "мэдээлэл байхгүй"}:
            if not re.fullmatch(r"\d{3}[а-яё]?", room):
                found.append((n, "V4 room формат буруу"))

        # V5: Ажилд орсон огноо
        hire_date = r["hire_date"].strip()
        if hire_date:
            try:
                parsed = date.fromisoformat(hire_date)
                if parsed.isoformat() != hire_date or parsed > AS_OF:
                    found.append((n, "V5 hire_date буруу"))
            except ValueError:
                found.append((n, "V5 hire_date буруу"))

        # V6: Мэдээлэл шинэчилсэн огноо
        updated_at = r["updated_at"].strip()
        if updated_at:
            try:
                parsed = date.fromisoformat(updated_at)
                if parsed.isoformat() != updated_at:
                    found.append((n, "V6 updated_at формат буруу"))
            except ValueError:
                found.append((n, "V6 updated_at формат буруу"))

    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    # TODO: нэрэнд латин үсэг, илүү зай, хяналттай жагсаалтаас гадуур утга
    found = []

    allowed_jobs = {
        "Профессор",
        "Дэд профессор",
        "Ахлах багш",
        "Багш",
        "Туслах багш",
        "Мэргэжилтэн",
        "Ахлах мэргэжилтэн",
        "Нягтлан бодогч",
        "Номын санч",
        "Инженер",
        "Менежер"
    }

    allowed_education = {
        "Бакалавр",
        "Магистр",
        "Доктор"
    }

    for n, r in rows:
        # S1: Нэрийн бичилт, зай болон кирилл үсэг
        for field in ("lastname", "firstname"):
            value = r[field]

            if value != value.strip() or "  " in value:
                found.append((n, f"S1 {field} илүү зайтай"))

            if value and not re.fullmatch(r"[\u0400-\u04FF-]+", value):
                found.append((n, f"S1 {field} кирилл бичилт буруу"))

        # S2: Албан тушаалын нэр
        if r["job_title"].strip() not in allowed_jobs:
            found.append((n, "S2 job_title жагсаалтад байхгүй"))

        # S3: Боловсролын зэрэг
        if r["education"].strip() not in allowed_education:
            found.append((n, "S3 education жагсаалтад байхгүй"))

    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    # TODO: units.csv лавлахтай тулгах. units = {"U01": "Компьютерийн ухааны тэнхим", ...}
    found = []

    for n, r in rows:
        unit_id = r["unit_id"].strip()
        unit_name = r["unit_name"].strip()

        # A1: unit_id лавлахад байхгүй
        if unit_id and unit_id not in units:
            found.append((n, "A1 unit_id лавлахад байхгүй"))

        # A2: unit_name лавлахын нэртэй тохирохгүй
        elif unit_id in units and unit_name and unit_name != units[unit_id]:
            found.append((n, "A2 unit_name лавлахтай тохирохгүй"))

    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    # TODO: updated_at хуучирсан эсэх
    found = []
    threshold = date(2024, 9, 1)

    for n, r in rows:
        value = r["updated_at"].strip()

        if not value:
            continue

        try:
            updated = date.fromisoformat(value)

            if updated.isoformat() == value and updated < threshold:
                found.append((n, "T1 мэдээлэл 2 жилээс хуучирсан"))

        except ValueError:
            continue

    return found    


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    # TODO (Ажил 5в)
    counts = Counter(
        tuple(r[field].strip() for field in qi)
        for _, r in rows
    )

    found = []

    for n, r in rows:
        key = tuple(r[field].strip() for field in qi)

        if counts[key] == 1:
            found.append(n)

    return found


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
