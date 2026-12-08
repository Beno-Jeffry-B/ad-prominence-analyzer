from typing import Optional
from pydantic import BaseModel, field_validator, model_validator


class BoundingBox(BaseModel):
    x1: float
    y1: float
    x2: float
    y2: float

    @field_validator("x1", "y1", "x2", "y2")
    @classmethod
    def coordinates_non_negative(cls, v: float) -> float:
        if v < 0:
            raise ValueError("Coordinates must be non-negative")
        return v

    @model_validator(mode="after")
    def validate_coordinates(self) -> "BoundingBox":
        if self.x2 <= self.x1:
            raise ValueError("x2 must be greater than x1")
        if self.y2 <= self.y1:
            raise ValueError("y2 must be greater than y1")
        return self


class FrameResult(BaseModel):
    frame_id: int
    timestamp_seconds: float
    product_detected: bool
    screen_area: float
    bounding_box: Optional[BoundingBox] = None

    @field_validator("frame_id")
    @classmethod
    def frame_id_non_negative(cls, v: int) -> int:
        if v < 0:
            raise ValueError("frame_id must be non-negative")
        return v

    @field_validator("timestamp_seconds")
    @classmethod
    def timestamp_non_negative(cls, v: float) -> float:
        if v < 0:
            raise ValueError("timestamp_seconds must be non-negative")
        return v

    @field_validator("screen_area")
    @classmethod
    def screen_area_range(cls, v: float) -> float:
        if v < 0 or v > 100:
            raise ValueError("screen_area must be between 0 and 100 inclusive")
        return v

    @model_validator(mode="after")
    def validate_detection_consistency(self) -> "FrameResult":
        if not self.product_detected:
            if self.screen_area != 0:
                raise ValueError("screen_area must be 0 when product_detected is false")
            if self.bounding_box is not None:
                raise ValueError("bounding_box must be None when product_detected is false")
        else:
            if self.bounding_box is None:
                raise ValueError("bounding_box must not be None when product_detected is true")
        return self