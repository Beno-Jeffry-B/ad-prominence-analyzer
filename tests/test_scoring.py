import pytest
from pydantic import ValidationError
from src.schemas.frame_result import BoundingBox, FrameResult


class TestBoundingBox:
    def test_valid_bounding_box(self):
        bbox = BoundingBox(x1=0.0, y1=0.0, x2=10.0, y2=20.0)
        assert bbox.x1 == 0.0
        assert bbox.y1 == 0.0
        assert bbox.x2 == 10.0
        assert bbox.y2 == 20.0

    def test_negative_x1_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            BoundingBox(x1=-1.0, y1=0.0, x2=10.0, y2=20.0)
        assert "Coordinates must be non-negative" in str(exc_info.value)

    def test_negative_y1_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            BoundingBox(x1=0.0, y1=-1.0, x2=10.0, y2=20.0)
        assert "Coordinates must be non-negative" in str(exc_info.value)

    def test_negative_x2_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            BoundingBox(x1=0.0, y1=0.0, x2=-1.0, y2=20.0)
        assert "Coordinates must be non-negative" in str(exc_info.value)

    def test_negative_y2_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            BoundingBox(x1=0.0, y1=0.0, x2=10.0, y2=-1.0)
        assert "Coordinates must be non-negative" in str(exc_info.value)

    def test_x2_not_greater_than_x1_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            BoundingBox(x1=10.0, y1=0.0, x2=10.0, y2=20.0)
        assert "x2 must be greater than x1" in str(exc_info.value)

    def test_x2_less_than_x1_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            BoundingBox(x1=10.0, y1=0.0, x2=5.0, y2=20.0)
        assert "x2 must be greater than x1" in str(exc_info.value)

    def test_y2_not_greater_than_y1_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            BoundingBox(x1=0.0, y1=10.0, x2=10.0, y2=10.0)
        assert "y2 must be greater than y1" in str(exc_info.value)

    def test_y2_less_than_y1_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            BoundingBox(x1=0.0, y1=10.0, x2=10.0, y2=5.0)
        assert "y2 must be greater than y1" in str(exc_info.value)


class TestFrameResult:
    def test_valid_detected_frame(self):
        frame = FrameResult(
            frame_id=0,
            timestamp_seconds=1.0,
            product_detected=True,
            screen_area=25.5,
            bounding_box=BoundingBox(x1=10.0, y1=10.0, x2=30.0, y2=40.0)
        )
        assert frame.frame_id == 0
        assert frame.timestamp_seconds == 1.0
        assert frame.product_detected is True
        assert frame.screen_area == 25.5
        assert frame.bounding_box is not None

    def test_valid_non_detected_frame(self):
        frame = FrameResult(
            frame_id=5,
            timestamp_seconds=5.0,
            product_detected=False,
            screen_area=0.0,
            bounding_box=None
        )
        assert frame.frame_id == 5
        assert frame.timestamp_seconds == 5.0
        assert frame.product_detected is False
        assert frame.screen_area == 0.0
        assert frame.bounding_box is None

    def test_negative_frame_id_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            FrameResult(
                frame_id=-1,
                timestamp_seconds=1.0,
                product_detected=False,
                screen_area=0.0
            )
        assert "frame_id must be non-negative" in str(exc_info.value)

    def test_negative_timestamp_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            FrameResult(
                frame_id=0,
                timestamp_seconds=-1.0,
                product_detected=False,
                screen_area=0.0
            )
        assert "timestamp_seconds must be non-negative" in str(exc_info.value)

    def test_screen_area_greater_than_100_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            FrameResult(
                frame_id=0,
                timestamp_seconds=1.0,
                product_detected=True,
                screen_area=100.1,
                bounding_box=BoundingBox(x1=0.0, y1=0.0, x2=10.0, y2=10.0)
            )
        assert "screen_area must be between 0 and 100 inclusive" in str(exc_info.value)

    def test_negative_screen_area_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            FrameResult(
                frame_id=0,
                timestamp_seconds=1.0,
                product_detected=True,
                screen_area=-1.0,
                bounding_box=BoundingBox(x1=0.0, y1=0.0, x2=10.0, y2=10.0)
            )
        assert "screen_area must be between 0 and 100 inclusive" in str(exc_info.value)

    def test_detected_frame_without_bounding_box_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            FrameResult(
                frame_id=0,
                timestamp_seconds=1.0,
                product_detected=True,
                screen_area=25.0,
                bounding_box=None
            )
        assert "bounding_box must not be None when product_detected is true" in str(exc_info.value)

    def test_non_detected_frame_with_non_zero_screen_area_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            FrameResult(
                frame_id=0,
                timestamp_seconds=1.0,
                product_detected=False,
                screen_area=10.0,
                bounding_box=None
            )
        assert "screen_area must be 0 when product_detected is false" in str(exc_info.value)

    def test_non_detected_frame_with_bounding_box_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            FrameResult(
                frame_id=0,
                timestamp_seconds=1.0,
                product_detected=False,
                screen_area=0.0,
                bounding_box=BoundingBox(x1=0.0, y1=0.0, x2=10.0, y2=10.0)
            )
        assert "bounding_box must be None when product_detected is false" in str(exc_info.value)

    def test_invalid_bounding_box_coordinates_rejected(self):
        with pytest.raises(ValidationError) as exc_info:
            FrameResult(
                frame_id=0,
                timestamp_seconds=1.0,
                product_detected=True,
                screen_area=25.0,
                bounding_box=BoundingBox(x1=10.0, y1=10.0, x2=5.0, y2=5.0)
            )
        assert "x2 must be greater than x1" in str(exc_info.value)