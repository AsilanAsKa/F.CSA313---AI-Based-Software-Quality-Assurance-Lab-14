"""
Лаб 14, Ажил 5: Өгөгдлийн чанарын дүрмийн тестүүд.
Хэмжүүр бүрд зөрчил илрүүлэх болон цэвэр мөрийг зөвшөөрөх тесттэй.
"""
from check_staff import (
    check_uniqueness,
    check_completeness,
    check_validity,
    check_consistency,
    check_accuracy,
    check_timeliness,
    k_anonymity,
)


def row(**kw):
    """Бүх дүрмийг хангасан жишиг цэвэр мөр."""
    base = {
        "staff_id": "S10001",
        "lastname": "Бат",
        "firstname": "Болд",
        "unit_id": "U01",
        "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш",
        "education": "Магистр",
        "email": "bold.b@example.edu",
        "ext_phone": "1234",
        "room": "304",
        "hire_date": "2015-09-01",
        "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


# ------------------------- Uniqueness -------------------------

def test_u1_exact_duplicate_is_found():
    assert [n for n, _ in check_uniqueness(rows_of(row(), row()))] == [3]


def test_u2_same_id_different_person_is_found():
    rows = rows_of(row(), row(lastname="Дорж", firstname="Сүх"))
    assert any("U2" in reason for _, reason in check_uniqueness(rows))


def test_uniqueness_accepts_clean_rows():
    rows = rows_of(
        row(),
        row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"),
    )
    assert check_uniqueness(rows) == []


# ------------------------- Completeness -------------------------

def test_completeness_finds_missing_email():
    found = check_completeness(rows_of(row(email="")))
    assert any(n == 2 and "email" in reason for n, reason in found)


def test_completeness_finds_placeholder_value():
    found = check_completeness(rows_of(row(unit_name="-")))
    assert any(n == 2 and "unit_name" in reason for n, reason in found)


def test_completeness_accepts_complete_row():
    assert check_completeness(rows_of(row())) == []


def test_completeness_finds_optional_field_placeholders():
    placeholders = ["-", "0", "мэдээлэл байхгүй", "   "]

    for field in ("ext_phone", "room"):
        for value in placeholders:
            found = check_completeness(rows_of(row(**{field: value})))

            assert any(
                n == 2 and "C2" in reason and field in reason
                for n, reason in found
            ), f"{field} талбарын {value!r} утгыг илрүүлсэнгүй"


def test_completeness_finds_empty_optional_fields():
    found = check_completeness(
        rows_of(row(ext_phone="", room=""))
    )

    assert any(
        n == 2 and "C2" in reason and "ext_phone" in reason
        for n, reason in found
    )

    assert any(
        n == 2 and "C2" in reason and "room" in reason
        for n, reason in found
    )



# ------------------------- Validity -------------------------

def test_validity_finds_invalid_email():
    found = check_validity(rows_of(row(email="not-an-email")))
    assert any("V2" in reason for _, reason in found)


def test_validity_finds_invalid_hire_date():
    found = check_validity(rows_of(row(hire_date="2030-01-01")))
    assert any("V5" in reason for _, reason in found)


def test_validity_finds_invalid_phone_and_room():
    found = check_validity(rows_of(row(ext_phone="123", room="12A")))
    reasons = [reason for _, reason in found]
    assert any("V3" in reason for reason in reasons)
    assert any("V4" in reason for reason in reasons)


def test_validity_accepts_valid_values():
    assert check_validity(rows_of(row())) == []


# ------------------------- Consistency -------------------------

def test_consistency_finds_latin_name():
    found = check_consistency(rows_of(row(firstname="Bold")))
    assert any("S1" in reason for _, reason in found)


def test_consistency_finds_unknown_education():
    found = check_consistency(rows_of(row(education="Бүрэн дунд")))
    assert any("S3" in reason for _, reason in found)


def test_consistency_accepts_clean_row():
    assert check_consistency(rows_of(row())) == []


# ------------------------- Accuracy -------------------------

def test_accuracy_finds_unknown_unit_id():
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    found = check_accuracy(rows_of(row(unit_id="U99")), units)
    assert any("A1" in reason for _, reason in found)


def test_accuracy_finds_unit_name_mismatch():
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    found = check_accuracy(rows_of(row(unit_name="Математикийн тэнхим")), units)
    assert any("A2" in reason for _, reason in found)


def test_accuracy_accepts_matching_reference():
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    assert check_accuracy(rows_of(row()), units) == []


# ------------------------- Timeliness -------------------------

def test_timeliness_finds_old_record():
    found = check_timeliness(rows_of(row(updated_at="2023-08-01")))
    assert any("T1" in reason for _, reason in found)


def test_timeliness_accepts_two_year_boundary():
    found = check_timeliness(rows_of(row(updated_at="2024-09-01")))
    assert found == []


def test_timeliness_accepts_recent_record():
    assert check_timeliness(rows_of(row(updated_at="2026-03-01"))) == []


# ------------------------- k-anonymity -------------------------

def test_k_anonymity_finds_singleton_group():
    rows = rows_of(
        row(),
        row(staff_id="S10002", unit_id="U02"),
    )
    assert k_anonymity(rows) == [2, 3]


def test_k_anonymity_does_not_flag_repeated_group():
    rows = rows_of(
        row(),
        row(staff_id="S10002", email="second@example.edu"),
    )
    assert k_anonymity(rows) == []
