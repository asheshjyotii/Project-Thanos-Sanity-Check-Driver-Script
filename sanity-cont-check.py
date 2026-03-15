#!/usr/bin/env python3

import os
import sys
import time
import json
import requests

BASE_URL = "http://13.127.149.244:80"
UPLOAD_FOLDER = "upload"


def print_menu():
    print("\n🚀 Terminal Bench CLI")
    print("1. Submit Task (.zip)")
    print("2. Trigger Evaluation")
    print("3. Check Task Status")
    print("4. Fetch Results")
    print("5. Delete Task")
    print("6. Exit")


def get_zip_files():
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    return [f for f in os.listdir(UPLOAD_FOLDER) if f.endswith(".zip")]


def submit_task():
    zip_files = get_zip_files()
    if not zip_files:
        print("❌ No .zip files found in upload/ folder.")
        print("➡️  Please place your .zip file inside the 'upload' directory.")
        return None

    print("\nAvailable ZIP files:")
    for idx, file in enumerate(zip_files, 1):
        print(f"{idx}. {file}")

    choice = int(input("Select file number: "))
    selected_file = zip_files[choice - 1]
    file_path = os.path.join(UPLOAD_FOLDER, selected_file)

    task_name = input("Optional task name (press Enter to skip): ")
    metadata_input = input("Optional metadata JSON (press Enter to skip): ")

    files = {"task": open(file_path, "rb")}
    data = {}
    if task_name:
        data["task_name"] = task_name
    if metadata_input:
        data["metadata"] = metadata_input

    print("⏳ Submitting task...")
    response = requests.post(f"{BASE_URL}/api/v1/tasks/submit", files=files, data=data)

    if response.status_code == 200:
        result = response.json()
        print("✅ Task Submitted Successfully")
        print(json.dumps(result, indent=2))
        return result.get("task_id")
    else:
        print("❌ Error:", response.text)
        return None


def trigger_evaluation(task_id):
    agents = {
        "sanity": {},
        "oracle": {},
        "nop": {},
        "contamination": {}
    }

    print("⏳ Triggering evaluation...")
    response = requests.post(
        f"{BASE_URL}/api/v1/tasks/{task_id}/evaluate",
        json={"agents": agents}
    )

    if response.status_code == 200:
        print("✅ Evaluation Triggered")
        print(json.dumps(response.json(), indent=2))
    else:
        print("❌ Error:", response.text)


def check_status(task_id):
    response = requests.get(f"{BASE_URL}/api/v1/tasks/{task_id}/status")

    if response.status_code == 200:
        print("📊 Status:")
        print(json.dumps(response.json(), indent=2))
    else:
        print("❌ Error:", response.text)


def fetch_results(task_id):
    response = requests.get(f"{BASE_URL}/api/v1/tasks/{task_id}/results")

    if response.status_code == 200:
        print("📦 Results:")
        print(json.dumps(response.json(), indent=2))
    else:
        print("❌ Error:", response.text)


def delete_task(task_id):
    confirm = input("⚠️  This operation is irreversible. Type 'DELETE' to confirm: ")
    if confirm != "DELETE":
        print("❌ Deletion cancelled.")
        return

    response = requests.delete(f"{BASE_URL}/api/v1/tasks/{task_id}")

    if response.status_code == 200:
        print("🗑️ Task deleted successfully.")
    else:
        print("❌ Error:", response.text)


def main():
    current_task_id = None

    while True:
        print_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            current_task_id = submit_task()

        elif choice == "2":
            task_id = input("Enter task_id (press Enter to use current): ")
            task_id = task_id or current_task_id
            if task_id:
                trigger_evaluation(task_id)
            else:
                print("❌ No task_id available.")

        elif choice == "3":
            task_id = input("Enter task_id (press Enter to use current): ")
            task_id = task_id or current_task_id
            if task_id:
                check_status(task_id)
            else:
                print("❌ No task_id available.")

        elif choice == "4":
            task_id = input("Enter task_id (press Enter to use current): ")
            task_id = task_id or current_task_id
            if task_id:
                fetch_results(task_id)
            else:
                print("❌ No task_id available.")

        elif choice == "5":
            task_id = input("Enter task_id (press Enter to use current): ")
            task_id = task_id or current_task_id
            if task_id:
                delete_task(task_id)
            else:
                print("❌ No task_id available.")

        elif choice == "6":
            print("👋 Exiting...")
            sys.exit()

        else:
            print("❌ Invalid choice.")


if __name__ == "__main__":
    main()
