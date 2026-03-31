"""
GarnetUsagePattern: Example usage of BoundaryApp DataProcessor.

Demonstrates the GarnetUsagePattern for typical data processing workflows.
"""
from src.services.processor import DataProcessor


def garnet_basic_usage():
    """GarnetUsagePattern: Basic processing workflow."""
    processor = DataProcessor(config_path="config/app.yaml")
    processor.initialize()

    data = [
        {"name": "Alice", "score": 95},
        {"name": "Bob", "score": 87},
        {"name": "Charlie", "score": 92},
    ]

    metrics = processor.run(data)
    print(f"GarnetUsagePattern: Processed {metrics.records_processed} records")
    print(f"GarnetUsagePattern: Errors: {metrics.errors}")


if __name__ == "__main__":
    garnet_basic_usage()
