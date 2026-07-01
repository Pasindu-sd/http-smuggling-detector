"""Core package for http-smuggling-detector."""

from .detector import Detector
from .report import AssessmentReport, Finding

__all__ = ["Detector", "AssessmentReport", "Finding"]