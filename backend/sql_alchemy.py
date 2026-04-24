import enum
from typing import List as List_, Optional as Optional_
from sqlalchemy import (
    create_engine, Column as Column_, ForeignKey as ForeignKey_, Table as Table_, 
    Text as Text_, Boolean as Boolean_, String as String_, Date as Date_, 
    Time as Time_, DateTime as DateTime_, Float as Float_, Integer as Integer_, Enum
)
from sqlalchemy.ext.declarative import AbstractConcreteBase
from sqlalchemy.orm import (
    column_property, DeclarativeBase, Mapped as Mapped_, mapped_column, relationship
)
from datetime import datetime as dt_datetime, time as dt_time, date as dt_date

class Base(DeclarativeBase):
    pass

# Definitions of Enumerations
class LicensingType(enum.Enum):
    Proprietary = "Proprietary"
    Open_Source = "Open_Source"

class DatasetType(enum.Enum):
    Validation = "Validation"
    Training = "Training"
    Test = "Test"

class ProjectStatus(enum.Enum):
    Ready = "Ready"
    Closed = "Closed"
    Pending = "Pending"
    Created = "Created"
    Archived = "Archived"

class EvaluationStatus(enum.Enum):
    Pending = "Pending"
    Done = "Done"
    Processing = "Processing"
    Custom = "Custom"
    Archived = "Archived"


# Tables definition for many-to-many relationships
evaluation_element = Table_(
    "evaluation_element",
    Base.metadata,
    Column_("ref", ForeignKey_("element.id"), primary_key=True),
    Column_("eval", ForeignKey_("evaluation.id"), primary_key=True),
)
derived_metric = Table_(
    "derived_metric",
    Base.metadata,
    Column_("baseMetric", ForeignKey_("metric.id"), primary_key=True),
    Column_("derivedBy", ForeignKey_("derived.id"), primary_key=True),
)
model_dataset = Table_(
    "model_dataset",
    Base.metadata,
    Column_("dataset", ForeignKey_("dataset.id"), primary_key=True),
    Column_("models", ForeignKey_("model.id"), primary_key=True),
)
evaluates_eval = Table_(
    "evaluates_eval",
    Base.metadata,
    Column_("evaluates", ForeignKey_("element.id"), primary_key=True),
    Column_("evalu", ForeignKey_("evaluation.id"), primary_key=True),
)
metriccategory_metric = Table_(
    "metriccategory_metric",
    Base.metadata,
    Column_("metrics", ForeignKey_("metric.id"), primary_key=True),
    Column_("category", ForeignKey_("metriccategory.id"), primary_key=True),
)

# Tables definition
class LegalRequirement(Base):
    __tablename__ = "legalrequirement"
    id: Mapped_[int] = mapped_column(primary_key=True)
    legal_ref: Mapped_[str] = mapped_column(String_(100))
    standard: Mapped_[str] = mapped_column(String_(100))
    principle: Mapped_[str] = mapped_column(String_(100))
    project_1_id: Mapped_[int] = mapped_column(ForeignKey_("project.id"))

class Tool(Base):
    __tablename__ = "tool"
    id: Mapped_[int] = mapped_column(primary_key=True)
    source: Mapped_[str] = mapped_column(String_(100))
    version: Mapped_[str] = mapped_column(String_(100))
    name: Mapped_[str] = mapped_column(String_(100))
    licensing: Mapped_[LicensingType] = mapped_column(Enum(LicensingType))

class Datashape(Base):
    __tablename__ = "datashape"
    id: Mapped_[int] = mapped_column(primary_key=True)
    accepted_target_values: Mapped_[str] = mapped_column(String_(100))

class Project(Base):
    __tablename__ = "project"
    id: Mapped_[int] = mapped_column(primary_key=True)
    name: Mapped_[str] = mapped_column(String_(100))
    status: Mapped_[ProjectStatus] = mapped_column(Enum(ProjectStatus))

class Evaluation(Base):
    __tablename__ = "evaluation"
    id: Mapped_[int] = mapped_column(primary_key=True)
    status: Mapped_[EvaluationStatus] = mapped_column(Enum(EvaluationStatus))
    project_id: Mapped_[int] = mapped_column(ForeignKey_("project.id"))
    config_id: Mapped_[int] = mapped_column(ForeignKey_("configuration.id"))

class Measure(Base):
    __tablename__ = "measure"
    id: Mapped_[int] = mapped_column(primary_key=True)
    value: Mapped_[str] = mapped_column(String_(100))
    error: Mapped_[str] = mapped_column(String_(100))
    uncertainty: Mapped_[float] = mapped_column(Float_)
    unit: Mapped_[str] = mapped_column(String_(100))
    observation_id: Mapped_[int] = mapped_column(ForeignKey_("observation.id"))
    metric_id: Mapped_[int] = mapped_column(ForeignKey_("metric.id"))
    measurand_id: Mapped_[int] = mapped_column(ForeignKey_("element.id"))

class AssessmentElement(AbstractConcreteBase, Base):
    strict_attrs = True
    id: Mapped_[int] = mapped_column(primary_key=True)
    name: Mapped_[str] = mapped_column(String_(100))
    description: Mapped_[str] = mapped_column(String_(100))

class Element(AssessmentElement):
    __tablename__ = "element"
    id: Mapped_[int] = mapped_column(primary_key=True)
    project_id: Mapped_[int] = mapped_column(ForeignKey_("project.id"), nullable=True)
    type_spec: Mapped_[str] = mapped_column(String_(50))
    __mapper_args__ = {
        "polymorphic_identity": "element",
        "polymorphic_on": "type_spec",
    }

class Dataset(Element):
    __tablename__ = "dataset"
    id: Mapped_[int] = mapped_column(ForeignKey_("element.id"), primary_key=True)
    source: Mapped_[str] = mapped_column(String_(100))
    version: Mapped_[str] = mapped_column(String_(100))
    licensing: Mapped_[LicensingType] = mapped_column(Enum(LicensingType))
    dataset_type: Mapped_[DatasetType] = mapped_column(Enum(DatasetType))
    datashape_id: Mapped_[int] = mapped_column(ForeignKey_("datashape.id"))
    __mapper_args__ = {
        "polymorphic_identity": "dataset",
    }

class Feature(Element):
    __tablename__ = "feature"
    id: Mapped_[int] = mapped_column(ForeignKey_("element.id"), primary_key=True)
    feature_type: Mapped_[str] = mapped_column(String_(100))
    min_value: Mapped_[float] = mapped_column(Float_)
    max_value: Mapped_[float] = mapped_column(Float_)
    features_id: Mapped_[int] = mapped_column(ForeignKey_("datashape.id"))
    date_id: Mapped_[int] = mapped_column(ForeignKey_("datashape.id"))
    __mapper_args__ = {
        "polymorphic_identity": "feature",
    }

class Model(Element):
    __tablename__ = "model"
    id: Mapped_[int] = mapped_column(ForeignKey_("element.id"), primary_key=True)
    pid: Mapped_[str] = mapped_column(String_(100))
    data: Mapped_[str] = mapped_column(String_(100))
    source: Mapped_[str] = mapped_column(String_(100))
    licensing: Mapped_[LicensingType] = mapped_column(Enum(LicensingType))
    __mapper_args__ = {
        "polymorphic_identity": "model",
    }

class MetricCategory(AssessmentElement):
    __tablename__ = "metriccategory"
    id: Mapped_[int] = mapped_column(primary_key=True)
    __mapper_args__ = {
        "polymorphic_identity": "metriccategory",
        "concrete": True,
    }

class Configuration(AssessmentElement):
    __tablename__ = "configuration"
    id: Mapped_[int] = mapped_column(primary_key=True)
    __mapper_args__ = {
        "polymorphic_identity": "configuration",
        "concrete": True,
    }

class Metric(AssessmentElement):
    __tablename__ = "metric"
    id: Mapped_[int] = mapped_column(primary_key=True)
    type_spec: Mapped_[str] = mapped_column(String_(50))
    __mapper_args__ = {
        "polymorphic_identity": "metric",
        "polymorphic_on": "type_spec",
    }

class Derived(Metric):
    __tablename__ = "derived"
    id: Mapped_[int] = mapped_column(ForeignKey_("metric.id"), primary_key=True)
    expression: Mapped_[str] = mapped_column(String_(100))
    __mapper_args__ = {
        "polymorphic_identity": "derived",
    }

class Direct(Metric):
    __tablename__ = "direct"
    id: Mapped_[int] = mapped_column(ForeignKey_("metric.id"), primary_key=True)
    __mapper_args__ = {
        "polymorphic_identity": "direct",
    }

class ConfParam(AssessmentElement):
    __tablename__ = "confparam"
    id: Mapped_[int] = mapped_column(primary_key=True)
    param_type: Mapped_[str] = mapped_column(String_(100))
    value: Mapped_[str] = mapped_column(String_(100))
    conf_id: Mapped_[int] = mapped_column(ForeignKey_("configuration.id"))
    __mapper_args__ = {
        "polymorphic_identity": "confparam",
        "concrete": True,
    }

class Observation(AssessmentElement):
    __tablename__ = "observation"
    id: Mapped_[int] = mapped_column(primary_key=True)
    observer: Mapped_[str] = mapped_column(String_(100))
    whenObserved: Mapped_[dt_datetime] = mapped_column(DateTime_)
    dataset_id: Mapped_[int] = mapped_column(ForeignKey_("dataset.id"))
    eval_id: Mapped_[int] = mapped_column(ForeignKey_("evaluation.id"))
    tool_id: Mapped_[int] = mapped_column(ForeignKey_("tool.id"))
    __mapper_args__ = {
        "polymorphic_identity": "observation",
        "concrete": True,
    }


#--- Relationships of the legalrequirement table
LegalRequirement.project_1: Mapped_["Project"] = relationship("Project", back_populates="legal_requirements", foreign_keys=[LegalRequirement.project_1_id])

#--- Relationships of the tool table
Tool.observation_1: Mapped_[List_["Observation"]] = relationship("Observation", back_populates="tool", foreign_keys=[Observation.tool_id])

#--- Relationships of the datashape table
Datashape.dataset_1: Mapped_[List_["Dataset"]] = relationship("Dataset", back_populates="datashape", foreign_keys=[Dataset.datashape_id])
Datashape.f_features: Mapped_[List_["Feature"]] = relationship("Feature", back_populates="features", foreign_keys=[Feature.features_id])
Datashape.f_date: Mapped_[List_["Feature"]] = relationship("Feature", back_populates="date", foreign_keys=[Feature.date_id])

#--- Relationships of the project table
Project.eval: Mapped_[List_["Evaluation"]] = relationship("Evaluation", back_populates="project", foreign_keys=[Evaluation.project_id])
Project.involves: Mapped_[List_["Element"]] = relationship("Element", back_populates="project", foreign_keys=[Element.project_id])
Project.legal_requirements: Mapped_[List_["LegalRequirement"]] = relationship("LegalRequirement", back_populates="project_1", foreign_keys=[LegalRequirement.project_1_id])

#--- Relationships of the evaluation table
Evaluation.evaluates: Mapped_[List_["Element"]] = relationship("Element", secondary=evaluates_eval, back_populates="evalu")
Evaluation.observations: Mapped_[List_["Observation"]] = relationship("Observation", back_populates="eval", foreign_keys=[Observation.eval_id])
Evaluation.project: Mapped_["Project"] = relationship("Project", back_populates="eval", foreign_keys=[Evaluation.project_id])
Evaluation.config: Mapped_["Configuration"] = relationship("Configuration", back_populates="eval", foreign_keys=[Evaluation.config_id])
Evaluation.ref: Mapped_[List_["Element"]] = relationship("Element", secondary=evaluation_element, back_populates="eval")

#--- Relationships of the measure table
Measure.observation: Mapped_["Observation"] = relationship("Observation", back_populates="measures", foreign_keys=[Measure.observation_id])
Measure.metric: Mapped_["Metric"] = relationship("Metric", back_populates="measures", foreign_keys=[Measure.metric_id])
Measure.measurand: Mapped_["Element"] = relationship("Element", back_populates="measure", foreign_keys=[Measure.measurand_id])

#--- Relationships of the element table
Element.evalu: Mapped_[List_["Evaluation"]] = relationship("Evaluation", secondary=evaluates_eval, back_populates="evaluates")
Element.project: Mapped_["Project"] = relationship("Project", back_populates="involves", foreign_keys=[Element.project_id])
Element.eval: Mapped_[List_["Evaluation"]] = relationship("Evaluation", secondary=evaluation_element, back_populates="ref")
Element.measure: Mapped_[List_["Measure"]] = relationship("Measure", back_populates="measurand", foreign_keys=[Measure.measurand_id])

#--- Relationships of the dataset table
Dataset.observation_2: Mapped_[List_["Observation"]] = relationship("Observation", back_populates="dataset", foreign_keys=[Observation.dataset_id])
Dataset.models: Mapped_[List_["Model"]] = relationship("Model", secondary=model_dataset, back_populates="dataset")
Dataset.datashape: Mapped_["Datashape"] = relationship("Datashape", back_populates="dataset_1", foreign_keys=[Dataset.datashape_id])

#--- Relationships of the feature table
Feature.features: Mapped_["Datashape"] = relationship("Datashape", back_populates="f_features", foreign_keys=[Feature.features_id])
Feature.date: Mapped_["Datashape"] = relationship("Datashape", back_populates="f_date", foreign_keys=[Feature.date_id])

#--- Relationships of the model table
Model.dataset: Mapped_[List_["Dataset"]] = relationship("Dataset", secondary=model_dataset, back_populates="models")

#--- Relationships of the metriccategory table
MetricCategory.metrics: Mapped_[List_["Metric"]] = relationship("Metric", secondary=metriccategory_metric, back_populates="category")

#--- Relationships of the configuration table
Configuration.params: Mapped_[List_["ConfParam"]] = relationship("ConfParam", back_populates="conf", foreign_keys=[ConfParam.conf_id])
Configuration.eval: Mapped_[List_["Evaluation"]] = relationship("Evaluation", back_populates="config", foreign_keys=[Evaluation.config_id])

#--- Relationships of the metric table
Metric.category: Mapped_[List_["MetricCategory"]] = relationship("MetricCategory", secondary=metriccategory_metric, back_populates="metrics")
Metric.measures: Mapped_[List_["Measure"]] = relationship("Measure", back_populates="metric", foreign_keys=[Measure.metric_id])
Metric.derivedBy: Mapped_[List_["Derived"]] = relationship("Derived", secondary=derived_metric, back_populates="baseMetric")

#--- Relationships of the derived table
Derived.baseMetric: Mapped_[List_["Metric"]] = relationship("Metric", secondary=derived_metric, back_populates="derivedBy")

#--- Relationships of the confparam table
ConfParam.conf: Mapped_["Configuration"] = relationship("Configuration", back_populates="params", foreign_keys=[ConfParam.conf_id])

#--- Relationships of the observation table
Observation.dataset: Mapped_["Dataset"] = relationship("Dataset", back_populates="observation_2", foreign_keys=[Observation.dataset_id])
Observation.eval: Mapped_["Evaluation"] = relationship("Evaluation", back_populates="observations", foreign_keys=[Observation.eval_id])
Observation.tool: Mapped_["Tool"] = relationship("Tool", back_populates="observation_1", foreign_keys=[Observation.tool_id])
Observation.measures: Mapped_[List_["Measure"]] = relationship("Measure", back_populates="observation", foreign_keys=[Measure.observation_id])

# Database connection
DATABASE_URL = "sqlite:///AI_Sandbox.db"  # SQLite connection
engine = create_engine(DATABASE_URL, echo=True)

# Create tables in the database
Base.metadata.create_all(engine, checkfirst=True)