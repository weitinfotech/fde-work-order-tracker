import argparse ,csv
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

REQUIRED_FIELDS = {
    "id",
    "title",
    "status",
    "equipment_id",
    "hours_spent"
}

@dataclass(frozen=True, slots=True)
class WorkOrder:
    work_order_id: str
    title: str
    status: str
    equipment_id: str
    hour_spent: float

@dataclass(frozen=True, slots=True)
class Report:
    status_counts: Counter[str]
    top_equipment: list[tuple[str,float]]
    average_open_hours: float
    bad_rows: str
def load_work_orders(csv_path: Path) -> tuple[list[WorkOrder], int]:
    work_orders: list[WorkOrder] = []
    bad_rows = 0

    with csv_path.open(
        mode="r",
        encoding="utf-8",
        newline="",
    ) as csv_file:
        reader = csv.DictReader(csv_file)

        if reader.fieldnames is None:
            raise ValueError("CSV file does not contain a header")

        missing_headers = REQUIRED_FIELDS - set(reader.fieldnames)

        if missing_headers:
            missing = ", ".join(sorted(missing_headers))
            raise ValueError(f"Missing CSV columns: {missing}")

        for row in reader:
            try:
                required_values = [
                    row["id"],
                    row["title"],
                    row["status"],
                    row["equipment_id"],
                    row["hours_spent"],
                ]

                if any(not value or not value.strip() for value in required_values):
                    raise ValueError("Missing required value")

                work_orders.append(
                    WorkOrder(
                        work_order_id=row["id"].strip(),
                        title=row["title"].strip(),
                        status=row["status"].strip().lower(),
                        equipment_id=row["equipment_id"].strip(),
                        hours_spent=float(row["hours_spent"]),
                    )
                )
            except (KeyError, TypeError, ValueError):
                bad_rows += 1

    return work_orders, bad_rows


def build_report(
    work_orders: list[WorkOrder],
    bad_rows: int,
) -> Report:
    status_counts = Counter(
        work_order.status for work_order in work_orders
    )

    hours_by_equipment: dict[str, float] = {}

    for work_order in work_orders:
        current_hours = hours_by_equipment.get(
            work_order.equipment_id,
            0.0,
        )

        hours_by_equipment[work_order.equipment_id] = (
            current_hours + work_order.hours_spent
        )

    top_equipment = sorted(
        hours_by_equipment.items(),
        key=lambda item: item[1],
        reverse=True,
    )[:3]

    open_hours = [
        work_order.hours_spent
        for work_order in work_orders
        if work_order.status == "open"
    ]

    average_open_hours = (
        sum(open_hours) / len(open_hours)
        if open_hours
        else 0.0
    )

    return Report(
        status_counts=status_counts,
        top_equipment=top_equipment,
        average_open_hours=average_open_hours,
        bad_rows=bad_rows,
    )


def print_report(report: Report) -> None:
    print("Counts by status:")

    for status, count in sorted(report.status_counts.items()):
        print(f"  {status}: {count}")

    print("Top equipment by hours:")

    for equipment_id, hours in report.top_equipment:
        print(f"  {equipment_id}: {hours:.2f}")

    print(
        "Average hours of open orders: "
        f"{report.average_open_hours:.2f}"
    )

    print(f"Bad rows: {report.bad_rows}")


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a work-order CSV report."
    )

    parser.add_argument(
        "csv_path",
        type=Path,
        help="Path to the work-order CSV file.",
    )

    return parser.parse_args()


def main() -> None:
    arguments = parse_arguments()

    work_orders, bad_rows = load_work_orders(arguments.csv_path)

    report = build_report(work_orders, bad_rows)

    print_report(report)


if __name__ == "__main__":
    main()
    