import argparse
import logging
import sys
from pathlib import Path

from gradebook.errors import GradebookError
from gradebook.models import TraineeRecord
from gradebook.parsing import load_file
from gradebook.reports import list_records, summarise
from gradebook.services import fetch
from gradebook.storage import load, save


logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

STATE_FILE = "gradebook.json"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Trainee Gradebook CLI"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    #load command
    load_parser = subparsers.add_parser(
        "load",
        help="Load trainee records from a text file"
    )
    load_parser.add_argument("file")

    #add command
    add_parser = subparsers.add_parser(
        "add",
        help="Add a trainee record"
    )
    add_parser.add_argument("name")
    add_parser.add_argument("score", type=int)

    #list command
    list_parser = subparsers.add_parser(
        "list",
        help="List trainee records"
    )
    list_parser.add_argument(
        "--passing",
        action="store_true"
    )

    #report command
    subparsers.add_parser(
        "report",
        help="Display gradebook statistics"
    )

    #fetch command
    fetch_parser = subparsers.add_parser(
        "fetch",
        help="Fetch supplementary trainee data"
    )
    fetch_parser.add_argument("id", type=int)

    #save command
    subparsers.add_parser(
        "save",
        help="Save gradebook state"
    )

    #load-state command
    subparsers.add_parser(
        "load-state",
        help="Restore gradebook state"
    )

    args = parser.parse_args()

    try:
        #Restore previously saved records if available
        if Path(STATE_FILE).exists():
            records = load(STATE_FILE)
        else:
            records: list[TraineeRecord] = []

        if args.command == "load":
            records = load_file(args.file)
            save(records, STATE_FILE)
            logging.info("Loaded and saved %d records", len(records))

        elif args.command == "add":
            record = TraineeRecord(args.name, args.score)
            records.append(record)
            save(records, STATE_FILE)
            print(record)

        elif args.command == "list":
            for record in list_records(records, args.passing):
                print(record)

        elif args.command == "report":
            print(summarise(records))

        elif args.command == "fetch":
            result = fetch(args.id)
            if result is not None:
                print(result)
            else:
                logging.warning("Unable to fetch trainee data")

        elif args.command == "save":
            save(records, STATE_FILE)
            logging.info("Gradebook saved")

        elif args.command == "load-state":
            records = load(STATE_FILE)
            logging.info("Gradebook restored")

        return 0

    except GradebookError as error:
        logging.error("%s", error)
        return 1


if __name__ == "__main__":
    sys.exit(main())
