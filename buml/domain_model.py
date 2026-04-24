####################
# STRUCTURAL MODEL #
####################

from besser.BUML.metamodel.structural import (
    Class, Property, Method, Parameter,
    BinaryAssociation, Generalization, DomainModel,
    Enumeration, EnumerationLiteral, Multiplicity,
    StringType, IntegerType, FloatType, BooleanType,
    TimeType, DateType, DateTimeType, TimeDeltaType,
    AnyType, Constraint, AssociationClass, Metadata, MethodImplementationType
)

# Enumerations
EvaluationStatus: Enumeration = Enumeration(
    name="EvaluationStatus",
    literals={
            EnumerationLiteral(name="Done"),
			EnumerationLiteral(name="Archived"),
			EnumerationLiteral(name="Pending"),
			EnumerationLiteral(name="Processing"),
			EnumerationLiteral(name="Custom")
    }
)

ProjectStatus: Enumeration = Enumeration(
    name="ProjectStatus",
    literals={
            EnumerationLiteral(name="Archived"),
			EnumerationLiteral(name="Created"),
			EnumerationLiteral(name="Pending"),
			EnumerationLiteral(name="Ready"),
			EnumerationLiteral(name="Closed")
    }
)

DatasetType: Enumeration = Enumeration(
    name="DatasetType",
    literals={
            EnumerationLiteral(name="Training"),
			EnumerationLiteral(name="Test"),
			EnumerationLiteral(name="Validation")
    }
)

LicensingType: Enumeration = Enumeration(
    name="LicensingType",
    literals={
            EnumerationLiteral(name="Open_Source"),
			EnumerationLiteral(name="Proprietary")
    }
)

# Classes
AssessmentElement = Class(name="AssessmentElement", is_abstract=True)
Element = Class(name="Element")
Measure = Class(name="Measure")
Observation = Class(name="Observation")
Evaluation = Class(name="Evaluation")
Direct = Class(name="Direct")
Derived = Class(name="Derived")
Model = Class(name="Model")
Project = Class(name="Project")
Dataset = Class(name="Dataset")
Datashape = Class(name="Datashape")
Feature = Class(name="Feature")
Configuration = Class(name="Configuration")
ConfParam = Class(name="ConfParam")
Tool = Class(name="Tool")
MetricCategory = Class(name="MetricCategory")
Metric = Class(name="Metric")
LegalRequirement = Class(name="LegalRequirement")

# AssessmentElement class attributes and methods
AssessmentElement_name: Property = Property(name="name", type=StringType)
AssessmentElement_description: Property = Property(name="description", type=StringType)
AssessmentElement.attributes={AssessmentElement_description, AssessmentElement_name}

# Element class attributes and methods

# Measure class attributes and methods
Measure_value: Property = Property(name="value", type=StringType)
Measure_error: Property = Property(name="error", type=StringType)
Measure_uncertainty: Property = Property(name="uncertainty", type=FloatType)
Measure_unit: Property = Property(name="unit", type=StringType)
Measure.attributes={Measure_error, Measure_uncertainty, Measure_unit, Measure_value}

# Observation class attributes and methods
Observation_observer: Property = Property(name="observer", type=StringType)
Observation_whenObserved: Property = Property(name="whenObserved", type=DateTimeType)
Observation.attributes={Observation_observer, Observation_whenObserved}

# Evaluation class attributes and methods
Evaluation_status: Property = Property(name="status", type=EvaluationStatus)
Evaluation.attributes={Evaluation_status}

# Direct class attributes and methods

# Derived class attributes and methods
Derived_expression: Property = Property(name="expression", type=StringType)
Derived.attributes={Derived_expression}

# Model class attributes and methods
Model_pid: Property = Property(name="pid", type=StringType)
Model_data: Property = Property(name="data", type=StringType)
Model_source: Property = Property(name="source", type=StringType)
Model_licensing: Property = Property(name="licensing", type=LicensingType)
Model.attributes={Model_data, Model_licensing, Model_pid, Model_source}

# Project class attributes and methods
Project_name: Property = Property(name="name", type=StringType)
Project_status: Property = Property(name="status", type=ProjectStatus)
Project.attributes={Project_name, Project_status}

# Dataset class attributes and methods
Dataset_source: Property = Property(name="source", type=StringType)
Dataset_version: Property = Property(name="version", type=StringType)
Dataset_licensing: Property = Property(name="licensing", type=LicensingType)
Dataset_dataset_type: Property = Property(name="dataset_type", type=DatasetType)
Dataset.attributes={Dataset_dataset_type, Dataset_licensing, Dataset_source, Dataset_version}

# Datashape class attributes and methods
Datashape_accepted_target_values: Property = Property(name="accepted_target_values", type=StringType)
Datashape.attributes={Datashape_accepted_target_values}

# Feature class attributes and methods
Feature_feature_type: Property = Property(name="feature_type", type=StringType)
Feature_min_value: Property = Property(name="min_value", type=FloatType)
Feature_max_value: Property = Property(name="max_value", type=FloatType)
Feature.attributes={Feature_feature_type, Feature_max_value, Feature_min_value}

# Configuration class attributes and methods

# ConfParam class attributes and methods
ConfParam_param_type: Property = Property(name="param_type", type=StringType)
ConfParam_value: Property = Property(name="value", type=StringType)
ConfParam.attributes={ConfParam_param_type, ConfParam_value}

# Tool class attributes and methods
Tool_source: Property = Property(name="source", type=StringType)
Tool_version: Property = Property(name="version", type=StringType)
Tool_name: Property = Property(name="name", type=StringType)
Tool_licensing: Property = Property(name="licensing", type=LicensingType)
Tool.attributes={Tool_licensing, Tool_name, Tool_source, Tool_version}

# MetricCategory class attributes and methods

# Metric class attributes and methods

# LegalRequirement class attributes and methods
LegalRequirement_legal_ref: Property = Property(name="legal_ref", type=StringType)
LegalRequirement_standard: Property = Property(name="standard", type=StringType)
LegalRequirement_principle: Property = Property(name="principle", type=StringType)
LegalRequirement.attributes={LegalRequirement_legal_ref, LegalRequirement_principle, LegalRequirement_standard}

# Relationships
Measure_Observation: BinaryAssociation = BinaryAssociation(
    name="Measure_Observation",
    ends={
        Property(name="measures", type=Measure, multiplicity=Multiplicity(0, 9999)),
        Property(name="observation", type=Observation, multiplicity=Multiplicity(1, 1))
    }
)
Datashape_Feature: BinaryAssociation = BinaryAssociation(
    name="Datashape_Feature",
    ends={
        Property(name="date", type=Datashape, multiplicity=Multiplicity(1, 1)),
        Property(name="f_date", type=Feature, multiplicity=Multiplicity(0, 9999))
    }
)
MetricCategory_Metric: BinaryAssociation = BinaryAssociation(
    name="MetricCategory_Metric",
    ends={
        Property(name="category", type=MetricCategory, multiplicity=Multiplicity(0, 9999)),
        Property(name="metrics", type=Metric, multiplicity=Multiplicity(0, 9999))
    }
)
Datashape_Feature_1: BinaryAssociation = BinaryAssociation(
    name="Datashape_Feature_1",
    ends={
        Property(name="features", type=Datashape, multiplicity=Multiplicity(1, 1)),
        Property(name="f_features", type=Feature, multiplicity=Multiplicity(0, 9999))
    }
)
Derived_Metric: BinaryAssociation = BinaryAssociation(
    name="Derived_Metric",
    ends={
        Property(name="derivedBy", type=Derived, multiplicity=Multiplicity(0, 9999)),
        Property(name="baseMetric", type=Metric, multiplicity=Multiplicity(1, 9999))
    }
)
Measure_Element: BinaryAssociation = BinaryAssociation(
    name="Measure_Element",
    ends={
        Property(name="measure", type=Measure, multiplicity=Multiplicity(0, 9999)),
        Property(name="measurand", type=Element, multiplicity=Multiplicity(1, 1))
    }
)
Measure_Metric: BinaryAssociation = BinaryAssociation(
    name="Measure_Metric",
    ends={
        Property(name="measures", type=Measure, multiplicity=Multiplicity(0, 9999)),
        Property(name="metric", type=Metric, multiplicity=Multiplicity(1, 1))
    }
)
Project_Evaluation: BinaryAssociation = BinaryAssociation(
    name="Project_Evaluation",
    ends={
        Property(name="project", type=Project, multiplicity=Multiplicity(1, 1)),
        Property(name="eval", type=Evaluation, multiplicity=Multiplicity(0, 9999))
    }
)
Project_Element: BinaryAssociation = BinaryAssociation(
    name="Project_Element",
    ends={
        Property(name="project", type=Project, multiplicity=Multiplicity(0, 1)),
        Property(name="involves", type=Element, multiplicity=Multiplicity(0, 9999))
    }
)
Evaluation_Observation: BinaryAssociation = BinaryAssociation(
    name="Evaluation_Observation",
    ends={
        Property(name="eval", type=Evaluation, multiplicity=Multiplicity(1, 1)),
        Property(name="observations", type=Observation, multiplicity=Multiplicity(0, 9999))
    }
)
evaluates_eval: BinaryAssociation = BinaryAssociation(
    name="evaluates_eval",
    ends={
        Property(name="evalu", type=Evaluation, multiplicity=Multiplicity(0, 9999)),
        Property(name="evaluates", type=Element, multiplicity=Multiplicity(1, 9999))
    }
)
Configuration_Evaluation: BinaryAssociation = BinaryAssociation(
    name="Configuration_Evaluation",
    ends={
        Property(name="config", type=Configuration, multiplicity=Multiplicity(1, 1)),
        Property(name="eval", type=Evaluation, multiplicity=Multiplicity(0, 9999))
    }
)
Model_Dataset: BinaryAssociation = BinaryAssociation(
    name="Model_Dataset",
    ends={
        Property(name="models", type=Model, multiplicity=Multiplicity(0, 9999)),
        Property(name="dataset", type=Dataset, multiplicity=Multiplicity(1, 9999))
    }
)
Evaluation_Element: BinaryAssociation = BinaryAssociation(
    name="Evaluation_Element",
    ends={
        Property(name="eval", type=Evaluation, multiplicity=Multiplicity(0, 9999)),
        Property(name="ref", type=Element, multiplicity=Multiplicity(0, 9999))
    }
)
Datashape_Dataset: BinaryAssociation = BinaryAssociation(
    name="Datashape_Dataset",
    ends={
        Property(name="datashape", type=Datashape, multiplicity=Multiplicity(1, 1)),
        Property(name="dataset_1", type=Dataset, multiplicity=Multiplicity(0, 9999))
    }
)
ConfParam_Configuration: BinaryAssociation = BinaryAssociation(
    name="ConfParam_Configuration",
    ends={
        Property(name="params", type=ConfParam, multiplicity=Multiplicity(0, 9999)),
        Property(name="conf", type=Configuration, multiplicity=Multiplicity(1, 1))
    }
)
Tool_Observation: BinaryAssociation = BinaryAssociation(
    name="Tool_Observation",
    ends={
        Property(name="tool", type=Tool, multiplicity=Multiplicity(1, 1)),
        Property(name="observation_1", type=Observation, multiplicity=Multiplicity(0, 9999))
    }
)
Dataset_Observation: BinaryAssociation = BinaryAssociation(
    name="Dataset_Observation",
    ends={
        Property(name="dataset", type=Dataset, multiplicity=Multiplicity(1, 1)),
        Property(name="observation_2", type=Observation, multiplicity=Multiplicity(0, 9999))
    }
)
LegalRequirement_Project: BinaryAssociation = BinaryAssociation(
    name="LegalRequirement_Project",
    ends={
        Property(name="legal_requirements", type=LegalRequirement, multiplicity=Multiplicity(0, 9999)),
        Property(name="project_1", type=Project, multiplicity=Multiplicity(1, 1))
    }
)

# Generalizations
gen_Observation_AssessmentElement = Generalization(general=AssessmentElement, specific=Observation)
gen_Direct_Metric = Generalization(general=Metric, specific=Direct)
gen_Derived_Metric = Generalization(general=Metric, specific=Derived)
gen_Model_Element = Generalization(general=Element, specific=Model)
gen_MetricCategory_AssessmentElement = Generalization(general=AssessmentElement, specific=MetricCategory)
gen_Metric_AssessmentElement = Generalization(general=AssessmentElement, specific=Metric)
gen_Element_AssessmentElement = Generalization(general=AssessmentElement, specific=Element)
gen_Configuration_AssessmentElement = Generalization(general=AssessmentElement, specific=Configuration)
gen_Dataset_Element = Generalization(general=Element, specific=Dataset)
gen_ConfParam_AssessmentElement = Generalization(general=AssessmentElement, specific=ConfParam)
gen_Feature_Element = Generalization(general=Element, specific=Feature)

# Domain Model
domain_model = DomainModel(
    name="AI_Sandbox",
    types={AssessmentElement, Element, Measure, Observation, Evaluation, Direct, Derived, Model, Project, Dataset, Datashape, Feature, Configuration, ConfParam, Tool, MetricCategory, Metric, LegalRequirement, EvaluationStatus, ProjectStatus, DatasetType, LicensingType},
    associations={Measure_Observation, Datashape_Feature, MetricCategory_Metric, Datashape_Feature_1, Derived_Metric, Measure_Element, Measure_Metric, Project_Evaluation, Project_Element, Evaluation_Observation, evaluates_eval, Configuration_Evaluation, Model_Dataset, Evaluation_Element, Datashape_Dataset, ConfParam_Configuration, Tool_Observation, Dataset_Observation, LegalRequirement_Project},
    generalizations={gen_Observation_AssessmentElement, gen_Direct_Metric, gen_Derived_Metric, gen_Model_Element, gen_MetricCategory_AssessmentElement, gen_Metric_AssessmentElement, gen_Element_AssessmentElement, gen_Configuration_AssessmentElement, gen_Dataset_Element, gen_ConfParam_AssessmentElement, gen_Feature_Element},
    metadata=None
)
