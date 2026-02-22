import sys
import os
import csv

# ensure project root is on sys.path
root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if root not in sys.path:
    sys.path.insert(0, root)

from backend.database import SessionLocal
from backend.vector import get_embedding
from backend.models.legal_section import LegalSection


def main():
    db = SessionLocal()

    try:
        csv_path = os.path.join(root, "data", "bns_sections.csv")

        with open(csv_path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                # Avoid duplicate section insert
                exists = db.query(LegalSection).filter_by(
                    act_name=row["act_name"],
                    section_number=row["section_number"]
                ).first()

                if exists:
                    continue

                combined_text = f"{row['section_number']} {row['explanation']} {row['keywords']}"

                embedding = get_embedding(combined_text)

                record = LegalSection(
                    act_name=row["act_name"],
                    section_number=row["section_number"],
                    explanation=row["explanation"],
                    punishment=row["punishment"],
                    keywords=row["keywords"],
                    embedding=embedding,
                )

                db.add(record)

        db.commit()
        print("Seeding completed successfully.")

    except Exception as e:
        db.rollback()
        print("Error during seeding:", e)
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()