"""
BoundaryApp main entry point.

Initializes the DataProcessor service and starts the processing loop.
"""
from src.services.processor import DataProcessor


def main():
    """Start BoundaryApp."""
    processor = DataProcessor(config_path="config/app.yaml")
    processor.initialize()
    processor.run()
    print("BoundaryApp completed.")


if __name__ == "__main__":
    main()
