from llm.task_analyzer import analyze_task
from brain.executor import execute_task
from voice.transcriber import transcribe

def main():
    print("==============================")
    print("       SIGISMUND ONLINE")
    print("==============================")

    while True:
        print("\nChoose input:")
        print("1. Text")
        print("2. Voice")
        print("3. Exit")

        choice = input("> ")

        if choice == "1":
            command = input("Command: ")
            draft = analyze_task(command)
            result = execute_task(draft)
            print('\nCommand Completed.')

        elif choice == "2":
            audio_file = input("Audio file path: ")
            command = transcribe(audio_file)
            print(f"\nYou said: {command}")
            draft = analyze_task(command)
            result = execute_task(draft)
            print("\nCommand completed.")

        elif choice == "3":
            print("Sigismund shutting down.")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
