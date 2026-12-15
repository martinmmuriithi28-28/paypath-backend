import cli
import storage


def main():
    tracker = storage.load() 
    cli.run_menu(tracker, storage.save)


if __name__ == "__main__":
    main()