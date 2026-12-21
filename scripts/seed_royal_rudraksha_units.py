# -*- coding: utf-8 -*-
"""
Diya CRM: Seed Unsold Inventory Units for 'Royal Rudraksha'
Blocks A (12), B (23), C (25), D (27) = 87 Units
"""
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

UNITS_DATA = [
    # ── Block A (12 units) ────────────────────────────────────────────────────
    ("A", 4, "402", ""),
    ("A", 8, "802", ""),
    ("A", 10, "1001", ""),
    ("A", 10, "1002", ""),
    ("A", 11, "1101", ""),
    ("A", 11, "1102", ""),
    ("A", 11, "1103", ""),
    ("A", 12, "1202", ""),
    ("A", 12, "1203", ""),
    ("A", 13, "1301", ""),
    ("A", 13, "1302", ""),
    ("A", 13, "1303", ""),

    # ── Block B (23 units) ────────────────────────────────────────────────────
    ("B", 1, "102", ""),
    ("B", 2, "201", ""),
    ("B", 2, "202", ""),
    ("B", 3, "301", ""),
    ("B", 3, "302", ""),
    ("B", 4, "401", ""),
    ("B", 4, "402", ""),
    ("B", 4, "403", ""),
    ("B", 5, "502", ""),
    ("B", 6, "602", ""),
    ("B", 7, "701", ""),
    ("B", 8, "801", ""),
    ("B", 8, "802", ""),
    ("B", 9, "903", ""),
    ("B", 9, "904", ""),
    ("B", 10, "1001", ""),
    ("B", 11, "1101", ""),
    ("B", 11, "1102", ""),
    ("B", 12, "1202", ""),
    ("B", 13, "1301", ""),
    ("B", 13, "1302", ""),
    ("B", 13, "1303", ""),
    ("B", 13, "1304", ""),

    # ── Block C (25 units) ────────────────────────────────────────────────────
    ("C", 1, "101", ""),
    ("C", 1, "102", ""),
    ("C", 2, "201", ""),
    ("C", 2, "202", ""),
    ("C", 3, "302", ""),
    ("C", 4, "402", ""),
    ("C", 4, "403", ""),
    ("C", 5, "503", ""),
    ("C", 6, "602", ""),
    ("C", 6, "603", ""),
    ("C", 7, "702", ""),
    ("C", 7, "703", ""),
    ("C", 8, "802", ""),
    ("C", 8, "803", ""),
    ("C", 9, "902", ""),
    ("C", 9, "903", ""),
    ("C", 10, "1002", ""),
    ("C", 10, "1003", ""),
    ("C", 11, "1102", ""),
    ("C", 11, "1103", ""),
    ("C", 12, "1202", ""),
    ("C", 12, "1203", ""),
    ("C", 13, "1301", ""),
    ("C", 13, "1303", ""),
    ("C", 13, "1304", ""),

    # ── Block D (27 units) ────────────────────────────────────────────────────
    ("D", 2, "202", ""),
    ("D", 4, "406", ""),
    ("D", 6, "606", ""),
    ("D", 7, "702", ""),
    ("D", 7, "705", ""),
    ("D", 8, "805", ""),
    ("D", 8, "806", ""),
    ("D", 9, "901", ""),
    ("D", 9, "902", ""),
    ("D", 9, "904", ""),
    ("D", 9, "905", ""),
    ("D", 10, "1001", ""),
    ("D", 10, "1002", ""),
    ("D", 10, "1004", ""),
    ("D", 10, "1005", ""),
    ("D", 11, "1101", ""),
    ("D", 11, "1104", ""),
    ("D", 11, "1105", ""),
    ("D", 12, "1201", ""),
    ("D", 12, "1203", ""),
    ("D", 12, "1204", ""),
    ("D", 12, "1205", ""),
    ("D", 12, "1206", ""),
    ("D", 13, "1302", "PENTHOUSE"),
    ("D", 13, "1303", ""),
    ("D", 13, "1305", "PENTHOUSE"),
    ("D", 13, "1306", ""),
]


def seed_royal_rudraksha_units():
    print("===================================================================")
    print(" 🏢 DIYA CRM: Seeding Unsold Inventory for 'Royal Rudraksha'")
    print(f" 📦 Total Units to Seed: {len(UNITS_DATA)}")
    print("===================================================================")

    upsert_lines = []
    for block, floor, unit_no, remarks in UNITS_DATA:
        name = f"{block}-{unit_no}"
        floor_key = str(floor).zfill(2)
        remarks_sql = f"'{remarks}'" if remarks else "NULL"
        upsert_lines.append(f"""
        IF EXISTS (SELECT 1 FROM crm_property_unit WHERE company_id = comp_id AND block = '{block}' AND unit_no = '{unit_no}') THEN
            UPDATE crm_property_unit
            SET floor = '{floor_key}',
                name = '{name}',
                status = 'available',
                remarks = COALESCE(NULLIF({remarks_sql}, ''), remarks),
                write_date = NOW()
            WHERE company_id = comp_id AND block = '{block}' AND unit_no = '{unit_no}';
            upd_count := upd_count + 1;
        ELSE
            INSERT INTO crm_property_unit
                (name, unit_no, block, floor, size_sq_yard, facing, location_charge, status, remarks, company_id, create_date, write_date)
            VALUES
                ('{name}', '{unit_no}', '{block}', '{floor_key}', '285', 'main_road', false, 'available', {remarks_sql}, comp_id, NOW(), NOW());
            ins_count := ins_count + 1;
        END IF;
        """)

    all_upserts = "\n".join(upsert_lines)

    sql = f"""
DO $$
DECLARE
    comp_id INT;
    comp_name VARCHAR;
    ins_count INT := 0;
    upd_count INT := 0;
BEGIN
    SELECT id, name INTO comp_id, comp_name FROM res_company
    WHERE name ILIKE '%rudraksha%' OR name ILIKE '%royal%'
    ORDER BY id ASC LIMIT 1;

    IF comp_id IS NULL THEN
        RAISE EXCEPTION 'Royal Rudraksha company not found in res_company!';
    END IF;

    RAISE NOTICE 'Found Company: % (ID: %)', comp_name, comp_id;

{all_upserts}

    RAISE NOTICE '✅ Royal Rudraksha Inventory Seeded! Inserted: %, Updated: %', ins_count, upd_count;
END $$;
"""

    cmd = ["sudo", "-u", "postgres", "psql", "-d", "diyacrm", "-c", sql]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print(res.stdout)
    if res.stderr:
        print(res.stderr)


if __name__ == "__main__":
    seed_royal_rudraksha_units()
