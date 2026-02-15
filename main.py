import sys
import logging
from vision import extract_event_from_image
from calendar_service import create_calendar_event

logging.basicConfig(
    filename="logs/agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def main():
    try:
        image_path = sys.argv[1]

        logging.info(f"Processing image: {image_path}")

        event_data = extract_event_from_image(image_path)

        logging.info(f"Extracted event: {event_data}")

        create_calendar_event(event_data)

        logging.info("Event created successfully!")

    except Exception as e:
        logging.error(f"Error occurred: {str(e)}")


if __name__ == "__main__":
    main()
