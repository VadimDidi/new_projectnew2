from datetime import datetime, date, time
from typing import Any, List, Optional, Union, Set
from enum import Enum
from pydantic import BaseModel, field_validator

from abc import ABC, abstractmethod

############################################
# Enumerations are defined here
############################################

class LicensingType(Enum):
    Proprietary = "Proprietary"
    Open_Source = "Open_Source"

class DatasetType(Enum):
    Validation = "Validation"
    Training = "Training"
    Test = "Test"

class ProjectStatus(Enum):
    Ready = "Ready"
    Closed = "Closed"
    Pending = "Pending"
    Created = "Created"
    Archived = "Archived"

class EvaluationStatus(Enum):
    Pending = "Pending"
    Done = "Done"
    Processing = "Processing"
    Custom = "Custom"
    Archived = "Archived"

############################################
# Classes are defined here
############################################
class LegalRequirementCreate(BaseModel):
    principle: str
    standard: str
    legal_ref: str
    project_1: int  # N:1 Relationship (mandatory)


class ToolCreate(BaseModel):
    version: str
    licensing: LicensingType
    source: str
    name: str
    observation_1: Optional[List[int]] = None  # 1:N Relationship


class DatashapeCreate(BaseModel):
    accepted_target_values: str
    f_date: Optional[List[int]] = None  # 1:N Relationship
    dataset_1: Optional[List[int]] = None  # 1:N Relationship
    f_features: Optional[List[int]] = None  # 1:N Relationship


class ProjectCreate(BaseModel):
    status: ProjectStatus
    name: str
    involves: Optional[List[int]] = None  # 1:N Relationship
    eval: Optional[List[int]] = None  # 1:N Relationship
    legal_requirements: Optional[List[int]] = None  # 1:N Relationship


class EvaluationCreate(BaseModel):
    status: EvaluationStatus
    observations: Optional[List[int]] = None  # 1:N Relationship
    ref: Optional[List[int]] = None  # N:M Relationship (optional)
    config: int  # N:1 Relationship (mandatory)
    project: int  # N:1 Relationship (mandatory)
    evaluates: List[int]  # N:M Relationship


class MeasureCreate(BaseModel):
    unit: str
    error: str
    value: str
    uncertainty: float
    observation: int  # N:1 Relationship (mandatory)
    metric: int  # N:1 Relationship (mandatory)
    measurand: int  # N:1 Relationship (mandatory)


class AssessmentElementCreate(ABC, BaseModel):
    name: str
    description: str


class ElementCreate(AssessmentElementCreate):
    evalu: Optional[List[int]] = None  # N:M Relationship (optional)
    project: Optional[int] = None  # N:1 Relationship (optional)
    eval: Optional[List[int]] = None  # N:M Relationship (optional)
    measure: Optional[List[int]] = None  # 1:N Relationship


class DatasetCreate(ElementCreate):
    dataset_type: DatasetType
    licensing: LicensingType
    source: str
    version: str
    models: Optional[List[int]] = None  # N:M Relationship (optional)
    observation_2: Optional[List[int]] = None  # 1:N Relationship
    datashape: int  # N:1 Relationship (mandatory)


class FeatureCreate(ElementCreate):
    max_value: float
    min_value: float
    feature_type: str
    date: int  # N:1 Relationship (mandatory)
    features: int  # N:1 Relationship (mandatory)


class ModelCreate(ElementCreate):
    licensing: LicensingType
    pid: str
    source: str
    data: str
    dataset: List[int]  # N:M Relationship


class MetricCategoryCreate(AssessmentElementCreate):
    metrics: Optional[List[int]] = None  # N:M Relationship (optional)


class ConfigurationCreate(AssessmentElementCreate):
    params: Optional[List[int]] = None  # 1:N Relationship
    eval: Optional[List[int]] = None  # 1:N Relationship


class MetricCreate(AssessmentElementCreate):
    category: Optional[List[int]] = None  # N:M Relationship (optional)
    measures: Optional[List[int]] = None  # 1:N Relationship
    derivedBy: Optional[List[int]] = None  # N:M Relationship (optional)


class DerivedCreate(MetricCreate):
    expression: str
    baseMetric: List[int]  # N:M Relationship


class DirectCreate(MetricCreate):
    pass


class ConfParamCreate(AssessmentElementCreate):
    param_type: str
    value: str
    conf: int  # N:1 Relationship (mandatory)


class ObservationCreate(AssessmentElementCreate):
    observer: str
    whenObserved: datetime
    tool: int  # N:1 Relationship (mandatory)
    eval: int  # N:1 Relationship (mandatory)
    dataset: int  # N:1 Relationship (mandatory)
    measures: Optional[List[int]] = None  # 1:N Relationship


