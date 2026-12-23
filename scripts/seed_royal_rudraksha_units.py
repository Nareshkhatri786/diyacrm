# -*- coding: utf-8 -*-
"""
Diya CRM: Update/Seed Royal Rudraksha Inventory with Exact Sq. Yards & No Facing
Blocks A (12), B (23), C (25), D (28) = 88 Units
- Sets exact size_sq_yard (230, 240, 242, 298, 318, 436)
- Removes facing (sets facing = NULL) for all Royal Rudraksha units
- Inserts D-803 (242 sq yd) if missing
- Preserves PENTHOUSE remarks on D-1302 and D-1305
"""
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# (Block, Floor, Unit No, Size Sq. Yard, Remarks)
UNITS_DATA = [
    # ── Block A (12 units) ────────────────────────────────────────────────────
    ("A", 4, "402", "318", ""),
    ("A", 8, "802", "318", ""),
    ("A", 10, "1001", "298", ""),
    ("A", 10, "1002", "318", ""),
    ("A", 11, "1101", "298", ""),
    ("A", 11, "1102", "318", ""),
    ("A", 11, "1103", "436", ""),
    ("A", 12, "1202", "318", ""),
    ("A", 12, "1203", "436", ""),
    ("A", 13, "1301", "298", ""),
    ("A", 13, "1302", "318", ""),
    ("A", 13, "1303", "436", ""),

    # ── Block B (23 units) ────────────────────────────────────────────────────
    ("B", 1, "102", "318", ""),
    ("B", 2, "201", "298", ""),
    ("B", 2, "202", "318", ""),
    ("B", 3, "301", "298", ""),
    ("B", 3, "302", "318", ""),
    ("B", 4, "401", "298", ""),
    ("B", 4, "402", "318", ""),
    ("B", 4, "403", "318", ""),
    ("B", 5, "502", "318", ""),
    ("B", 6, "602", "318", ""),
    ("B", 7, "701", "298", ""),
    ("B", 8, "801", "298", ""),
    ("B", 8, "802", "318", ""),
    ("B", 9, "903", "318", ""),
    ("B", 9, "904", "298", ""),
    ("B", 10, "1001", "298", ""),
    ("B", 11, "1101", "298", ""),
    ("B", 11, "1102", "318", ""),
    ("B", 12, "1202", "318", ""),
    ("B", 13, "1301", "298", ""),
    ("B", 13, "1302", "318", ""),
    ("B", 13, "1303", "318", ""),
    ("B", 13, "1304", "298", ""),

    # ── Block C (25 units) ────────────────────────────────────────────────────
    ("C", 1, "101", "240", ""),
    ("C", 1, "102", "240", ""),
    ("C", 2, "201", "240", ""),
    ("C", 2, "202", "240", ""),
    ("C", 3, "302", "240", ""),
    ("C", 4, "402", "240", ""),
    ("C", 4, "403", "240", ""),
    ("C", 5, "503", "240", ""),
    ("C", 6, "602", "240", ""),
    ("C", 6, "603", "240", ""),
    ("C", 7, "702", "240", ""),
    ("C", 7, "703", "240", ""),
    ("C", 8, "802", "240", ""),
    ("C", 8, "803", "240", ""),
    ("C", 9, "902", "240", ""),
    ("C", 9, "903", "240", ""),
    ("C", 10, "1002", "240", ""),
    ("C", 10, "1003", "240", ""),
    ("C", 11, "1102", "240", ""),
    ("C", 11, "1103", "240", ""),
    ("C", 12, "1202", "240", ""),
    ("C", 12, "1203", "240", ""),
    ("C", 13, "1301", "240", ""),
    ("C", 13, "1303", "240", ""),
    ("C", 13, "1304", "240", ""),

    # ── Block D (28 units) ────────────────────────────────────────────────────
    ("D", 2, "202", "242", ""),
    ("D", 4, "406", "242", ""),
    ("D", 6, "606", "242", ""),
    ("D", 7, "702", "242", ""),
    ("D", 7, "705", "242", ""),
    ("D", 8, "803", "242", ""),
    ("D", 8, "805", "242", ""),
    ("D", 8, "806", "242", ""),
    ("D", 9, "901", "230", ""),
    ("D", 9, "902", "242", ""),
    ("D", 9, "904", "230", ""),
    ("D", 9, "905", "242", ""),
    ("D", 10, "1001", "230", ""),
    ("D", 10, "1002", "242", ""),
    ("D", 10, "1004", "230", ""),
    ("D", 10, "1005", "242", ""),
    ("D", 11, "1101", "230", ""),
    ("D", 11, "1104", "230", ""),
    ("D", 11, "1105", "242", ""),
    ("D", 12, "1201", "230", ""),
    ("D", 12, "1203", "242", ""),
    ("D", 12, "1204", "230", ""),
    ("D", 12, "1205", "242", ""),
    ("D", 12, "1206", "242", ""),
    ("D", 13, "1302", "242", "PENTHOUSE"),
    ("D", 13, "1303", "242", ""),
    ("D", 13, "1305", "242", "PENTHOUSE"),
    ("D", 13, "1306", "242", ""),
]


def seed_royal_rudraksha_units():
    print("===================================================================")
    print(" 🏢 DIYA CRM: Updating 'Royal Rudraksha' Sizes & Removing Facing")
    print(f" 📦 Total Units: {len(UNITS_DATA)}")
    print("===================================================================")

    upsert_lines = []
    for block, floor, unit_no, size_sq_yard, remarks in UNITS_DATA:
        name = f"{block}-{unit_no}"
        floor_key = str(floor).zfill(2)
        remarks_sql = f"'{remarks}'" if remarks else "NULL"
        upsert_lines.append(f"""
        IF EXISTS (SELECT 1 FROM crm_property_unit WHERE company_id = comp_id AND block = '{block}' AND unit_no = '{unit_no}') THEN
            UPDATE crm_property_unit
            SET floor = '{floor_key}',
                name = '{name}',
                size_sq_yard = '{size_sq_yard}',
                facing = NULL,
                status = 'available',
                remarks = COALESCE(NULLIF({remarks_sql}, ''), remarks),
                write_date = NOW()
            WHERE company_id = comp_id AND block = '{block}' AND unit_no = '{unit_no}';
            upd_count := upd_count + 1;
        ELSE
            INSERT INTO crm_property_unit
                (name, unit_no, block, floor, size_sq_yard, facing, location_charge, status, remarks, company_id, create_date, write_date)
            VALUES
                ('{name}', '{unit_no}', '{block}', '{floor_key}', '{size_sq_yard}', NULL, false, 'available', {remarks_sql}, comp_id, NOW(), NOW());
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

    -- Make facing nullable in DB if it still has NOT NULL constraint from before
    ALTER TABLE crm_property_unit ALTER COLUMN facing DROP NOT NULL;

    -- Clear facing for all Royal Rudraksha units
    UPDATE crm_property_unit SET facing = NULL WHERE company_id = comp_id;

{all_upserts}

    RAISE NOTICE '✅ Royal Rudraksha Inventory Updated! Inserted: %, Updated: %', ins_count, upd_count;
END $$;
"""

    cmd = ["sudo", "-u", "postgres", "psql", "-d", "diyacrm", "-c", sql]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print(res.stdout)
    if res.stderr:
        print(res.stderr)


if __name__ == "__main__":
    seed_royal_rudraksha_units()
