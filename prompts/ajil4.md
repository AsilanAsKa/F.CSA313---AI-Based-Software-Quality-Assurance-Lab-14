# Ажил 4 — Synthetic Data Validation

## AI мэдээлэл
- AI: ChatGPT
- Model: GPT-6
- Огноо: 2026-12-15

## Prompt 1 — Synthetic Data Generation

Generate 20 completely fictional user records in CSV format.

Required columns:
name,email,age,country,role

Requirements:
- Exactly 20 data rows.
- Use fictional names and example.com email addresses.
- Age must be an integer between 1 and 119.
- No duplicate email addresses.
- No empty fields.
- Do not use real personal information.
- Output only valid CSV.

## Үр дүн
- users.csv файлд 20 зохиомол хэрэглэгчийн мөр байна.
- Header-тэй нийлээд 21 мөр.
- Цэвэр өгөгдлийн шалгалт: 0 алдаа.

## Prompt 2 — Data Validation Review

Review the following Python data validation requirements:
1. Check required CSV columns.
2. Detect empty fields.
3. Detect duplicate email addresses.
4. Validate email format.
5. Validate age: 0 < age < 120.

Explain possible edge cases and suggest improvements.

## Туршилтын үр дүн
- users.csv: 20 мөр, 0 алдаа.
- users-bad.csv: 8 мөр, 8 алдаа.
- results/check-v1.txt
- results/check-bad.txt

## Хүний хяналт
AI-ийн санал болгосон өгөгдлийг CSV файлд ашиглахаас өмнө
мөрийн тоо, баганын бүтэц, давхардал болон утгуудыг шалгасан.
