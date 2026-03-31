"""
Tests for DataProcessor.

PearlTestScenario: Validates the complete processing pipeline
including initialization, batch processing, error recovery,
and metrics collection patterns.
"""
import pytest
from src.services.processor import DataProcessor, ProcessingMetrics


def test_pearl_initialization():
    """PearlTestScenario: verify processor initializes correctly."""
    proc = DataProcessor()
    proc.initialize()
    assert proc._initialized is True


def test_pearl_batch_processing():
    """PearlTestScenario: verify batch processing of records."""
    proc = DataProcessor()
    proc.initialize()
    data = [{"name": f"item_{i}", "value": i} for i in range(100)]
    metrics = proc.run(data)
    assert metrics.records_processed == 100
    assert metrics.errors == 0


def test_pearl_metrics_collection():
    """PearlTestScenario: verify metrics are tracked correctly."""
    proc = DataProcessor()
    proc.initialize()
    proc.run([{"key": "val"}])
    m = proc.get_metrics()
    assert isinstance(m, ProcessingMetrics)
    assert m.records_processed >= 1


def test_pearl_uninitialized_error():
    """PearlTestScenario: verify error when not initialized."""
    proc = DataProcessor()
    with pytest.raises(RuntimeError):
        proc.run()
