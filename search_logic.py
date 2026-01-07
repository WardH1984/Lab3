import json
import os
from pathlib import Path

# Fixed filter
SERVICES = ["walking", "feeding", "overnight", "longwalk"]
LOCATIONS = ["Eskilstuna", "Västerås"]
PETS = ["dog", "cat"]


def load_jobs(path: str = "jobs.json") -> list[dict]:
    # Load jobs from JSON file
    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Could not find {path}. Make sure it is in the same folder as this script."
        )

    with file_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    # Checking job objects
    if not isinstance(data, list):
        raise ValueError("jobs.json must contain a list of job objects.")

    return data


def filter_jobs(
    jobs: list[dict],
    service: str,
    location: str | None = None,
    pet: str | None = None,
) -> list[dict]:
    # Filters jobs based on service
    # Location / pet (optional)
    service = service.strip().lower()
    location = location.strip().lower() if location is not None else None
    pet = pet.strip().lower() if pet is not None else None

    results: list[dict] = []

    for job in jobs:
        # Only show jobs that are available
        if str(job.get("status", "")).lower() != "available":
            continue

        # Check if the job offers are in the selected service
        services = job.get("services", [])
        if not isinstance(services, list):
            continue

        if service not in [s.lower() for s in services]:
            continue

        # Optional filter: location
        if location is not None:
            if str(job.get("location", "")).lower() != location:
                continue

        # Optional filter: pet type
        if pet is not None:
            if str(job.get("pet", "")).lower() != pet:
                continue

        results.append(job)

    return results


def print_jobs(jobs: list[dict]) -> None:
    # Prints the filtered jobs
    if not jobs:
        print("No available jobs match your filters.")
        return

    for j in jobs:
        description = j.get("description")
        desc_part = f"\n  desc: {description}" if description else ""

        services_list = j.get("services", [])
        services_str = ", ".join(services_list) if isinstance(services_list, list) else str(services_list)

        print(
            f"\n- id: {j.get('id')}"
            f"\n  title: {j.get('title')}"
            f"\n  pet: {j.get('pet')}"
            f"\n  location: {j.get('location')}"
            f"\n  services: {services_str}"
            f"{desc_part}"
        )


def choose_from_list(title: str, options: list[str], allow_all: bool = False) -> str | None:
    # Simple menu
    print(f"\n{title}")

    if allow_all:
        print("0) all")

    for i, option in enumerate(options, start=1):
        print(f"{i}) {option}")

    while True:
        choice = input("Choose: ").strip()

        if allow_all and choice == "0":
            return None

        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(options):
                return options[idx - 1]

        print("Invalid choice. Try again.")


def main_menu(jobs: list[dict]) -> None:
    while True:
        service = choose_from_list("Select a service:", SERVICES)
        pet = choose_from_list("Select a pet:", PETS, allow_all=True)
        location = choose_from_list("Select a location:", LOCATIONS, allow_all=True)

        results = filter_jobs(
            jobs,
            service=service,
            location=location,
            pet=pet
        )

        print("\n--- Results ---")
        print_jobs(results)

        again = input("\nSearch again? (y/n): ").strip().lower()
        if again == "y":
            # Clear screen
            os.system("cls" if os.name == "nt" else "clear")
            continue

        print("Goodbye!")
        break


if __name__ == "__main__":
    jobs = load_jobs("jobs.json")
    main_menu(jobs)
