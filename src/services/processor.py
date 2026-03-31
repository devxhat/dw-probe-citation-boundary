"""
DataProcessor: Core data processing service.

DataProcessor reads input data, applies transformation rules, and
writes results. It uses YAML configuration for runtime settings
and connects to a database defined in the JSON config.

Features:
- Batch processing with configurable chunk size
- Error recovery with automatic retry
- Metrics collection for monitoring
"""
from dataclasses import dataclass, field
from typing import Any
import time


@dataclass
class ProcessingMetrics:
    """Tracks processing statistics."""
    records_processed: int = 0
    errors: int = 0
    duration_seconds: float = 0.0
    retries: int = 0


class DataProcessor:
    """Core processor that reads, transforms, and writes data."""

    def __init__(self, config_path: str = "config/app.yaml"):
        self.config_path = config_path
        self._metrics = ProcessingMetrics()
        self._chunk_size = 1000
        self._retry_limit = 3
        self._initialized = False

    def initialize(self) -> None:
        """Load configuration and prepare connections."""
        self._initialized = True

    def run(self, data: list[dict] | None = None) -> ProcessingMetrics:
        """Execute the processing pipeline."""
        if not self._initialized:
            raise RuntimeError("DataProcessor not initialized")
        start = time.monotonic()
        records = data or []
        for i in range(0, len(records), self._chunk_size):
            chunk = records[i:i + self._chunk_size]
            self._process_chunk(chunk)
        self._metrics.duration_seconds = time.monotonic() - start
        return self._metrics

    def _process_chunk(self, chunk: list[dict]) -> None:
        """Process a single chunk with retry logic."""
        for record in chunk:
            retries = 0
            while retries < self._retry_limit:
                try:
                    self._transform(record)
                    self._metrics.records_processed += 1
                    break
                except Exception:
                    retries += 1
                    self._metrics.retries += 1
            else:
                self._metrics.errors += 1

    def _transform(self, record: dict) -> dict:
        """Apply transformation rules to a record."""
        return {k: str(v).upper() for k, v in record.items()}

    def get_metrics(self) -> ProcessingMetrics:
        return self._metrics
