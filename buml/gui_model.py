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


###############
#  GUI MODEL  #
###############

from besser.BUML.metamodel.gui import (
    GUIModel, Module, Screen,
    ViewComponent, ViewContainer,
    Button, ButtonType, ButtonActionType,
    Text, Image, Link, InputField, InputFieldType,
    Form, Menu, MenuItem, DataList,
    DataSource, DataSourceElement, EmbeddedContent,
    Styling, Size, Position, Color, Layout, LayoutType,
    UnitSize, PositionType, Alignment
)
from besser.BUML.metamodel.gui.dashboard import (
    LineChart, BarChart, PieChart, RadarChart, RadialBarChart, Table, AgentComponent,
    Column, FieldColumn, LookupColumn, ExpressionColumn, MetricCard, Series
)
from besser.BUML.metamodel.gui.events_actions import (
    Event, EventType, Transition, Create, Read, Update, Delete, Parameter
)
from besser.BUML.metamodel.gui.binding import DataBinding

# Module: GUI_Module

# Screen: wrapper
wrapper = Screen(name="wrapper", description="MetricCategory", view_elements=set(), is_main_page=True, route_path="/metriccategory", screen_size="Medium")
wrapper.component_id = "page-metriccategory-0"
in4ou = Text(
    name="in4ou",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="in4ou",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "in4ou"}
)
i6dgp = Link(
    name="i6dgp",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i6dgp",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "i6dgp"}
)
iube7 = Link(
    name="iube7",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iube7",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "iube7"}
)
iof9p = Link(
    name="iof9p",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iof9p",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "iof9p"}
)
icexl = Link(
    name="icexl",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="icexl",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "icexl"}
)
icfhm = Link(
    name="icfhm",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="icfhm",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "icfhm"}
)
iwy29 = Link(
    name="iwy29",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iwy29",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "iwy29"}
)
isfyx = Link(
    name="isfyx",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="isfyx",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "isfyx"}
)
isx9h = Link(
    name="isx9h",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="isx9h",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "isx9h"}
)
ioiq7 = Link(
    name="ioiq7",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ioiq7",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "ioiq7"}
)
iu0la = Link(
    name="iu0la",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iu0la",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "iu0la"}
)
i18b7 = Link(
    name="i18b7",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i18b7",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "i18b7"}
)
ijx9p = Link(
    name="ijx9p",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ijx9p",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "ijx9p"}
)
i3px1 = Link(
    name="i3px1",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i3px1",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "i3px1"}
)
iss4h = Link(
    name="iss4h",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iss4h",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "iss4h"}
)
i945k = Link(
    name="i945k",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i945k",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "i945k"}
)
it5or = Link(
    name="it5or",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="it5or",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "it5or"}
)
i4any = Link(
    name="i4any",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i4any",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "i4any"}
)
i6g89o = Link(
    name="i6g89o",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i6g89o",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "i6g89o"}
)
inxoo = ViewContainer(
    name="inxoo",
    description=" component",
    view_elements={i6dgp, iube7, iof9p, icexl, icfhm, iwy29, isfyx, isx9h, ioiq7, iu0la, i18b7, ijx9p, i3px1, iss4h, i945k, it5or, i4any, i6g89o},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="inxoo",
    display_order=1,
    custom_attributes={"id": "inxoo"}
)
inxoo_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
inxoo.layout = inxoo_layout
iiae5d = Text(
    name="iiae5d",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="iiae5d",
    display_order=2,
    custom_attributes={"id": "iiae5d"}
)
i3eic = ViewContainer(
    name="i3eic",
    description="nav container",
    view_elements={in4ou, inxoo, iiae5d},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="i3eic",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "i3eic"}
)
i3eic_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
i3eic.layout = i3eic_layout
iirrji = Text(
    name="iirrji",
    content="MetricCategory",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="iirrji",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "iirrji"}
)
iq1w7n = Text(
    name="iq1w7n",
    content="Manage MetricCategory data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="iq1w7n",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "iq1w7n"}
)
table_metriccategory_0_col_0 = FieldColumn(label="Name", field=MetricCategory_name)
table_metriccategory_0_col_1 = FieldColumn(label="Description", field=MetricCategory_description)
table_metriccategory_0_col_2_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "metrics")
table_metriccategory_0_col_2 = LookupColumn(label="Metrics", path=table_metriccategory_0_col_2_path, field=Metric_name)
table_metriccategory_0 = Table(
    name="table_metriccategory_0",
    title="MetricCategory List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_metriccategory_0_col_0, table_metriccategory_0_col_1, table_metriccategory_0_col_2],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-metriccategory-0",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "MetricCategory List", "data-source": "249e283c-9b00-49a3-a332-7d809cd0bc23", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}, {'field': 'metrics', 'label': 'Metrics', 'columnType': 'lookup', 'lookupEntity': 'd6a622b9-2432-4411-a3f2-5815dff2085e', 'lookupField': 'name', '_expanded': False}], "id": "table-metriccategory-0", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_metriccategory_0_binding_domain = None
if domain_model_ref is not None:
    table_metriccategory_0_binding_domain = domain_model_ref.get_class_by_name("MetricCategory")
if table_metriccategory_0_binding_domain:
    table_metriccategory_0_binding = DataBinding(domain_concept=table_metriccategory_0_binding_domain, name="MetricCategoryDataBinding")
else:
    # Domain class 'MetricCategory' not resolved; data binding skipped.
    table_metriccategory_0_binding = None
if table_metriccategory_0_binding:
    table_metriccategory_0.data_binding = table_metriccategory_0_binding
ig4nef = ViewContainer(
    name="ig4nef",
    description="main container",
    view_elements={iirrji, iq1w7n, table_metriccategory_0},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="ig4nef",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "ig4nef"}
)
ig4nef_layout = Layout(flex="1")
ig4nef.layout = ig4nef_layout
ihvd9 = ViewContainer(
    name="ihvd9",
    description=" component",
    view_elements={i3eic, ig4nef},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="ihvd9",
    display_order=0,
    custom_attributes={"id": "ihvd9"}
)
ihvd9_layout = Layout(layout_type=LayoutType.FLEX)
ihvd9.layout = ihvd9_layout
wrapper.view_elements = {ihvd9}


# Screen: wrapper_10
wrapper_10 = Screen(name="wrapper_10", description="Model", view_elements=set(), route_path="/model", screen_size="Medium")
wrapper_10.component_id = "page-model-9"
igqld8 = Text(
    name="igqld8",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="igqld8",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "igqld8"}
)
ifhqlf = Link(
    name="ifhqlf",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ifhqlf",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "ifhqlf"}
)
i63i6q = Link(
    name="i63i6q",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i63i6q",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "i63i6q"}
)
ixbzqr = Link(
    name="ixbzqr",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ixbzqr",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "ixbzqr"}
)
itzrbh = Link(
    name="itzrbh",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="itzrbh",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "itzrbh"}
)
istl1y = Link(
    name="istl1y",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="istl1y",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "istl1y"}
)
icbndg = Link(
    name="icbndg",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="icbndg",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "icbndg"}
)
initdg = Link(
    name="initdg",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="initdg",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "initdg"}
)
iwawaa = Link(
    name="iwawaa",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iwawaa",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "iwawaa"}
)
imrro2 = Link(
    name="imrro2",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="imrro2",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "imrro2"}
)
iazpop = Link(
    name="iazpop",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iazpop",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "iazpop"}
)
ig1m5f = Link(
    name="ig1m5f",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ig1m5f",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "ig1m5f"}
)
iemhl6 = Link(
    name="iemhl6",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iemhl6",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "iemhl6"}
)
it9czb = Link(
    name="it9czb",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="it9czb",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "it9czb"}
)
ig0gi8 = Link(
    name="ig0gi8",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ig0gi8",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "ig0gi8"}
)
imt3ul = Link(
    name="imt3ul",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="imt3ul",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "imt3ul"}
)
ir0a03 = Link(
    name="ir0a03",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ir0a03",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "ir0a03"}
)
ips4f3 = Link(
    name="ips4f3",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ips4f3",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "ips4f3"}
)
igmfue = Link(
    name="igmfue",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="igmfue",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "igmfue"}
)
iqj0rk = ViewContainer(
    name="iqj0rk",
    description=" component",
    view_elements={ifhqlf, i63i6q, ixbzqr, itzrbh, istl1y, icbndg, initdg, iwawaa, imrro2, iazpop, ig1m5f, iemhl6, it9czb, ig0gi8, imt3ul, ir0a03, ips4f3, igmfue},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="iqj0rk",
    display_order=1,
    custom_attributes={"id": "iqj0rk"}
)
iqj0rk_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
iqj0rk.layout = iqj0rk_layout
ihlboi = Text(
    name="ihlboi",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="ihlboi",
    display_order=2,
    custom_attributes={"id": "ihlboi"}
)
i79k2d = ViewContainer(
    name="i79k2d",
    description="nav container",
    view_elements={igqld8, iqj0rk, ihlboi},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="i79k2d",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "i79k2d"}
)
i79k2d_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
i79k2d.layout = i79k2d_layout
i6b7wo = Text(
    name="i6b7wo",
    content="Model",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="i6b7wo",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "i6b7wo"}
)
ik4iyj = Text(
    name="ik4iyj",
    content="Manage Model data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="ik4iyj",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "ik4iyj"}
)
table_model_9_col_0 = FieldColumn(label="Pid", field=Model_pid)
table_model_9_col_1 = FieldColumn(label="Data", field=Model_data)
table_model_9_col_2 = FieldColumn(label="Source", field=Model_source)
table_model_9_col_3 = FieldColumn(label="Licensing", field=Model_licensing)
table_model_9_col_4 = FieldColumn(label="Name", field=Model_name)
table_model_9_col_5 = FieldColumn(label="Description", field=Model_description)
table_model_9_col_6_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "dataset")
table_model_9_col_6 = LookupColumn(label="Dataset", path=table_model_9_col_6_path, field=Dataset_source)
table_model_9_col_7_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "project")
table_model_9_col_7 = LookupColumn(label="Project", path=table_model_9_col_7_path, field=Project_name)
table_model_9_col_8_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "evalu")
table_model_9_col_8 = LookupColumn(label="Evalu", path=table_model_9_col_8_path, field=Evaluation_status)
table_model_9_col_9_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "eval")
table_model_9_col_9 = LookupColumn(label="Eval", path=table_model_9_col_9_path, field=Evaluation_status)
table_model_9 = Table(
    name="table_model_9",
    title="Model List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_model_9_col_0, table_model_9_col_1, table_model_9_col_2, table_model_9_col_3, table_model_9_col_4, table_model_9_col_5, table_model_9_col_6, table_model_9_col_7, table_model_9_col_8, table_model_9_col_9],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-model-9",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Model List", "data-source": "16a4766d-cdc1-4e69-b582-014ad2bada56", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'pid', 'label': 'Pid', 'columnType': 'field', '_expanded': False}, {'field': 'data', 'label': 'Data', 'columnType': 'field', '_expanded': False}, {'field': 'source', 'label': 'Source', 'columnType': 'field', '_expanded': False}, {'field': 'licensing', 'label': 'Licensing', 'columnType': 'field', '_expanded': False}, {'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}, {'field': 'dataset', 'label': 'Dataset', 'columnType': 'lookup', 'lookupEntity': 'b910ce24-f2bd-40de-b141-ce2956087223', 'lookupField': 'source', '_expanded': False}, {'field': 'a2546a91-1913-4cac-86ac-283c39218a3a', 'label': 'A2546a91-1913-4cac-86ac-283c39218a3a', 'columnType': 'lookup', 'lookupEntity': 'a2546a91-1913-4cac-86ac-283c39218a3a', 'lookupField': 'value', '_expanded': False}, {'field': 'project', 'label': 'Project', 'columnType': 'lookup', 'lookupEntity': 'a7736e21-9ef2-4315-9048-68fc0471f98b', 'lookupField': 'name', '_expanded': False}, {'field': 'evalu', 'label': 'Evalu', 'columnType': 'lookup', 'lookupEntity': '8efefcb2-fee3-4dfe-9209-5b717238c726', 'lookupField': 'status', '_expanded': False}, {'field': 'eval', 'label': 'Eval', 'columnType': 'lookup', 'lookupEntity': '8efefcb2-fee3-4dfe-9209-5b717238c726', 'lookupField': 'status', '_expanded': False}], "id": "table-model-9", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_model_9_binding_domain = None
if domain_model_ref is not None:
    table_model_9_binding_domain = domain_model_ref.get_class_by_name("Model")
if table_model_9_binding_domain:
    table_model_9_binding = DataBinding(domain_concept=table_model_9_binding_domain, name="ModelDataBinding")
else:
    # Domain class 'Model' not resolved; data binding skipped.
    table_model_9_binding = None
if table_model_9_binding:
    table_model_9.data_binding = table_model_9_binding
iigqzm = ViewContainer(
    name="iigqzm",
    description="main container",
    view_elements={i6b7wo, ik4iyj, table_model_9},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="iigqzm",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "iigqzm"}
)
iigqzm_layout = Layout(flex="1")
iigqzm.layout = iigqzm_layout
ind6dv = ViewContainer(
    name="ind6dv",
    description=" component",
    view_elements={i79k2d, iigqzm},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="ind6dv",
    display_order=0,
    custom_attributes={"id": "ind6dv"}
)
ind6dv_layout = Layout(layout_type=LayoutType.FLEX)
ind6dv.layout = ind6dv_layout
wrapper_10.view_elements = {ind6dv}


# Screen: wrapper_11
wrapper_11 = Screen(name="wrapper_11", description="Project", view_elements=set(), route_path="/project", screen_size="Medium")
wrapper_11.component_id = "page-project-10"
ivsbqm = Text(
    name="ivsbqm",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="ivsbqm",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "ivsbqm"}
)
i8r29h = Link(
    name="i8r29h",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i8r29h",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "i8r29h"}
)
il14bj = Link(
    name="il14bj",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="il14bj",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "il14bj"}
)
ij5vpj = Link(
    name="ij5vpj",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ij5vpj",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "ij5vpj"}
)
ij1vn2 = Link(
    name="ij1vn2",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ij1vn2",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "ij1vn2"}
)
i2xs6h = Link(
    name="i2xs6h",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i2xs6h",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "i2xs6h"}
)
imnx83 = Link(
    name="imnx83",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="imnx83",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "imnx83"}
)
in2l03 = Link(
    name="in2l03",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="in2l03",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "in2l03"}
)
ih1u5u = Link(
    name="ih1u5u",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ih1u5u",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "ih1u5u"}
)
it9p7j = Link(
    name="it9p7j",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="it9p7j",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "it9p7j"}
)
ihk9fc = Link(
    name="ihk9fc",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ihk9fc",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "ihk9fc"}
)
ie13zf = Link(
    name="ie13zf",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ie13zf",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "ie13zf"}
)
ibbrkg = Link(
    name="ibbrkg",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ibbrkg",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "ibbrkg"}
)
iwg97n = Link(
    name="iwg97n",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iwg97n",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "iwg97n"}
)
iu7lub = Link(
    name="iu7lub",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iu7lub",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "iu7lub"}
)
ibcoa5 = Link(
    name="ibcoa5",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ibcoa5",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "ibcoa5"}
)
iawjfj = Link(
    name="iawjfj",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iawjfj",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "iawjfj"}
)
ii4f4z = Link(
    name="ii4f4z",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ii4f4z",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "ii4f4z"}
)
ilwwci = Link(
    name="ilwwci",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ilwwci",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "ilwwci"}
)
i7lmqi = ViewContainer(
    name="i7lmqi",
    description=" component",
    view_elements={i8r29h, il14bj, ij5vpj, ij1vn2, i2xs6h, imnx83, in2l03, ih1u5u, it9p7j, ihk9fc, ie13zf, ibbrkg, iwg97n, iu7lub, ibcoa5, iawjfj, ii4f4z, ilwwci},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="i7lmqi",
    display_order=1,
    custom_attributes={"id": "i7lmqi"}
)
i7lmqi_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
i7lmqi.layout = i7lmqi_layout
i7ldn3 = Text(
    name="i7ldn3",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="i7ldn3",
    display_order=2,
    custom_attributes={"id": "i7ldn3"}
)
i8z4f2 = ViewContainer(
    name="i8z4f2",
    description="nav container",
    view_elements={ivsbqm, i7lmqi, i7ldn3},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="i8z4f2",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "i8z4f2"}
)
i8z4f2_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
i8z4f2.layout = i8z4f2_layout
ib4d7s = Text(
    name="ib4d7s",
    content="Project",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="ib4d7s",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "ib4d7s"}
)
i16jom = Text(
    name="i16jom",
    content="Manage Project data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="i16jom",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "i16jom"}
)
table_project_10_col_0 = FieldColumn(label="Name", field=Project_name)
table_project_10_col_1 = FieldColumn(label="Status", field=Project_status)
table_project_10_col_2_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "eval")
table_project_10_col_2 = LookupColumn(label="Eval", path=table_project_10_col_2_path, field=Evaluation_status)
table_project_10_col_3_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "involves")
table_project_10_col_3 = LookupColumn(label="Involves", path=table_project_10_col_3_path, field=Element_name)
table_project_10_col_4_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "legal_requirements")
table_project_10_col_4 = LookupColumn(label="Legal Requirements", path=table_project_10_col_4_path, field=LegalRequirement_legal_ref)
table_project_10 = Table(
    name="table_project_10",
    title="Project List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_project_10_col_0, table_project_10_col_1, table_project_10_col_2, table_project_10_col_3, table_project_10_col_4],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-project-10",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Project List", "data-source": "a7736e21-9ef2-4315-9048-68fc0471f98b", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'status', 'label': 'Status', 'columnType': 'field', '_expanded': False}, {'field': 'eval', 'label': 'Eval', 'columnType': 'lookup', 'lookupEntity': '8efefcb2-fee3-4dfe-9209-5b717238c726', 'lookupField': 'status', '_expanded': False}, {'field': 'involves', 'label': 'Involves', 'columnType': 'lookup', 'lookupEntity': 'aa6d1e4d-02bd-4b15-82b7-5f48964c5001', 'lookupField': 'name', '_expanded': False}, {'field': 'legal_requirements', 'label': 'Legal Requirements', 'columnType': 'lookup', 'lookupEntity': 'f49d964c-1a1c-4702-b121-44abd8b251cd', 'lookupField': 'legal_ref', '_expanded': False}], "id": "table-project-10", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_project_10_binding_domain = None
if domain_model_ref is not None:
    table_project_10_binding_domain = domain_model_ref.get_class_by_name("Project")
if table_project_10_binding_domain:
    table_project_10_binding = DataBinding(domain_concept=table_project_10_binding_domain, name="ProjectDataBinding")
else:
    # Domain class 'Project' not resolved; data binding skipped.
    table_project_10_binding = None
if table_project_10_binding:
    table_project_10.data_binding = table_project_10_binding
ixndul = ViewContainer(
    name="ixndul",
    description="main container",
    view_elements={ib4d7s, i16jom, table_project_10},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="ixndul",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "ixndul"}
)
ixndul_layout = Layout(flex="1")
ixndul.layout = ixndul_layout
ic4dxd = ViewContainer(
    name="ic4dxd",
    description=" component",
    view_elements={i8z4f2, ixndul},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="ic4dxd",
    display_order=0,
    custom_attributes={"id": "ic4dxd"}
)
ic4dxd_layout = Layout(layout_type=LayoutType.FLEX)
ic4dxd.layout = ic4dxd_layout
wrapper_11.view_elements = {ic4dxd}


# Screen: wrapper_12
wrapper_12 = Screen(name="wrapper_12", description="Dataset", view_elements=set(), route_path="/dataset", screen_size="Medium")
wrapper_12.component_id = "page-dataset-11"
i8rwrb = Text(
    name="i8rwrb",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="i8rwrb",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "i8rwrb"}
)
iavkmi = Link(
    name="iavkmi",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iavkmi",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "iavkmi"}
)
izsrgn = Link(
    name="izsrgn",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="izsrgn",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "izsrgn"}
)
im0v2y = Link(
    name="im0v2y",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="im0v2y",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "im0v2y"}
)
i062vf = Link(
    name="i062vf",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i062vf",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "i062vf"}
)
imqdg2 = Link(
    name="imqdg2",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="imqdg2",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "imqdg2"}
)
i6qo87 = Link(
    name="i6qo87",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i6qo87",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "i6qo87"}
)
i6ojex = Link(
    name="i6ojex",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i6ojex",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "i6ojex"}
)
itlg8n = Link(
    name="itlg8n",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="itlg8n",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "itlg8n"}
)
is7x0r = Link(
    name="is7x0r",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="is7x0r",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "is7x0r"}
)
i82dl8 = Link(
    name="i82dl8",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i82dl8",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "i82dl8"}
)
i8x0bk = Link(
    name="i8x0bk",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i8x0bk",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "i8x0bk"}
)
ijjl1h = Link(
    name="ijjl1h",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ijjl1h",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "ijjl1h"}
)
iiv5pr = Link(
    name="iiv5pr",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iiv5pr",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "iiv5pr"}
)
i6yri9 = Link(
    name="i6yri9",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i6yri9",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "i6yri9"}
)
ihzfq7 = Link(
    name="ihzfq7",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ihzfq7",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "ihzfq7"}
)
i67qwl = Link(
    name="i67qwl",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i67qwl",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "i67qwl"}
)
ipvflj = Link(
    name="ipvflj",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ipvflj",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "ipvflj"}
)
i33r2i = Link(
    name="i33r2i",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i33r2i",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "i33r2i"}
)
iko3xd = ViewContainer(
    name="iko3xd",
    description=" component",
    view_elements={iavkmi, izsrgn, im0v2y, i062vf, imqdg2, i6qo87, i6ojex, itlg8n, is7x0r, i82dl8, i8x0bk, ijjl1h, iiv5pr, i6yri9, ihzfq7, i67qwl, ipvflj, i33r2i},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="iko3xd",
    display_order=1,
    custom_attributes={"id": "iko3xd"}
)
iko3xd_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
iko3xd.layout = iko3xd_layout
imgm43 = Text(
    name="imgm43",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="imgm43",
    display_order=2,
    custom_attributes={"id": "imgm43"}
)
irikcv = ViewContainer(
    name="irikcv",
    description="nav container",
    view_elements={i8rwrb, iko3xd, imgm43},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="irikcv",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "irikcv"}
)
irikcv_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
irikcv.layout = irikcv_layout
i7e52c = Text(
    name="i7e52c",
    content="Dataset",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="i7e52c",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "i7e52c"}
)
i0m3w5 = Text(
    name="i0m3w5",
    content="Manage Dataset data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="i0m3w5",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "i0m3w5"}
)
table_dataset_11_col_0 = FieldColumn(label="Source", field=Dataset_source)
table_dataset_11_col_1 = FieldColumn(label="Version", field=Dataset_version)
table_dataset_11_col_2 = FieldColumn(label="Licensing", field=Dataset_licensing)
table_dataset_11_col_3 = FieldColumn(label="Dataset Type", field=Dataset_dataset_type)
table_dataset_11_col_4 = FieldColumn(label="Name", field=Dataset_name)
table_dataset_11_col_5 = FieldColumn(label="Description", field=Dataset_description)
table_dataset_11_col_6_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "models")
table_dataset_11_col_6 = LookupColumn(label="Models", path=table_dataset_11_col_6_path, field=Model_pid)
table_dataset_11_col_7_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "datashape")
table_dataset_11_col_7 = LookupColumn(label="Datashape", path=table_dataset_11_col_7_path, field=Datashape_accepted_target_values)
table_dataset_11_col_8_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "project")
table_dataset_11_col_8 = LookupColumn(label="Project", path=table_dataset_11_col_8_path, field=Project_name)
table_dataset_11_col_9_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "evalu")
table_dataset_11_col_9 = LookupColumn(label="Evalu", path=table_dataset_11_col_9_path, field=Evaluation_status)
table_dataset_11_col_10_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "eval")
table_dataset_11_col_10 = LookupColumn(label="Eval", path=table_dataset_11_col_10_path, field=Evaluation_status)
table_dataset_11 = Table(
    name="table_dataset_11",
    title="Dataset List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_dataset_11_col_0, table_dataset_11_col_1, table_dataset_11_col_2, table_dataset_11_col_3, table_dataset_11_col_4, table_dataset_11_col_5, table_dataset_11_col_6, table_dataset_11_col_7, table_dataset_11_col_8, table_dataset_11_col_9, table_dataset_11_col_10],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-dataset-11",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Dataset List", "data-source": "b910ce24-f2bd-40de-b141-ce2956087223", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'source', 'label': 'Source', 'columnType': 'field', '_expanded': False}, {'field': 'version', 'label': 'Version', 'columnType': 'field', '_expanded': False}, {'field': 'licensing', 'label': 'Licensing', 'columnType': 'field', '_expanded': False}, {'field': 'dataset_type', 'label': 'Dataset Type', 'columnType': 'field', '_expanded': False}, {'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}, {'field': 'models', 'label': 'Models', 'columnType': 'lookup', 'lookupEntity': '16a4766d-cdc1-4e69-b582-014ad2bada56', 'lookupField': 'pid', '_expanded': False}, {'field': 'datashape', 'label': 'Datashape', 'columnType': 'lookup', 'lookupEntity': '125ca586-c0a9-4b29-83f5-630fc998f763', 'lookupField': 'accepted_target_values', '_expanded': False}, {'field': 'Observation', 'label': 'Observation', 'columnType': 'lookup', 'lookupEntity': 'e17fa351-a73e-4ca5-ab53-0385b5d0c54e', 'lookupField': 'observer', '_expanded': False}, {'field': 'a2546a91-1913-4cac-86ac-283c39218a3a', 'label': 'A2546a91-1913-4cac-86ac-283c39218a3a', 'columnType': 'lookup', 'lookupEntity': 'a2546a91-1913-4cac-86ac-283c39218a3a', 'lookupField': 'value', '_expanded': False}, {'field': 'project', 'label': 'Project', 'columnType': 'lookup', 'lookupEntity': 'a7736e21-9ef2-4315-9048-68fc0471f98b', 'lookupField': 'name', '_expanded': False}, {'field': 'evalu', 'label': 'Evalu', 'columnType': 'lookup', 'lookupEntity': '8efefcb2-fee3-4dfe-9209-5b717238c726', 'lookupField': 'status', '_expanded': False}, {'field': 'eval', 'label': 'Eval', 'columnType': 'lookup', 'lookupEntity': '8efefcb2-fee3-4dfe-9209-5b717238c726', 'lookupField': 'status', '_expanded': False}], "id": "table-dataset-11", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_dataset_11_binding_domain = None
if domain_model_ref is not None:
    table_dataset_11_binding_domain = domain_model_ref.get_class_by_name("Dataset")
if table_dataset_11_binding_domain:
    table_dataset_11_binding = DataBinding(domain_concept=table_dataset_11_binding_domain, name="DatasetDataBinding")
else:
    # Domain class 'Dataset' not resolved; data binding skipped.
    table_dataset_11_binding = None
if table_dataset_11_binding:
    table_dataset_11.data_binding = table_dataset_11_binding
iug2n9 = ViewContainer(
    name="iug2n9",
    description="main container",
    view_elements={i7e52c, i0m3w5, table_dataset_11},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="iug2n9",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "iug2n9"}
)
iug2n9_layout = Layout(flex="1")
iug2n9.layout = iug2n9_layout
iddbgb = ViewContainer(
    name="iddbgb",
    description=" component",
    view_elements={irikcv, iug2n9},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="iddbgb",
    display_order=0,
    custom_attributes={"id": "iddbgb"}
)
iddbgb_layout = Layout(layout_type=LayoutType.FLEX)
iddbgb.layout = iddbgb_layout
wrapper_12.view_elements = {iddbgb}


# Screen: wrapper_13
wrapper_13 = Screen(name="wrapper_13", description="Datashape", view_elements=set(), route_path="/datashape", screen_size="Medium")
wrapper_13.component_id = "page-datashape-12"
if5uo2 = Text(
    name="if5uo2",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="if5uo2",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "if5uo2"}
)
in239k = Link(
    name="in239k",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="in239k",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "in239k"}
)
iwtwpz = Link(
    name="iwtwpz",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iwtwpz",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "iwtwpz"}
)
ij0a1y = Link(
    name="ij0a1y",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ij0a1y",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "ij0a1y"}
)
i3twz6 = Link(
    name="i3twz6",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i3twz6",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "i3twz6"}
)
iduelf = Link(
    name="iduelf",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iduelf",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "iduelf"}
)
ila9yr = Link(
    name="ila9yr",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ila9yr",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "ila9yr"}
)
iwcmvb = Link(
    name="iwcmvb",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iwcmvb",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "iwcmvb"}
)
i77nq4 = Link(
    name="i77nq4",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i77nq4",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "i77nq4"}
)
ik7qi2 = Link(
    name="ik7qi2",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ik7qi2",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "ik7qi2"}
)
ibvous = Link(
    name="ibvous",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ibvous",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "ibvous"}
)
ihsb8l = Link(
    name="ihsb8l",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ihsb8l",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "ihsb8l"}
)
i0mkrj = Link(
    name="i0mkrj",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i0mkrj",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "i0mkrj"}
)
i21r6c = Link(
    name="i21r6c",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i21r6c",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "i21r6c"}
)
igb9o8 = Link(
    name="igb9o8",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="igb9o8",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "igb9o8"}
)
ig242o = Link(
    name="ig242o",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ig242o",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "ig242o"}
)
ixcwza = Link(
    name="ixcwza",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ixcwza",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "ixcwza"}
)
iobzxi = Link(
    name="iobzxi",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iobzxi",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "iobzxi"}
)
i73606 = Link(
    name="i73606",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i73606",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "i73606"}
)
i93seu = ViewContainer(
    name="i93seu",
    description=" component",
    view_elements={in239k, iwtwpz, ij0a1y, i3twz6, iduelf, ila9yr, iwcmvb, i77nq4, ik7qi2, ibvous, ihsb8l, i0mkrj, i21r6c, igb9o8, ig242o, ixcwza, iobzxi, i73606},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="i93seu",
    display_order=1,
    custom_attributes={"id": "i93seu"}
)
i93seu_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
i93seu.layout = i93seu_layout
i9hufn = Text(
    name="i9hufn",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="i9hufn",
    display_order=2,
    custom_attributes={"id": "i9hufn"}
)
ir8bxe = ViewContainer(
    name="ir8bxe",
    description="nav container",
    view_elements={if5uo2, i93seu, i9hufn},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="ir8bxe",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "ir8bxe"}
)
ir8bxe_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
ir8bxe.layout = ir8bxe_layout
i35myg = Text(
    name="i35myg",
    content="Datashape",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="i35myg",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "i35myg"}
)
itqsxa = Text(
    name="itqsxa",
    content="Manage Datashape data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="itqsxa",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "itqsxa"}
)
table_datashape_12_col_0 = FieldColumn(label="Accepted Target Values", field=Datashape_accepted_target_values)
table_datashape_12_col_1_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "f_date")
table_datashape_12_col_1 = LookupColumn(label="F Date", path=table_datashape_12_col_1_path, field=Feature_feature_type)
table_datashape_12_col_2_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "f_features")
table_datashape_12_col_2 = LookupColumn(label="F Features", path=table_datashape_12_col_2_path, field=Feature_feature_type)
table_datashape_12 = Table(
    name="table_datashape_12",
    title="Datashape List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_datashape_12_col_0, table_datashape_12_col_1, table_datashape_12_col_2],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-datashape-12",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Datashape List", "data-source": "125ca586-c0a9-4b29-83f5-630fc998f763", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'accepted_target_values', 'label': 'Accepted Target Values', 'columnType': 'field', '_expanded': False}, {'field': 'f_date', 'label': 'F Date', 'columnType': 'lookup', 'lookupEntity': '2a69bf8c-9f74-4e89-9801-c21f8aa9daf1', 'lookupField': 'feature_type', '_expanded': False}, {'field': 'f_features', 'label': 'F Features', 'columnType': 'lookup', 'lookupEntity': '2a69bf8c-9f74-4e89-9801-c21f8aa9daf1', 'lookupField': 'feature_type', '_expanded': False}, {'field': 'Dataset', 'label': 'Dataset', 'columnType': 'lookup', 'lookupEntity': 'b910ce24-f2bd-40de-b141-ce2956087223', 'lookupField': 'source', '_expanded': False}], "id": "table-datashape-12", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_datashape_12_binding_domain = None
if domain_model_ref is not None:
    table_datashape_12_binding_domain = domain_model_ref.get_class_by_name("Datashape")
if table_datashape_12_binding_domain:
    table_datashape_12_binding = DataBinding(domain_concept=table_datashape_12_binding_domain, name="DatashapeDataBinding")
else:
    # Domain class 'Datashape' not resolved; data binding skipped.
    table_datashape_12_binding = None
if table_datashape_12_binding:
    table_datashape_12.data_binding = table_datashape_12_binding
iecci5 = ViewContainer(
    name="iecci5",
    description="main container",
    view_elements={i35myg, itqsxa, table_datashape_12},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="iecci5",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "iecci5"}
)
iecci5_layout = Layout(flex="1")
iecci5.layout = iecci5_layout
ipyqop = ViewContainer(
    name="ipyqop",
    description=" component",
    view_elements={ir8bxe, iecci5},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="ipyqop",
    display_order=0,
    custom_attributes={"id": "ipyqop"}
)
ipyqop_layout = Layout(layout_type=LayoutType.FLEX)
ipyqop.layout = ipyqop_layout
wrapper_13.view_elements = {ipyqop}


# Screen: wrapper_14
wrapper_14 = Screen(name="wrapper_14", description="Feature", view_elements=set(), route_path="/feature", screen_size="Medium")
wrapper_14.component_id = "page-feature-13"
iyf5vi = Text(
    name="iyf5vi",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="iyf5vi",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "iyf5vi"}
)
iy43hh = Link(
    name="iy43hh",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iy43hh",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "iy43hh"}
)
ia308i = Link(
    name="ia308i",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ia308i",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "ia308i"}
)
i71tnh = Link(
    name="i71tnh",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i71tnh",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "i71tnh"}
)
ic0sp1 = Link(
    name="ic0sp1",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ic0sp1",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "ic0sp1"}
)
ihxps8 = Link(
    name="ihxps8",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ihxps8",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "ihxps8"}
)
ifgv46 = Link(
    name="ifgv46",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ifgv46",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "ifgv46"}
)
imkx6v = Link(
    name="imkx6v",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="imkx6v",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "imkx6v"}
)
isccqv = Link(
    name="isccqv",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="isccqv",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "isccqv"}
)
if62oe = Link(
    name="if62oe",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="if62oe",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "if62oe"}
)
ixhqcq = Link(
    name="ixhqcq",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ixhqcq",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "ixhqcq"}
)
iacrqi = Link(
    name="iacrqi",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iacrqi",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "iacrqi"}
)
i22zvf = Link(
    name="i22zvf",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i22zvf",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "i22zvf"}
)
iofct7 = Link(
    name="iofct7",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iofct7",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "iofct7"}
)
iz1nx2 = Link(
    name="iz1nx2",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iz1nx2",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "iz1nx2"}
)
i9pqw7 = Link(
    name="i9pqw7",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i9pqw7",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "i9pqw7"}
)
iqqyfd = Link(
    name="iqqyfd",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iqqyfd",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "iqqyfd"}
)
iymlft = Link(
    name="iymlft",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iymlft",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "iymlft"}
)
iffwbk = Link(
    name="iffwbk",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iffwbk",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "iffwbk"}
)
isu5zu = ViewContainer(
    name="isu5zu",
    description=" component",
    view_elements={iy43hh, ia308i, i71tnh, ic0sp1, ihxps8, ifgv46, imkx6v, isccqv, if62oe, ixhqcq, iacrqi, i22zvf, iofct7, iz1nx2, i9pqw7, iqqyfd, iymlft, iffwbk},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="isu5zu",
    display_order=1,
    custom_attributes={"id": "isu5zu"}
)
isu5zu_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
isu5zu.layout = isu5zu_layout
idsy4z = Text(
    name="idsy4z",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="idsy4z",
    display_order=2,
    custom_attributes={"id": "idsy4z"}
)
iuum6g = ViewContainer(
    name="iuum6g",
    description="nav container",
    view_elements={iyf5vi, isu5zu, idsy4z},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="iuum6g",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "iuum6g"}
)
iuum6g_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
iuum6g.layout = iuum6g_layout
iukkik = Text(
    name="iukkik",
    content="Feature",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="iukkik",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "iukkik"}
)
ihiymg = Text(
    name="ihiymg",
    content="Manage Feature data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="ihiymg",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "ihiymg"}
)
table_feature_13_col_0 = FieldColumn(label="Feature Type", field=Feature_feature_type)
table_feature_13_col_1 = FieldColumn(label="Min Value", field=Feature_min_value)
table_feature_13_col_2 = FieldColumn(label="Max Value", field=Feature_max_value)
table_feature_13_col_3 = FieldColumn(label="Name", field=Feature_name)
table_feature_13_col_4 = FieldColumn(label="Description", field=Feature_description)
table_feature_13_col_5_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "date")
table_feature_13_col_5 = LookupColumn(label="Date", path=table_feature_13_col_5_path, field=Datashape_accepted_target_values)
table_feature_13_col_6_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "features")
table_feature_13_col_6 = LookupColumn(label="Features", path=table_feature_13_col_6_path, field=Datashape_accepted_target_values)
table_feature_13_col_7_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "project")
table_feature_13_col_7 = LookupColumn(label="Project", path=table_feature_13_col_7_path, field=Project_name)
table_feature_13_col_8_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "evalu")
table_feature_13_col_8 = LookupColumn(label="Evalu", path=table_feature_13_col_8_path, field=Evaluation_status)
table_feature_13_col_9_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "eval")
table_feature_13_col_9 = LookupColumn(label="Eval", path=table_feature_13_col_9_path, field=Evaluation_status)
table_feature_13 = Table(
    name="table_feature_13",
    title="Feature List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_feature_13_col_0, table_feature_13_col_1, table_feature_13_col_2, table_feature_13_col_3, table_feature_13_col_4, table_feature_13_col_5, table_feature_13_col_6, table_feature_13_col_7, table_feature_13_col_8, table_feature_13_col_9],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-feature-13",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Feature List", "data-source": "2a69bf8c-9f74-4e89-9801-c21f8aa9daf1", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'feature_type', 'label': 'Feature Type', 'columnType': 'field', '_expanded': False}, {'field': 'min_value', 'label': 'Min Value', 'columnType': 'field', '_expanded': False}, {'field': 'max_value', 'label': 'Max Value', 'columnType': 'field', '_expanded': False}, {'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}, {'field': 'date', 'label': 'Date', 'columnType': 'lookup', 'lookupEntity': '125ca586-c0a9-4b29-83f5-630fc998f763', 'lookupField': 'accepted_target_values', '_expanded': False}, {'field': 'features', 'label': 'Features', 'columnType': 'lookup', 'lookupEntity': '125ca586-c0a9-4b29-83f5-630fc998f763', 'lookupField': 'accepted_target_values', '_expanded': False}, {'field': 'a2546a91-1913-4cac-86ac-283c39218a3a', 'label': 'A2546a91-1913-4cac-86ac-283c39218a3a', 'columnType': 'lookup', 'lookupEntity': 'a2546a91-1913-4cac-86ac-283c39218a3a', 'lookupField': 'value', '_expanded': False}, {'field': 'project', 'label': 'Project', 'columnType': 'lookup', 'lookupEntity': 'a7736e21-9ef2-4315-9048-68fc0471f98b', 'lookupField': 'name', '_expanded': False}, {'field': 'evalu', 'label': 'Evalu', 'columnType': 'lookup', 'lookupEntity': '8efefcb2-fee3-4dfe-9209-5b717238c726', 'lookupField': 'status', '_expanded': False}, {'field': 'eval', 'label': 'Eval', 'columnType': 'lookup', 'lookupEntity': '8efefcb2-fee3-4dfe-9209-5b717238c726', 'lookupField': 'status', '_expanded': False}], "id": "table-feature-13", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_feature_13_binding_domain = None
if domain_model_ref is not None:
    table_feature_13_binding_domain = domain_model_ref.get_class_by_name("Feature")
if table_feature_13_binding_domain:
    table_feature_13_binding = DataBinding(domain_concept=table_feature_13_binding_domain, name="FeatureDataBinding")
else:
    # Domain class 'Feature' not resolved; data binding skipped.
    table_feature_13_binding = None
if table_feature_13_binding:
    table_feature_13.data_binding = table_feature_13_binding
ifd7lz = ViewContainer(
    name="ifd7lz",
    description="main container",
    view_elements={iukkik, ihiymg, table_feature_13},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="ifd7lz",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "ifd7lz"}
)
ifd7lz_layout = Layout(flex="1")
ifd7lz.layout = ifd7lz_layout
io6tiw = ViewContainer(
    name="io6tiw",
    description=" component",
    view_elements={iuum6g, ifd7lz},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="io6tiw",
    display_order=0,
    custom_attributes={"id": "io6tiw"}
)
io6tiw_layout = Layout(layout_type=LayoutType.FLEX)
io6tiw.layout = io6tiw_layout
wrapper_14.view_elements = {io6tiw}


# Screen: wrapper_15
wrapper_15 = Screen(name="wrapper_15", description="Configuration", view_elements=set(), route_path="/configuration", screen_size="Medium")
wrapper_15.component_id = "page-configuration-14"
iyktdk = Text(
    name="iyktdk",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="iyktdk",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "iyktdk"}
)
i4ri9f = Link(
    name="i4ri9f",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i4ri9f",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "i4ri9f"}
)
ie6s2i = Link(
    name="ie6s2i",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ie6s2i",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "ie6s2i"}
)
i5bdgd = Link(
    name="i5bdgd",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i5bdgd",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "i5bdgd"}
)
i61orh = Link(
    name="i61orh",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i61orh",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "i61orh"}
)
isfgm9 = Link(
    name="isfgm9",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="isfgm9",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "isfgm9"}
)
ipkc3y = Link(
    name="ipkc3y",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ipkc3y",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "ipkc3y"}
)
iald9l = Link(
    name="iald9l",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iald9l",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "iald9l"}
)
i0ovx7 = Link(
    name="i0ovx7",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i0ovx7",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "i0ovx7"}
)
iyn64i = Link(
    name="iyn64i",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iyn64i",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "iyn64i"}
)
immhcj = Link(
    name="immhcj",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="immhcj",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "immhcj"}
)
iz9eeg = Link(
    name="iz9eeg",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iz9eeg",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "iz9eeg"}
)
ivktfj = Link(
    name="ivktfj",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ivktfj",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "ivktfj"}
)
i9wxzt = Link(
    name="i9wxzt",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i9wxzt",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "i9wxzt"}
)
ihezgf = Link(
    name="ihezgf",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ihezgf",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "ihezgf"}
)
ifxtpj = Link(
    name="ifxtpj",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ifxtpj",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "ifxtpj"}
)
ilt3ml = Link(
    name="ilt3ml",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ilt3ml",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "ilt3ml"}
)
i29naa = Link(
    name="i29naa",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i29naa",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "i29naa"}
)
i07gbh = Link(
    name="i07gbh",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i07gbh",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "i07gbh"}
)
ikvl9r = ViewContainer(
    name="ikvl9r",
    description=" component",
    view_elements={i4ri9f, ie6s2i, i5bdgd, i61orh, isfgm9, ipkc3y, iald9l, i0ovx7, iyn64i, immhcj, iz9eeg, ivktfj, i9wxzt, ihezgf, ifxtpj, ilt3ml, i29naa, i07gbh},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="ikvl9r",
    display_order=1,
    custom_attributes={"id": "ikvl9r"}
)
ikvl9r_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
ikvl9r.layout = ikvl9r_layout
ihwtkf = Text(
    name="ihwtkf",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="ihwtkf",
    display_order=2,
    custom_attributes={"id": "ihwtkf"}
)
inkfl1 = ViewContainer(
    name="inkfl1",
    description="nav container",
    view_elements={iyktdk, ikvl9r, ihwtkf},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="inkfl1",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "inkfl1"}
)
inkfl1_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
inkfl1.layout = inkfl1_layout
if6x0g = Text(
    name="if6x0g",
    content="Configuration",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="if6x0g",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "if6x0g"}
)
ig2jif = Text(
    name="ig2jif",
    content="Manage Configuration data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="ig2jif",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "ig2jif"}
)
table_configuration_14_col_0 = FieldColumn(label="Name", field=Configuration_name)
table_configuration_14_col_1 = FieldColumn(label="Description", field=Configuration_description)
table_configuration_14_col_2_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "params")
table_configuration_14_col_2 = LookupColumn(label="Params", path=table_configuration_14_col_2_path, field=ConfParam_param_type)
table_configuration_14_col_3_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "eval")
table_configuration_14_col_3 = LookupColumn(label="Eval", path=table_configuration_14_col_3_path, field=Evaluation_status)
table_configuration_14 = Table(
    name="table_configuration_14",
    title="Configuration List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_configuration_14_col_0, table_configuration_14_col_1, table_configuration_14_col_2, table_configuration_14_col_3],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-configuration-14",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Configuration List", "data-source": "4f3975e3-27d7-425e-b426-73488df10408", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}, {'field': 'params', 'label': 'Params', 'columnType': 'lookup', 'lookupEntity': '961abf95-bd2c-41e1-8d3d-67339d6ca49d', 'lookupField': 'param_type', '_expanded': False}, {'field': 'eval', 'label': 'Eval', 'columnType': 'lookup', 'lookupEntity': '8efefcb2-fee3-4dfe-9209-5b717238c726', 'lookupField': 'status', '_expanded': False}], "id": "table-configuration-14", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_configuration_14_binding_domain = None
if domain_model_ref is not None:
    table_configuration_14_binding_domain = domain_model_ref.get_class_by_name("Configuration")
if table_configuration_14_binding_domain:
    table_configuration_14_binding = DataBinding(domain_concept=table_configuration_14_binding_domain, name="ConfigurationDataBinding")
else:
    # Domain class 'Configuration' not resolved; data binding skipped.
    table_configuration_14_binding = None
if table_configuration_14_binding:
    table_configuration_14.data_binding = table_configuration_14_binding
iwnryf = ViewContainer(
    name="iwnryf",
    description="main container",
    view_elements={if6x0g, ig2jif, table_configuration_14},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="iwnryf",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "iwnryf"}
)
iwnryf_layout = Layout(flex="1")
iwnryf.layout = iwnryf_layout
iopayx = ViewContainer(
    name="iopayx",
    description=" component",
    view_elements={inkfl1, iwnryf},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="iopayx",
    display_order=0,
    custom_attributes={"id": "iopayx"}
)
iopayx_layout = Layout(layout_type=LayoutType.FLEX)
iopayx.layout = iopayx_layout
wrapper_15.view_elements = {iopayx}


# Screen: wrapper_16
wrapper_16 = Screen(name="wrapper_16", description="ConfParam", view_elements=set(), route_path="/confparam", screen_size="Medium")
wrapper_16.component_id = "page-confparam-15"
iy6tvj = Text(
    name="iy6tvj",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="iy6tvj",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "iy6tvj"}
)
ink0w3 = Link(
    name="ink0w3",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ink0w3",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "ink0w3"}
)
iammkj = Link(
    name="iammkj",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iammkj",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "iammkj"}
)
ik8f1j = Link(
    name="ik8f1j",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ik8f1j",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "ik8f1j"}
)
iqzbfo = Link(
    name="iqzbfo",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iqzbfo",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "iqzbfo"}
)
irjh8n = Link(
    name="irjh8n",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="irjh8n",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "irjh8n"}
)
ishnwy = Link(
    name="ishnwy",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ishnwy",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "ishnwy"}
)
ip75rd = Link(
    name="ip75rd",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ip75rd",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "ip75rd"}
)
i7ywsy = Link(
    name="i7ywsy",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i7ywsy",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "i7ywsy"}
)
igtluh = Link(
    name="igtluh",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="igtluh",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "igtluh"}
)
i3n4rn = Link(
    name="i3n4rn",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i3n4rn",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "i3n4rn"}
)
i08ot5 = Link(
    name="i08ot5",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i08ot5",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "i08ot5"}
)
i3kr6v = Link(
    name="i3kr6v",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i3kr6v",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "i3kr6v"}
)
i4u97i = Link(
    name="i4u97i",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i4u97i",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "i4u97i"}
)
iubzms = Link(
    name="iubzms",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iubzms",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "iubzms"}
)
irquc5 = Link(
    name="irquc5",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="irquc5",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "irquc5"}
)
i7vtu5 = Link(
    name="i7vtu5",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i7vtu5",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "i7vtu5"}
)
idmhy7 = Link(
    name="idmhy7",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="idmhy7",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "idmhy7"}
)
ivi9a8 = Link(
    name="ivi9a8",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ivi9a8",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "ivi9a8"}
)
iuaf7i = ViewContainer(
    name="iuaf7i",
    description=" component",
    view_elements={ink0w3, iammkj, ik8f1j, iqzbfo, irjh8n, ishnwy, ip75rd, i7ywsy, igtluh, i3n4rn, i08ot5, i3kr6v, i4u97i, iubzms, irquc5, i7vtu5, idmhy7, ivi9a8},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="iuaf7i",
    display_order=1,
    custom_attributes={"id": "iuaf7i"}
)
iuaf7i_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
iuaf7i.layout = iuaf7i_layout
i7pnzy = Text(
    name="i7pnzy",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="i7pnzy",
    display_order=2,
    custom_attributes={"id": "i7pnzy"}
)
iukibw = ViewContainer(
    name="iukibw",
    description="nav container",
    view_elements={iy6tvj, iuaf7i, i7pnzy},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="iukibw",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "iukibw"}
)
iukibw_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
iukibw.layout = iukibw_layout
iygoig = Text(
    name="iygoig",
    content="ConfParam",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="iygoig",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "iygoig"}
)
iydlqg = Text(
    name="iydlqg",
    content="Manage ConfParam data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="iydlqg",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "iydlqg"}
)
table_confparam_15_col_0 = FieldColumn(label="Param Type", field=ConfParam_param_type)
table_confparam_15_col_1 = FieldColumn(label="Value", field=ConfParam_value)
table_confparam_15_col_2 = FieldColumn(label="Name", field=ConfParam_name)
table_confparam_15_col_3 = FieldColumn(label="Description", field=ConfParam_description)
table_confparam_15_col_4_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "conf")
table_confparam_15_col_4 = LookupColumn(label="Conf", path=table_confparam_15_col_4_path, field=Configuration_name)
table_confparam_15 = Table(
    name="table_confparam_15",
    title="ConfParam List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_confparam_15_col_0, table_confparam_15_col_1, table_confparam_15_col_2, table_confparam_15_col_3, table_confparam_15_col_4],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-confparam-15",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "ConfParam List", "data-source": "961abf95-bd2c-41e1-8d3d-67339d6ca49d", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'param_type', 'label': 'Param Type', 'columnType': 'field', '_expanded': False}, {'field': 'value', 'label': 'Value', 'columnType': 'field', '_expanded': False}, {'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}, {'field': 'conf', 'label': 'Conf', 'columnType': 'lookup', 'lookupEntity': '4f3975e3-27d7-425e-b426-73488df10408', 'lookupField': 'name', '_expanded': False}], "id": "table-confparam-15", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_confparam_15_binding_domain = None
if domain_model_ref is not None:
    table_confparam_15_binding_domain = domain_model_ref.get_class_by_name("ConfParam")
if table_confparam_15_binding_domain:
    table_confparam_15_binding = DataBinding(domain_concept=table_confparam_15_binding_domain, name="ConfParamDataBinding")
else:
    # Domain class 'ConfParam' not resolved; data binding skipped.
    table_confparam_15_binding = None
if table_confparam_15_binding:
    table_confparam_15.data_binding = table_confparam_15_binding
i0qilk = ViewContainer(
    name="i0qilk",
    description="main container",
    view_elements={iygoig, iydlqg, table_confparam_15},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="i0qilk",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "i0qilk"}
)
i0qilk_layout = Layout(flex="1")
i0qilk.layout = i0qilk_layout
i31hhk = ViewContainer(
    name="i31hhk",
    description=" component",
    view_elements={iukibw, i0qilk},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="i31hhk",
    display_order=0,
    custom_attributes={"id": "i31hhk"}
)
i31hhk_layout = Layout(layout_type=LayoutType.FLEX)
i31hhk.layout = i31hhk_layout
wrapper_16.view_elements = {i31hhk}


# Screen: wrapper_17
wrapper_17 = Screen(name="wrapper_17", description="Tool", view_elements=set(), route_path="/tool", screen_size="Medium")
wrapper_17.component_id = "page-tool-16"
ijhr0f = Text(
    name="ijhr0f",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="ijhr0f",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "ijhr0f"}
)
i4gpui = Link(
    name="i4gpui",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i4gpui",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "i4gpui"}
)
i90aui = Link(
    name="i90aui",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i90aui",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "i90aui"}
)
iwa5ej = Link(
    name="iwa5ej",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iwa5ej",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "iwa5ej"}
)
i9ratb = Link(
    name="i9ratb",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i9ratb",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "i9ratb"}
)
i33h0h = Link(
    name="i33h0h",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i33h0h",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "i33h0h"}
)
ia9nac = Link(
    name="ia9nac",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ia9nac",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "ia9nac"}
)
ipqcrj = Link(
    name="ipqcrj",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ipqcrj",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "ipqcrj"}
)
ig3ez6 = Link(
    name="ig3ez6",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ig3ez6",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "ig3ez6"}
)
injjhh = Link(
    name="injjhh",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="injjhh",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "injjhh"}
)
iptcn3 = Link(
    name="iptcn3",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iptcn3",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "iptcn3"}
)
i6ic0s = Link(
    name="i6ic0s",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i6ic0s",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "i6ic0s"}
)
i7adci = Link(
    name="i7adci",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i7adci",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "i7adci"}
)
idwpgz = Link(
    name="idwpgz",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="idwpgz",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "idwpgz"}
)
i796g1 = Link(
    name="i796g1",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i796g1",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "i796g1"}
)
ih5z9a = Link(
    name="ih5z9a",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ih5z9a",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "ih5z9a"}
)
i62hqs = Link(
    name="i62hqs",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i62hqs",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "i62hqs"}
)
iz2hsi = Link(
    name="iz2hsi",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iz2hsi",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "iz2hsi"}
)
i3etue = Link(
    name="i3etue",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i3etue",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "i3etue"}
)
i2d7cn = ViewContainer(
    name="i2d7cn",
    description=" component",
    view_elements={i4gpui, i90aui, iwa5ej, i9ratb, i33h0h, ia9nac, ipqcrj, ig3ez6, injjhh, iptcn3, i6ic0s, i7adci, idwpgz, i796g1, ih5z9a, i62hqs, iz2hsi, i3etue},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="i2d7cn",
    display_order=1,
    custom_attributes={"id": "i2d7cn"}
)
i2d7cn_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
i2d7cn.layout = i2d7cn_layout
ippkhf = Text(
    name="ippkhf",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="ippkhf",
    display_order=2,
    custom_attributes={"id": "ippkhf"}
)
iqffmf = ViewContainer(
    name="iqffmf",
    description="nav container",
    view_elements={ijhr0f, i2d7cn, ippkhf},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="iqffmf",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "iqffmf"}
)
iqffmf_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
iqffmf.layout = iqffmf_layout
i1kbr8 = Text(
    name="i1kbr8",
    content="Tool",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="i1kbr8",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "i1kbr8"}
)
irmxfq = Text(
    name="irmxfq",
    content="Manage Tool data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="irmxfq",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "irmxfq"}
)
table_tool_16_col_0 = FieldColumn(label="Source", field=Tool_source)
table_tool_16_col_1 = FieldColumn(label="Version", field=Tool_version)
table_tool_16_col_2 = FieldColumn(label="Name", field=Tool_name)
table_tool_16_col_3 = FieldColumn(label="Licensing", field=Tool_licensing)
table_tool_16 = Table(
    name="table_tool_16",
    title="Tool List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_tool_16_col_0, table_tool_16_col_1, table_tool_16_col_2, table_tool_16_col_3],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-tool-16",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Tool List", "data-source": "e4422346-28c3-44e5-b12b-b0eafe8f9796", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'source', 'label': 'Source', 'columnType': 'field', '_expanded': False}, {'field': 'version', 'label': 'Version', 'columnType': 'field', '_expanded': False}, {'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'licensing', 'label': 'Licensing', 'columnType': 'field', '_expanded': False}, {'field': 'Observation', 'label': 'Observation', 'columnType': 'lookup', 'lookupEntity': 'e17fa351-a73e-4ca5-ab53-0385b5d0c54e', 'lookupField': 'observer', '_expanded': False}], "id": "table-tool-16", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_tool_16_binding_domain = None
if domain_model_ref is not None:
    table_tool_16_binding_domain = domain_model_ref.get_class_by_name("Tool")
if table_tool_16_binding_domain:
    table_tool_16_binding = DataBinding(domain_concept=table_tool_16_binding_domain, name="ToolDataBinding")
else:
    # Domain class 'Tool' not resolved; data binding skipped.
    table_tool_16_binding = None
if table_tool_16_binding:
    table_tool_16.data_binding = table_tool_16_binding
irpj8g = ViewContainer(
    name="irpj8g",
    description="main container",
    view_elements={i1kbr8, irmxfq, table_tool_16},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="irpj8g",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "irpj8g"}
)
irpj8g_layout = Layout(flex="1")
irpj8g.layout = irpj8g_layout
ie8orc = ViewContainer(
    name="ie8orc",
    description=" component",
    view_elements={iqffmf, irpj8g},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="ie8orc",
    display_order=0,
    custom_attributes={"id": "ie8orc"}
)
ie8orc_layout = Layout(layout_type=LayoutType.FLEX)
ie8orc.layout = ie8orc_layout
wrapper_17.view_elements = {ie8orc}


# Screen: wrapper_18
wrapper_18 = Screen(name="wrapper_18", description="LegalRequirement", view_elements=set(), route_path="/legalrequirement", screen_size="Medium")
wrapper_18.component_id = "page-legalrequirement-17"
iwwbaq = Text(
    name="iwwbaq",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="iwwbaq",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "iwwbaq"}
)
isvkcl = Link(
    name="isvkcl",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="isvkcl",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "isvkcl"}
)
isv1ji = Link(
    name="isv1ji",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="isv1ji",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "isv1ji"}
)
i7vlli = Link(
    name="i7vlli",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i7vlli",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "i7vlli"}
)
iv20se = Link(
    name="iv20se",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iv20se",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "iv20se"}
)
ik949y = Link(
    name="ik949y",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ik949y",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "ik949y"}
)
i4r3xi = Link(
    name="i4r3xi",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i4r3xi",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "i4r3xi"}
)
iy5b83 = Link(
    name="iy5b83",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iy5b83",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "iy5b83"}
)
itibik = Link(
    name="itibik",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="itibik",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "itibik"}
)
ilfix1 = Link(
    name="ilfix1",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ilfix1",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "ilfix1"}
)
ijq6q9 = Link(
    name="ijq6q9",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ijq6q9",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "ijq6q9"}
)
ittbfg = Link(
    name="ittbfg",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ittbfg",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "ittbfg"}
)
i4zpab = Link(
    name="i4zpab",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i4zpab",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "i4zpab"}
)
ifjrjm = Link(
    name="ifjrjm",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ifjrjm",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "ifjrjm"}
)
iuwcl9 = Link(
    name="iuwcl9",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iuwcl9",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "iuwcl9"}
)
i8rwp3 = Link(
    name="i8rwp3",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i8rwp3",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "i8rwp3"}
)
i4cgs2 = Link(
    name="i4cgs2",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i4cgs2",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "i4cgs2"}
)
itrj5r = Link(
    name="itrj5r",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="itrj5r",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "itrj5r"}
)
iek5kn = Link(
    name="iek5kn",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iek5kn",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "iek5kn"}
)
iryv1p = ViewContainer(
    name="iryv1p",
    description=" component",
    view_elements={isvkcl, isv1ji, i7vlli, iv20se, ik949y, i4r3xi, iy5b83, itibik, ilfix1, ijq6q9, ittbfg, i4zpab, ifjrjm, iuwcl9, i8rwp3, i4cgs2, itrj5r, iek5kn},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="iryv1p",
    display_order=1,
    custom_attributes={"id": "iryv1p"}
)
iryv1p_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
iryv1p.layout = iryv1p_layout
ieu2t3 = Text(
    name="ieu2t3",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="ieu2t3",
    display_order=2,
    custom_attributes={"id": "ieu2t3"}
)
ia1b6c = ViewContainer(
    name="ia1b6c",
    description="nav container",
    view_elements={iwwbaq, iryv1p, ieu2t3},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="ia1b6c",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "ia1b6c"}
)
ia1b6c_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
ia1b6c.layout = ia1b6c_layout
iwoojh = Text(
    name="iwoojh",
    content="LegalRequirement",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="iwoojh",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "iwoojh"}
)
i2kbit = Text(
    name="i2kbit",
    content="Manage LegalRequirement data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="i2kbit",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "i2kbit"}
)
table_legalrequirement_17_col_0 = FieldColumn(label="Legal Ref", field=LegalRequirement_legal_ref)
table_legalrequirement_17_col_1 = FieldColumn(label="Standard", field=LegalRequirement_standard)
table_legalrequirement_17_col_2 = FieldColumn(label="Principle", field=LegalRequirement_principle)
table_legalrequirement_17 = Table(
    name="table_legalrequirement_17",
    title="LegalRequirement List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_legalrequirement_17_col_0, table_legalrequirement_17_col_1, table_legalrequirement_17_col_2],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-legalrequirement-17",
    display_order=2,
    css_classes=["has-data-binding"],
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "LegalRequirement List", "data-source": "f49d964c-1a1c-4702-b121-44abd8b251cd", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'legal_ref', 'label': 'Legal Ref', 'columnType': 'field', '_expanded': False}, {'field': 'standard', 'label': 'Standard', 'columnType': 'field', '_expanded': False}, {'field': 'principle', 'label': 'Principle', 'columnType': 'field', '_expanded': False}, {'field': 'Project', 'label': 'Project', 'columnType': 'lookup', 'lookupEntity': 'a7736e21-9ef2-4315-9048-68fc0471f98b', 'lookupField': 'name', '_expanded': False}], "id": "table-legalrequirement-17", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_legalrequirement_17_binding_domain = None
if domain_model_ref is not None:
    table_legalrequirement_17_binding_domain = domain_model_ref.get_class_by_name("LegalRequirement")
if table_legalrequirement_17_binding_domain:
    table_legalrequirement_17_binding = DataBinding(domain_concept=table_legalrequirement_17_binding_domain, name="LegalRequirementDataBinding")
else:
    # Domain class 'LegalRequirement' not resolved; data binding skipped.
    table_legalrequirement_17_binding = None
if table_legalrequirement_17_binding:
    table_legalrequirement_17.data_binding = table_legalrequirement_17_binding
ijsd88 = ViewContainer(
    name="ijsd88",
    description="main container",
    view_elements={iwoojh, i2kbit, table_legalrequirement_17},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="ijsd88",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "ijsd88"}
)
ijsd88_layout = Layout(flex="1")
ijsd88.layout = ijsd88_layout
iziavg = ViewContainer(
    name="iziavg",
    description=" component",
    view_elements={ia1b6c, ijsd88},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="iziavg",
    display_order=0,
    custom_attributes={"id": "iziavg"}
)
iziavg_layout = Layout(layout_type=LayoutType.FLEX)
iziavg.layout = iziavg_layout
wrapper_18.view_elements = {iziavg}


# Screen: wrapper_2
wrapper_2 = Screen(name="wrapper_2", description="Metric", view_elements=set(), route_path="/metric", screen_size="Medium")
wrapper_2.component_id = "page-metric-1"
if6ce9 = Text(
    name="if6ce9",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="if6ce9",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "if6ce9"}
)
iu0nn8 = Link(
    name="iu0nn8",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iu0nn8",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "iu0nn8"}
)
iivceb = Link(
    name="iivceb",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iivceb",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "iivceb"}
)
ikr10k = Link(
    name="ikr10k",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ikr10k",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "ikr10k"}
)
ifqqtk = Link(
    name="ifqqtk",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ifqqtk",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "ifqqtk"}
)
ii5vrp = Link(
    name="ii5vrp",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ii5vrp",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "ii5vrp"}
)
idtiex = Link(
    name="idtiex",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="idtiex",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "idtiex"}
)
i4wvkn = Link(
    name="i4wvkn",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i4wvkn",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "i4wvkn"}
)
inteaz = Link(
    name="inteaz",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="inteaz",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "inteaz"}
)
i0mqaz = Link(
    name="i0mqaz",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i0mqaz",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "i0mqaz"}
)
i6vsqf = Link(
    name="i6vsqf",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i6vsqf",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "i6vsqf"}
)
iof3y2 = Link(
    name="iof3y2",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iof3y2",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "iof3y2"}
)
i4ukif = Link(
    name="i4ukif",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i4ukif",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "i4ukif"}
)
i5zz77 = Link(
    name="i5zz77",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i5zz77",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "i5zz77"}
)
i7cmat = Link(
    name="i7cmat",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i7cmat",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "i7cmat"}
)
ia55ie = Link(
    name="ia55ie",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ia55ie",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "ia55ie"}
)
ig2kdg = Link(
    name="ig2kdg",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ig2kdg",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "ig2kdg"}
)
io8m8u = Link(
    name="io8m8u",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="io8m8u",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "io8m8u"}
)
iek7y8 = Link(
    name="iek7y8",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iek7y8",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "iek7y8"}
)
imz3co = ViewContainer(
    name="imz3co",
    description=" component",
    view_elements={iu0nn8, iivceb, ikr10k, ifqqtk, ii5vrp, idtiex, i4wvkn, inteaz, i0mqaz, i6vsqf, iof3y2, i4ukif, i5zz77, i7cmat, ia55ie, ig2kdg, io8m8u, iek7y8},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="imz3co",
    display_order=1,
    custom_attributes={"id": "imz3co"}
)
imz3co_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
imz3co.layout = imz3co_layout
igc8d1 = Text(
    name="igc8d1",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="igc8d1",
    display_order=2,
    custom_attributes={"id": "igc8d1"}
)
i3fsgn = ViewContainer(
    name="i3fsgn",
    description="nav container",
    view_elements={if6ce9, imz3co, igc8d1},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="i3fsgn",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "i3fsgn"}
)
i3fsgn_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
i3fsgn.layout = i3fsgn_layout
il3c1k = Text(
    name="il3c1k",
    content="Metric",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="il3c1k",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "il3c1k"}
)
i1afm8 = Text(
    name="i1afm8",
    content="Manage Metric data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="i1afm8",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "i1afm8"}
)
table_metric_1_col_0 = FieldColumn(label="Name", field=Metric_name)
table_metric_1_col_1 = FieldColumn(label="Description", field=Metric_description)
table_metric_1_col_2_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "category")
table_metric_1_col_2 = LookupColumn(label="Category", path=table_metric_1_col_2_path, field=MetricCategory_name)
table_metric_1_col_3_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "measures")
table_metric_1_col_3 = LookupColumn(label="Measures", path=table_metric_1_col_3_path, field=Measure_value)
table_metric_1_col_4_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "derivedBy")
table_metric_1_col_4 = LookupColumn(label="DerivedBy", path=table_metric_1_col_4_path, field=Derived_expression)
table_metric_1 = Table(
    name="table_metric_1",
    title="Metric List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_metric_1_col_0, table_metric_1_col_1, table_metric_1_col_2, table_metric_1_col_3, table_metric_1_col_4],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-metric-1",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Metric List", "data-source": "d6a622b9-2432-4411-a3f2-5815dff2085e", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}, {'field': 'category', 'label': 'Category', 'columnType': 'lookup', 'lookupEntity': '249e283c-9b00-49a3-a332-7d809cd0bc23', 'lookupField': 'name', '_expanded': False}, {'field': 'measures', 'label': 'Measures', 'columnType': 'lookup', 'lookupEntity': 'a2546a91-1913-4cac-86ac-283c39218a3a', 'lookupField': 'value', '_expanded': False}, {'field': 'derivedBy', 'label': 'DerivedBy', 'columnType': 'lookup', 'lookupEntity': 'c573dd39-569b-4257-af67-e10f88ebdb47', 'lookupField': 'expression', '_expanded': False}], "id": "table-metric-1", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_metric_1_binding_domain = None
if domain_model_ref is not None:
    table_metric_1_binding_domain = domain_model_ref.get_class_by_name("Metric")
if table_metric_1_binding_domain:
    table_metric_1_binding = DataBinding(domain_concept=table_metric_1_binding_domain, name="MetricDataBinding")
else:
    # Domain class 'Metric' not resolved; data binding skipped.
    table_metric_1_binding = None
if table_metric_1_binding:
    table_metric_1.data_binding = table_metric_1_binding
i9japm = ViewContainer(
    name="i9japm",
    description="main container",
    view_elements={il3c1k, i1afm8, table_metric_1},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="i9japm",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "i9japm"}
)
i9japm_layout = Layout(flex="1")
i9japm.layout = i9japm_layout
iirwwn = ViewContainer(
    name="iirwwn",
    description=" component",
    view_elements={i3fsgn, i9japm},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="iirwwn",
    display_order=0,
    custom_attributes={"id": "iirwwn"}
)
iirwwn_layout = Layout(layout_type=LayoutType.FLEX)
iirwwn.layout = iirwwn_layout
wrapper_2.view_elements = {iirwwn}


# Screen: wrapper_3
wrapper_3 = Screen(name="wrapper_3", description="AssessmentElement", view_elements=set(), route_path="/assessmentelement", screen_size="Medium")
wrapper_3.component_id = "page-assessmentelement-2"
if9duj = Text(
    name="if9duj",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="if9duj",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "if9duj"}
)
ig1lpi = Link(
    name="ig1lpi",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ig1lpi",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "ig1lpi"}
)
isoieq = Link(
    name="isoieq",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="isoieq",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "isoieq"}
)
ita5ck = Link(
    name="ita5ck",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ita5ck",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "ita5ck"}
)
i942vi = Link(
    name="i942vi",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i942vi",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "i942vi"}
)
if4nw3 = Link(
    name="if4nw3",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="if4nw3",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "if4nw3"}
)
iz7tix = Link(
    name="iz7tix",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iz7tix",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "iz7tix"}
)
i24imz = Link(
    name="i24imz",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i24imz",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "i24imz"}
)
i5v0xx = Link(
    name="i5v0xx",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i5v0xx",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "i5v0xx"}
)
i0kqyn = Link(
    name="i0kqyn",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i0kqyn",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "i0kqyn"}
)
ix6f82 = Link(
    name="ix6f82",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ix6f82",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "ix6f82"}
)
i83bkk = Link(
    name="i83bkk",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i83bkk",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "i83bkk"}
)
ioompi = Link(
    name="ioompi",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ioompi",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "ioompi"}
)
iozuh7 = Link(
    name="iozuh7",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iozuh7",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "iozuh7"}
)
iw50ac = Link(
    name="iw50ac",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iw50ac",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "iw50ac"}
)
i1azky = Link(
    name="i1azky",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i1azky",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "i1azky"}
)
ika5c9 = Link(
    name="ika5c9",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ika5c9",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "ika5c9"}
)
ih1wwj = Link(
    name="ih1wwj",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ih1wwj",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "ih1wwj"}
)
i2owab = Link(
    name="i2owab",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i2owab",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "i2owab"}
)
ilop2f = ViewContainer(
    name="ilop2f",
    description=" component",
    view_elements={ig1lpi, isoieq, ita5ck, i942vi, if4nw3, iz7tix, i24imz, i5v0xx, i0kqyn, ix6f82, i83bkk, ioompi, iozuh7, iw50ac, i1azky, ika5c9, ih1wwj, i2owab},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="ilop2f",
    display_order=1,
    custom_attributes={"id": "ilop2f"}
)
ilop2f_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
ilop2f.layout = ilop2f_layout
i2b5ng = Text(
    name="i2b5ng",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="i2b5ng",
    display_order=2,
    custom_attributes={"id": "i2b5ng"}
)
ix1bva = ViewContainer(
    name="ix1bva",
    description="nav container",
    view_elements={if9duj, ilop2f, i2b5ng},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="ix1bva",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "ix1bva"}
)
ix1bva_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
ix1bva.layout = ix1bva_layout
ix0fbf = Text(
    name="ix0fbf",
    content="AssessmentElement",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="ix0fbf",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "ix0fbf"}
)
i5p1zq = Text(
    name="i5p1zq",
    content="Manage AssessmentElement data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="i5p1zq",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "i5p1zq"}
)
table_assessmentelement_2_col_0 = FieldColumn(label="Name", field=AssessmentElement_name)
table_assessmentelement_2_col_1 = FieldColumn(label="Description", field=AssessmentElement_description)
table_assessmentelement_2 = Table(
    name="table_assessmentelement_2",
    title="AssessmentElement List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_assessmentelement_2_col_0, table_assessmentelement_2_col_1],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-assessmentelement-2",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "AssessmentElement List", "data-source": "d4ce3767-e639-4fbb-8db1-7dbfa291d31d", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}], "id": "table-assessmentelement-2", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_assessmentelement_2_binding_domain = None
if domain_model_ref is not None:
    table_assessmentelement_2_binding_domain = domain_model_ref.get_class_by_name("AssessmentElement")
if table_assessmentelement_2_binding_domain:
    table_assessmentelement_2_binding = DataBinding(domain_concept=table_assessmentelement_2_binding_domain, name="AssessmentElementDataBinding")
else:
    # Domain class 'AssessmentElement' not resolved; data binding skipped.
    table_assessmentelement_2_binding = None
if table_assessmentelement_2_binding:
    table_assessmentelement_2.data_binding = table_assessmentelement_2_binding
in54b7 = ViewContainer(
    name="in54b7",
    description="main container",
    view_elements={ix0fbf, i5p1zq, table_assessmentelement_2},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="in54b7",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "in54b7"}
)
in54b7_layout = Layout(flex="1")
in54b7.layout = in54b7_layout
irjlih = ViewContainer(
    name="irjlih",
    description=" component",
    view_elements={ix1bva, in54b7},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="irjlih",
    display_order=0,
    custom_attributes={"id": "irjlih"}
)
irjlih_layout = Layout(layout_type=LayoutType.FLEX)
irjlih.layout = irjlih_layout
wrapper_3.view_elements = {irjlih}


# Screen: wrapper_4
wrapper_4 = Screen(name="wrapper_4", description="Element", view_elements=set(), route_path="/element", screen_size="Medium")
wrapper_4.component_id = "page-element-3"
ig1sxj = Text(
    name="ig1sxj",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="ig1sxj",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "ig1sxj"}
)
i7m3yk = Link(
    name="i7m3yk",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i7m3yk",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "i7m3yk"}
)
ivqttr = Link(
    name="ivqttr",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ivqttr",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "ivqttr"}
)
itc9fi = Link(
    name="itc9fi",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="itc9fi",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "itc9fi"}
)
iussdk = Link(
    name="iussdk",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iussdk",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "iussdk"}
)
ifir5k = Link(
    name="ifir5k",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ifir5k",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "ifir5k"}
)
iszbcb = Link(
    name="iszbcb",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iszbcb",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "iszbcb"}
)
iu5igl = Link(
    name="iu5igl",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iu5igl",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "iu5igl"}
)
iqg56j = Link(
    name="iqg56j",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iqg56j",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "iqg56j"}
)
iltgxf = Link(
    name="iltgxf",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iltgxf",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "iltgxf"}
)
ib6xc6 = Link(
    name="ib6xc6",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ib6xc6",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "ib6xc6"}
)
ihijro = Link(
    name="ihijro",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ihijro",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "ihijro"}
)
ina9bq = Link(
    name="ina9bq",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ina9bq",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "ina9bq"}
)
izh44d = Link(
    name="izh44d",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="izh44d",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "izh44d"}
)
is9agd = Link(
    name="is9agd",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="is9agd",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "is9agd"}
)
inabtp = Link(
    name="inabtp",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="inabtp",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "inabtp"}
)
itxl8n = Link(
    name="itxl8n",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="itxl8n",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "itxl8n"}
)
inelgm = Link(
    name="inelgm",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="inelgm",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "inelgm"}
)
ir3wpr = Link(
    name="ir3wpr",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ir3wpr",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "ir3wpr"}
)
ilwg5g = ViewContainer(
    name="ilwg5g",
    description=" component",
    view_elements={i7m3yk, ivqttr, itc9fi, iussdk, ifir5k, iszbcb, iu5igl, iqg56j, iltgxf, ib6xc6, ihijro, ina9bq, izh44d, is9agd, inabtp, itxl8n, inelgm, ir3wpr},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="ilwg5g",
    display_order=1,
    custom_attributes={"id": "ilwg5g"}
)
ilwg5g_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
ilwg5g.layout = ilwg5g_layout
iw9zcv = Text(
    name="iw9zcv",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="iw9zcv",
    display_order=2,
    custom_attributes={"id": "iw9zcv"}
)
ioxy2b = ViewContainer(
    name="ioxy2b",
    description="nav container",
    view_elements={ig1sxj, ilwg5g, iw9zcv},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="ioxy2b",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "ioxy2b"}
)
ioxy2b_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
ioxy2b.layout = ioxy2b_layout
i7cpef = Text(
    name="i7cpef",
    content="Element",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="i7cpef",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "i7cpef"}
)
iee682 = Text(
    name="iee682",
    content="Manage Element data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="iee682",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "iee682"}
)
table_element_3_col_0 = FieldColumn(label="Name", field=Element_name)
table_element_3_col_1 = FieldColumn(label="Description", field=Element_description)
table_element_3_col_2_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "project")
table_element_3_col_2 = LookupColumn(label="Project", path=table_element_3_col_2_path, field=Project_name)
table_element_3_col_3_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "evalu")
table_element_3_col_3 = LookupColumn(label="Evalu", path=table_element_3_col_3_path, field=Evaluation_status)
table_element_3_col_4_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "eval")
table_element_3_col_4 = LookupColumn(label="Eval", path=table_element_3_col_4_path, field=Evaluation_status)
table_element_3 = Table(
    name="table_element_3",
    title="Element List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_element_3_col_0, table_element_3_col_1, table_element_3_col_2, table_element_3_col_3, table_element_3_col_4],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-element-3",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Element List", "data-source": "aa6d1e4d-02bd-4b15-82b7-5f48964c5001", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}, {'field': 'Measure', 'label': 'Measure', 'columnType': 'lookup', 'lookupEntity': 'a2546a91-1913-4cac-86ac-283c39218a3a', 'lookupField': 'value', '_expanded': False}, {'field': 'project', 'label': 'Project', 'columnType': 'lookup', 'lookupEntity': 'a7736e21-9ef2-4315-9048-68fc0471f98b', 'lookupField': 'name', '_expanded': False}, {'field': 'evalu', 'label': 'Evalu', 'columnType': 'lookup', 'lookupEntity': '8efefcb2-fee3-4dfe-9209-5b717238c726', 'lookupField': 'status', '_expanded': False}, {'field': 'eval', 'label': 'Eval', 'columnType': 'lookup', 'lookupEntity': '8efefcb2-fee3-4dfe-9209-5b717238c726', 'lookupField': 'status', '_expanded': False}], "id": "table-element-3", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_element_3_binding_domain = None
if domain_model_ref is not None:
    table_element_3_binding_domain = domain_model_ref.get_class_by_name("Element")
if table_element_3_binding_domain:
    table_element_3_binding = DataBinding(domain_concept=table_element_3_binding_domain, name="ElementDataBinding")
else:
    # Domain class 'Element' not resolved; data binding skipped.
    table_element_3_binding = None
if table_element_3_binding:
    table_element_3.data_binding = table_element_3_binding
ijklhb = ViewContainer(
    name="ijklhb",
    description="main container",
    view_elements={i7cpef, iee682, table_element_3},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="ijklhb",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "ijklhb"}
)
ijklhb_layout = Layout(flex="1")
ijklhb.layout = ijklhb_layout
irkc3e = ViewContainer(
    name="irkc3e",
    description=" component",
    view_elements={ioxy2b, ijklhb},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="irkc3e",
    display_order=0,
    custom_attributes={"id": "irkc3e"}
)
irkc3e_layout = Layout(layout_type=LayoutType.FLEX)
irkc3e.layout = irkc3e_layout
wrapper_4.view_elements = {irkc3e}


# Screen: wrapper_5
wrapper_5 = Screen(name="wrapper_5", description="Measure", view_elements=set(), route_path="/measure", screen_size="Medium")
wrapper_5.component_id = "page-measure-4"
i1uhh8 = Text(
    name="i1uhh8",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="i1uhh8",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "i1uhh8"}
)
i8quaw = Link(
    name="i8quaw",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i8quaw",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "i8quaw"}
)
il5ue3 = Link(
    name="il5ue3",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="il5ue3",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "il5ue3"}
)
i1kgb1 = Link(
    name="i1kgb1",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i1kgb1",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "i1kgb1"}
)
ifc21w = Link(
    name="ifc21w",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ifc21w",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "ifc21w"}
)
iqg7qw = Link(
    name="iqg7qw",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iqg7qw",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "iqg7qw"}
)
ipq8il = Link(
    name="ipq8il",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ipq8il",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "ipq8il"}
)
ij40dx = Link(
    name="ij40dx",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ij40dx",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "ij40dx"}
)
ibuqz5 = Link(
    name="ibuqz5",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ibuqz5",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "ibuqz5"}
)
imdtnl = Link(
    name="imdtnl",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="imdtnl",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "imdtnl"}
)
ink291 = Link(
    name="ink291",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ink291",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "ink291"}
)
i81phg = Link(
    name="i81phg",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i81phg",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "i81phg"}
)
itvd96 = Link(
    name="itvd96",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="itvd96",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "itvd96"}
)
ibzg5s = Link(
    name="ibzg5s",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ibzg5s",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "ibzg5s"}
)
irj00k = Link(
    name="irj00k",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="irj00k",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "irj00k"}
)
ioscnp = Link(
    name="ioscnp",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ioscnp",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "ioscnp"}
)
ikp6k6 = Link(
    name="ikp6k6",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ikp6k6",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "ikp6k6"}
)
id68cs = Link(
    name="id68cs",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="id68cs",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "id68cs"}
)
iwybw1 = Link(
    name="iwybw1",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iwybw1",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "iwybw1"}
)
ieg5fm = ViewContainer(
    name="ieg5fm",
    description=" component",
    view_elements={i8quaw, il5ue3, i1kgb1, ifc21w, iqg7qw, ipq8il, ij40dx, ibuqz5, imdtnl, ink291, i81phg, itvd96, ibzg5s, irj00k, ioscnp, ikp6k6, id68cs, iwybw1},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="ieg5fm",
    display_order=1,
    custom_attributes={"id": "ieg5fm"}
)
ieg5fm_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
ieg5fm.layout = ieg5fm_layout
ifkfpr = Text(
    name="ifkfpr",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="ifkfpr",
    display_order=2,
    custom_attributes={"id": "ifkfpr"}
)
igkbly = ViewContainer(
    name="igkbly",
    description="nav container",
    view_elements={i1uhh8, ieg5fm, ifkfpr},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="igkbly",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "igkbly"}
)
igkbly_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
igkbly.layout = igkbly_layout
io7ev9 = Text(
    name="io7ev9",
    content="Measure",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="io7ev9",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "io7ev9"}
)
i0f412 = Text(
    name="i0f412",
    content="Manage Measure data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="i0f412",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "i0f412"}
)
table_measure_4_col_0 = FieldColumn(label="Value", field=Measure_value)
table_measure_4_col_1 = FieldColumn(label="Error", field=Measure_error)
table_measure_4_col_2 = FieldColumn(label="Uncertainty", field=Measure_uncertainty)
table_measure_4_col_3 = FieldColumn(label="Unit", field=Measure_unit)
table_measure_4_col_4_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "measurand")
table_measure_4_col_4 = LookupColumn(label="Measurand", path=table_measure_4_col_4_path, field=Element_name)
table_measure_4_col_5_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "metric")
table_measure_4_col_5 = LookupColumn(label="Metric", path=table_measure_4_col_5_path, field=Metric_name)
table_measure_4_col_6_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "observation")
table_measure_4_col_6 = LookupColumn(label="Observation", path=table_measure_4_col_6_path, field=Observation_observer)
table_measure_4 = Table(
    name="table_measure_4",
    title="Measure List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_measure_4_col_0, table_measure_4_col_1, table_measure_4_col_2, table_measure_4_col_3, table_measure_4_col_4, table_measure_4_col_5, table_measure_4_col_6],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-measure-4",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Measure List", "data-source": "a2546a91-1913-4cac-86ac-283c39218a3a", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'value', 'label': 'Value', 'columnType': 'field', '_expanded': False}, {'field': 'error', 'label': 'Error', 'columnType': 'field', '_expanded': False}, {'field': 'uncertainty', 'label': 'Uncertainty', 'columnType': 'field', '_expanded': False}, {'field': 'unit', 'label': 'Unit', 'columnType': 'field', '_expanded': False}, {'field': 'measurand', 'label': 'Measurand', 'columnType': 'lookup', 'lookupEntity': 'aa6d1e4d-02bd-4b15-82b7-5f48964c5001', 'lookupField': 'name', '_expanded': False}, {'field': 'metric', 'label': 'Metric', 'columnType': 'lookup', 'lookupEntity': 'd6a622b9-2432-4411-a3f2-5815dff2085e', 'lookupField': 'name', '_expanded': False}, {'field': 'observation', 'label': 'Observation', 'columnType': 'lookup', 'lookupEntity': 'e17fa351-a73e-4ca5-ab53-0385b5d0c54e', 'lookupField': 'observer', '_expanded': False}], "id": "table-measure-4", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_measure_4_binding_domain = None
if domain_model_ref is not None:
    table_measure_4_binding_domain = domain_model_ref.get_class_by_name("Measure")
if table_measure_4_binding_domain:
    table_measure_4_binding = DataBinding(domain_concept=table_measure_4_binding_domain, name="MeasureDataBinding")
else:
    # Domain class 'Measure' not resolved; data binding skipped.
    table_measure_4_binding = None
if table_measure_4_binding:
    table_measure_4.data_binding = table_measure_4_binding
ih3tn5 = ViewContainer(
    name="ih3tn5",
    description="main container",
    view_elements={io7ev9, i0f412, table_measure_4},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="ih3tn5",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "ih3tn5"}
)
ih3tn5_layout = Layout(flex="1")
ih3tn5.layout = ih3tn5_layout
iwfmkl = ViewContainer(
    name="iwfmkl",
    description=" component",
    view_elements={igkbly, ih3tn5},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="iwfmkl",
    display_order=0,
    custom_attributes={"id": "iwfmkl"}
)
iwfmkl_layout = Layout(layout_type=LayoutType.FLEX)
iwfmkl.layout = iwfmkl_layout
wrapper_5.view_elements = {iwfmkl}


# Screen: wrapper_6
wrapper_6 = Screen(name="wrapper_6", description="Observation", view_elements=set(), route_path="/observation", screen_size="Medium")
wrapper_6.component_id = "page-observation-5"
iilm2k = Text(
    name="iilm2k",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="iilm2k",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "iilm2k"}
)
irfraf = Link(
    name="irfraf",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="irfraf",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "irfraf"}
)
ifzifi = Link(
    name="ifzifi",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ifzifi",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "ifzifi"}
)
ih79uh = Link(
    name="ih79uh",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ih79uh",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "ih79uh"}
)
i6q8br = Link(
    name="i6q8br",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i6q8br",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "i6q8br"}
)
ifqidp = Link(
    name="ifqidp",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ifqidp",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "ifqidp"}
)
ig75sb = Link(
    name="ig75sb",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ig75sb",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "ig75sb"}
)
iyjmvt = Link(
    name="iyjmvt",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iyjmvt",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "iyjmvt"}
)
icdypf = Link(
    name="icdypf",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="icdypf",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "icdypf"}
)
i16bwa = Link(
    name="i16bwa",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i16bwa",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "i16bwa"}
)
i03fa9 = Link(
    name="i03fa9",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i03fa9",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "i03fa9"}
)
ikoxrh = Link(
    name="ikoxrh",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ikoxrh",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "ikoxrh"}
)
ig559p = Link(
    name="ig559p",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ig559p",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "ig559p"}
)
if69w4 = Link(
    name="if69w4",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="if69w4",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "if69w4"}
)
ih1gwx = Link(
    name="ih1gwx",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ih1gwx",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "ih1gwx"}
)
i5ygke = Link(
    name="i5ygke",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i5ygke",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "i5ygke"}
)
iovck2 = Link(
    name="iovck2",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iovck2",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "iovck2"}
)
i7uieo = Link(
    name="i7uieo",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i7uieo",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "i7uieo"}
)
i2yukl = Link(
    name="i2yukl",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i2yukl",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "i2yukl"}
)
ify7tn = ViewContainer(
    name="ify7tn",
    description=" component",
    view_elements={irfraf, ifzifi, ih79uh, i6q8br, ifqidp, ig75sb, iyjmvt, icdypf, i16bwa, i03fa9, ikoxrh, ig559p, if69w4, ih1gwx, i5ygke, iovck2, i7uieo, i2yukl},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="ify7tn",
    display_order=1,
    custom_attributes={"id": "ify7tn"}
)
ify7tn_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
ify7tn.layout = ify7tn_layout
ihetw8 = Text(
    name="ihetw8",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="ihetw8",
    display_order=2,
    custom_attributes={"id": "ihetw8"}
)
ioh9or = ViewContainer(
    name="ioh9or",
    description="nav container",
    view_elements={iilm2k, ify7tn, ihetw8},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="ioh9or",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "ioh9or"}
)
ioh9or_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
ioh9or.layout = ioh9or_layout
izvp3w = Text(
    name="izvp3w",
    content="Observation",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="izvp3w",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "izvp3w"}
)
iv7dlp = Text(
    name="iv7dlp",
    content="Manage Observation data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="iv7dlp",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "iv7dlp"}
)
table_observation_5_col_0 = FieldColumn(label="Observer", field=Observation_observer)
table_observation_5_col_1 = FieldColumn(label="WhenObserved", field=Observation_whenObserved)
table_observation_5_col_2 = FieldColumn(label="Name", field=Observation_name)
table_observation_5_col_3 = FieldColumn(label="Description", field=Observation_description)
table_observation_5_col_4_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "measures")
table_observation_5_col_4 = LookupColumn(label="Measures", path=table_observation_5_col_4_path, field=Measure_value)
table_observation_5_col_5_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "eval")
table_observation_5_col_5 = LookupColumn(label="Eval", path=table_observation_5_col_5_path, field=Evaluation_status)
table_observation_5_col_6_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "tool")
table_observation_5_col_6 = LookupColumn(label="Tool", path=table_observation_5_col_6_path, field=Tool_source)
table_observation_5_col_7_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "dataset")
table_observation_5_col_7 = LookupColumn(label="Dataset", path=table_observation_5_col_7_path, field=Dataset_source)
table_observation_5 = Table(
    name="table_observation_5",
    title="Observation List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_observation_5_col_0, table_observation_5_col_1, table_observation_5_col_2, table_observation_5_col_3, table_observation_5_col_4, table_observation_5_col_5, table_observation_5_col_6, table_observation_5_col_7],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-observation-5",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Observation List", "data-source": "e17fa351-a73e-4ca5-ab53-0385b5d0c54e", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'observer', 'label': 'Observer', 'columnType': 'field', '_expanded': False}, {'field': 'whenObserved', 'label': 'WhenObserved', 'columnType': 'field', '_expanded': False}, {'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}, {'field': 'measures', 'label': 'Measures', 'columnType': 'lookup', 'lookupEntity': 'a2546a91-1913-4cac-86ac-283c39218a3a', 'lookupField': 'value', '_expanded': False}, {'field': 'eval', 'label': 'Eval', 'columnType': 'lookup', 'lookupEntity': '8efefcb2-fee3-4dfe-9209-5b717238c726', 'lookupField': 'status', '_expanded': False}, {'field': 'tool', 'label': 'Tool', 'columnType': 'lookup', 'lookupEntity': 'e4422346-28c3-44e5-b12b-b0eafe8f9796', 'lookupField': 'source', '_expanded': False}, {'field': 'dataset', 'label': 'Dataset', 'columnType': 'lookup', 'lookupEntity': 'b910ce24-f2bd-40de-b141-ce2956087223', 'lookupField': 'source', '_expanded': False}], "id": "table-observation-5", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_observation_5_binding_domain = None
if domain_model_ref is not None:
    table_observation_5_binding_domain = domain_model_ref.get_class_by_name("Observation")
if table_observation_5_binding_domain:
    table_observation_5_binding = DataBinding(domain_concept=table_observation_5_binding_domain, name="ObservationDataBinding")
else:
    # Domain class 'Observation' not resolved; data binding skipped.
    table_observation_5_binding = None
if table_observation_5_binding:
    table_observation_5.data_binding = table_observation_5_binding
i5rneq = ViewContainer(
    name="i5rneq",
    description="main container",
    view_elements={izvp3w, iv7dlp, table_observation_5},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="i5rneq",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "i5rneq"}
)
i5rneq_layout = Layout(flex="1")
i5rneq.layout = i5rneq_layout
ikyeu9 = ViewContainer(
    name="ikyeu9",
    description=" component",
    view_elements={ioh9or, i5rneq},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="ikyeu9",
    display_order=0,
    custom_attributes={"id": "ikyeu9"}
)
ikyeu9_layout = Layout(layout_type=LayoutType.FLEX)
ikyeu9.layout = ikyeu9_layout
wrapper_6.view_elements = {ikyeu9}


# Screen: wrapper_7
wrapper_7 = Screen(name="wrapper_7", description="Evaluation", view_elements=set(), route_path="/evaluation", screen_size="Medium")
wrapper_7.component_id = "page-evaluation-6"
i6ox6i = Text(
    name="i6ox6i",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="i6ox6i",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "i6ox6i"}
)
i5j01t = Link(
    name="i5j01t",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i5j01t",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "i5j01t"}
)
irp2sf = Link(
    name="irp2sf",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="irp2sf",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "irp2sf"}
)
i2issk = Link(
    name="i2issk",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i2issk",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "i2issk"}
)
ilypwr = Link(
    name="ilypwr",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ilypwr",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "ilypwr"}
)
i3cfdh = Link(
    name="i3cfdh",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i3cfdh",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "i3cfdh"}
)
isqx2l = Link(
    name="isqx2l",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="isqx2l",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "isqx2l"}
)
io5f02 = Link(
    name="io5f02",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="io5f02",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "io5f02"}
)
icpmlk = Link(
    name="icpmlk",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="icpmlk",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "icpmlk"}
)
ibwc1b = Link(
    name="ibwc1b",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ibwc1b",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "ibwc1b"}
)
itokh1 = Link(
    name="itokh1",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="itokh1",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "itokh1"}
)
i01tnr = Link(
    name="i01tnr",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i01tnr",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "i01tnr"}
)
ivlcqy = Link(
    name="ivlcqy",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ivlcqy",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "ivlcqy"}
)
iohe8r = Link(
    name="iohe8r",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iohe8r",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "iohe8r"}
)
i3lh81 = Link(
    name="i3lh81",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i3lh81",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "i3lh81"}
)
iriqet = Link(
    name="iriqet",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iriqet",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "iriqet"}
)
igtait = Link(
    name="igtait",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="igtait",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "igtait"}
)
it6t3g = Link(
    name="it6t3g",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="it6t3g",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "it6t3g"}
)
iqfnkc = Link(
    name="iqfnkc",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iqfnkc",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "iqfnkc"}
)
ilttqp = ViewContainer(
    name="ilttqp",
    description=" component",
    view_elements={i5j01t, irp2sf, i2issk, ilypwr, i3cfdh, isqx2l, io5f02, icpmlk, ibwc1b, itokh1, i01tnr, ivlcqy, iohe8r, i3lh81, iriqet, igtait, it6t3g, iqfnkc},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="ilttqp",
    display_order=1,
    custom_attributes={"id": "ilttqp"}
)
ilttqp_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
ilttqp.layout = ilttqp_layout
isq364 = Text(
    name="isq364",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="isq364",
    display_order=2,
    custom_attributes={"id": "isq364"}
)
ikwd8l = ViewContainer(
    name="ikwd8l",
    description="nav container",
    view_elements={i6ox6i, ilttqp, isq364},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="ikwd8l",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "ikwd8l"}
)
ikwd8l_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
ikwd8l.layout = ikwd8l_layout
iovhhl = Text(
    name="iovhhl",
    content="Evaluation",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="iovhhl",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "iovhhl"}
)
ixytty = Text(
    name="ixytty",
    content="Manage Evaluation data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="ixytty",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "ixytty"}
)
table_evaluation_6_col_0 = FieldColumn(label="Status", field=Evaluation_status)
table_evaluation_6_col_1_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "project")
table_evaluation_6_col_1 = LookupColumn(label="Project", path=table_evaluation_6_col_1_path, field=Project_name)
table_evaluation_6_col_2_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "evaluates")
table_evaluation_6_col_2 = LookupColumn(label="Evaluates", path=table_evaluation_6_col_2_path, field=Element_name)
table_evaluation_6_col_3_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "observations")
table_evaluation_6_col_3 = LookupColumn(label="Observations", path=table_evaluation_6_col_3_path, field=Observation_observer)
table_evaluation_6_col_4_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "config")
table_evaluation_6_col_4 = LookupColumn(label="Config", path=table_evaluation_6_col_4_path, field=Configuration_name)
table_evaluation_6_col_5_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "ref")
table_evaluation_6_col_5 = LookupColumn(label="Ref", path=table_evaluation_6_col_5_path, field=Element_name)
table_evaluation_6 = Table(
    name="table_evaluation_6",
    title="Evaluation List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_evaluation_6_col_0, table_evaluation_6_col_1, table_evaluation_6_col_2, table_evaluation_6_col_3, table_evaluation_6_col_4, table_evaluation_6_col_5],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-evaluation-6",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Evaluation List", "data-source": "8efefcb2-fee3-4dfe-9209-5b717238c726", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'status', 'label': 'Status', 'columnType': 'field', '_expanded': False}, {'field': 'project', 'label': 'Project', 'columnType': 'lookup', 'lookupEntity': 'a7736e21-9ef2-4315-9048-68fc0471f98b', 'lookupField': 'name', '_expanded': False}, {'field': 'evaluates', 'label': 'Evaluates', 'columnType': 'lookup', 'lookupEntity': 'aa6d1e4d-02bd-4b15-82b7-5f48964c5001', 'lookupField': 'name', '_expanded': False}, {'field': 'observations', 'label': 'Observations', 'columnType': 'lookup', 'lookupEntity': 'e17fa351-a73e-4ca5-ab53-0385b5d0c54e', 'lookupField': 'observer', '_expanded': False}, {'field': 'config', 'label': 'Config', 'columnType': 'lookup', 'lookupEntity': '4f3975e3-27d7-425e-b426-73488df10408', 'lookupField': 'name', '_expanded': False}, {'field': 'ref', 'label': 'Ref', 'columnType': 'lookup', 'lookupEntity': 'aa6d1e4d-02bd-4b15-82b7-5f48964c5001', 'lookupField': 'name', '_expanded': False}], "id": "table-evaluation-6", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_evaluation_6_binding_domain = None
if domain_model_ref is not None:
    table_evaluation_6_binding_domain = domain_model_ref.get_class_by_name("Evaluation")
if table_evaluation_6_binding_domain:
    table_evaluation_6_binding = DataBinding(domain_concept=table_evaluation_6_binding_domain, name="EvaluationDataBinding")
else:
    # Domain class 'Evaluation' not resolved; data binding skipped.
    table_evaluation_6_binding = None
if table_evaluation_6_binding:
    table_evaluation_6.data_binding = table_evaluation_6_binding
ikg2ed = ViewContainer(
    name="ikg2ed",
    description="main container",
    view_elements={iovhhl, ixytty, table_evaluation_6},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="ikg2ed",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "ikg2ed"}
)
ikg2ed_layout = Layout(flex="1")
ikg2ed.layout = ikg2ed_layout
ipq2rj = ViewContainer(
    name="ipq2rj",
    description=" component",
    view_elements={ikwd8l, ikg2ed},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="ipq2rj",
    display_order=0,
    custom_attributes={"id": "ipq2rj"}
)
ipq2rj_layout = Layout(layout_type=LayoutType.FLEX)
ipq2rj.layout = ipq2rj_layout
wrapper_7.view_elements = {ipq2rj}


# Screen: wrapper_8
wrapper_8 = Screen(name="wrapper_8", description="Direct", view_elements=set(), route_path="/direct", screen_size="Medium")
wrapper_8.component_id = "page-direct-7"
isy2tk = Text(
    name="isy2tk",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="isy2tk",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "isy2tk"}
)
ixekwn = Link(
    name="ixekwn",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ixekwn",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "ixekwn"}
)
icagl8 = Link(
    name="icagl8",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="icagl8",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "icagl8"}
)
i0qdnt = Link(
    name="i0qdnt",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i0qdnt",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "i0qdnt"}
)
ic0kg1 = Link(
    name="ic0kg1",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ic0kg1",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "ic0kg1"}
)
i0iyh4 = Link(
    name="i0iyh4",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i0iyh4",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "i0iyh4"}
)
igun9b = Link(
    name="igun9b",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="igun9b",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "igun9b"}
)
iwwbo7 = Link(
    name="iwwbo7",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iwwbo7",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "iwwbo7"}
)
izml51 = Link(
    name="izml51",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="izml51",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "izml51"}
)
iombkf = Link(
    name="iombkf",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iombkf",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "iombkf"}
)
i442c5 = Link(
    name="i442c5",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i442c5",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "i442c5"}
)
izm3ff = Link(
    name="izm3ff",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="izm3ff",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "izm3ff"}
)
i02d1k = Link(
    name="i02d1k",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i02d1k",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "i02d1k"}
)
i61ae4 = Link(
    name="i61ae4",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i61ae4",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "i61ae4"}
)
iv10u8 = Link(
    name="iv10u8",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iv10u8",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "iv10u8"}
)
iizelj = Link(
    name="iizelj",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iizelj",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "iizelj"}
)
ibxaeh = Link(
    name="ibxaeh",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ibxaeh",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "ibxaeh"}
)
imd8ci = Link(
    name="imd8ci",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="imd8ci",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "imd8ci"}
)
ikcw46 = Link(
    name="ikcw46",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ikcw46",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "ikcw46"}
)
i7lbz6 = ViewContainer(
    name="i7lbz6",
    description=" component",
    view_elements={ixekwn, icagl8, i0qdnt, ic0kg1, i0iyh4, igun9b, iwwbo7, izml51, iombkf, i442c5, izm3ff, i02d1k, i61ae4, iv10u8, iizelj, ibxaeh, imd8ci, ikcw46},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="i7lbz6",
    display_order=1,
    custom_attributes={"id": "i7lbz6"}
)
i7lbz6_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
i7lbz6.layout = i7lbz6_layout
i13kn1 = Text(
    name="i13kn1",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="i13kn1",
    display_order=2,
    custom_attributes={"id": "i13kn1"}
)
ig2zkk = ViewContainer(
    name="ig2zkk",
    description="nav container",
    view_elements={isy2tk, i7lbz6, i13kn1},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="ig2zkk",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "ig2zkk"}
)
ig2zkk_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
ig2zkk.layout = ig2zkk_layout
idkya2 = Text(
    name="idkya2",
    content="Direct",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="idkya2",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "idkya2"}
)
ipodwa = Text(
    name="ipodwa",
    content="Manage Direct data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="ipodwa",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "ipodwa"}
)
table_direct_7_col_0 = FieldColumn(label="Name", field=Direct_name)
table_direct_7_col_1 = FieldColumn(label="Description", field=Direct_description)
table_direct_7_col_2_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "category")
table_direct_7_col_2 = LookupColumn(label="Category", path=table_direct_7_col_2_path, field=MetricCategory_name)
table_direct_7_col_3_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "measures")
table_direct_7_col_3 = LookupColumn(label="Measures", path=table_direct_7_col_3_path, field=Measure_value)
table_direct_7_col_4_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "derivedBy")
table_direct_7_col_4 = LookupColumn(label="DerivedBy", path=table_direct_7_col_4_path, field=Derived_expression)
table_direct_7 = Table(
    name="table_direct_7",
    title="Direct List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_direct_7_col_0, table_direct_7_col_1, table_direct_7_col_2, table_direct_7_col_3, table_direct_7_col_4],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-direct-7",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Direct List", "data-source": "5803298a-e208-4aae-88a1-8c340e8d058e", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}, {'field': 'category', 'label': 'Category', 'columnType': 'lookup', 'lookupEntity': '249e283c-9b00-49a3-a332-7d809cd0bc23', 'lookupField': 'name', '_expanded': False}, {'field': 'measures', 'label': 'Measures', 'columnType': 'lookup', 'lookupEntity': 'a2546a91-1913-4cac-86ac-283c39218a3a', 'lookupField': 'value', '_expanded': False}, {'field': 'derivedBy', 'label': 'DerivedBy', 'columnType': 'lookup', 'lookupEntity': 'c573dd39-569b-4257-af67-e10f88ebdb47', 'lookupField': 'expression', '_expanded': False}], "id": "table-direct-7", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_direct_7_binding_domain = None
if domain_model_ref is not None:
    table_direct_7_binding_domain = domain_model_ref.get_class_by_name("Direct")
if table_direct_7_binding_domain:
    table_direct_7_binding = DataBinding(domain_concept=table_direct_7_binding_domain, name="DirectDataBinding")
else:
    # Domain class 'Direct' not resolved; data binding skipped.
    table_direct_7_binding = None
if table_direct_7_binding:
    table_direct_7.data_binding = table_direct_7_binding
iswykz = ViewContainer(
    name="iswykz",
    description="main container",
    view_elements={idkya2, ipodwa, table_direct_7},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="iswykz",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "iswykz"}
)
iswykz_layout = Layout(flex="1")
iswykz.layout = iswykz_layout
i9ldhl = ViewContainer(
    name="i9ldhl",
    description=" component",
    view_elements={ig2zkk, iswykz},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="i9ldhl",
    display_order=0,
    custom_attributes={"id": "i9ldhl"}
)
i9ldhl_layout = Layout(layout_type=LayoutType.FLEX)
i9ldhl.layout = i9ldhl_layout
wrapper_8.view_elements = {i9ldhl}


# Screen: wrapper_9
wrapper_9 = Screen(name="wrapper_9", description="Derived", view_elements=set(), route_path="/derived", screen_size="Medium")
wrapper_9.component_id = "page-derived-8"
iliy51 = Text(
    name="iliy51",
    content="BESSER",
    description="Text element",
    styling=Styling(size=Size(font_size="24px", font_weight="bold", margin_top="0", margin_bottom="30px"), color=Color(color_palette="default")),
    component_id="iliy51",
    tag_name="h2",
    display_order=0,
    custom_attributes={"id": "iliy51"}
)
i2g0om = Link(
    name="i2g0om",
    description="Link element",
    label="MetricCategory",
    url="/metriccategory",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i2g0om",
    tag_name="a",
    display_order=0,
    custom_attributes={"href": "/metriccategory", "id": "i2g0om"}
)
ihuxi3 = Link(
    name="ihuxi3",
    description="Link element",
    label="Metric",
    url="/metric",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ihuxi3",
    tag_name="a",
    display_order=1,
    custom_attributes={"href": "/metric", "id": "ihuxi3"}
)
ih16uq = Link(
    name="ih16uq",
    description="Link element",
    label="AssessmentElement",
    url="/assessmentelement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ih16uq",
    tag_name="a",
    display_order=2,
    custom_attributes={"href": "/assessmentelement", "id": "ih16uq"}
)
i95d6u = Link(
    name="i95d6u",
    description="Link element",
    label="Element",
    url="/element",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i95d6u",
    tag_name="a",
    display_order=3,
    custom_attributes={"href": "/element", "id": "i95d6u"}
)
i944gg = Link(
    name="i944gg",
    description="Link element",
    label="Measure",
    url="/measure",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i944gg",
    tag_name="a",
    display_order=4,
    custom_attributes={"href": "/measure", "id": "i944gg"}
)
i69rmf = Link(
    name="i69rmf",
    description="Link element",
    label="Observation",
    url="/observation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i69rmf",
    tag_name="a",
    display_order=5,
    custom_attributes={"href": "/observation", "id": "i69rmf"}
)
ie5car = Link(
    name="ie5car",
    description="Link element",
    label="Evaluation",
    url="/evaluation",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ie5car",
    tag_name="a",
    display_order=6,
    custom_attributes={"href": "/evaluation", "id": "ie5car"}
)
inr715 = Link(
    name="inr715",
    description="Link element",
    label="Direct",
    url="/direct",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="inr715",
    tag_name="a",
    display_order=7,
    custom_attributes={"href": "/direct", "id": "inr715"}
)
ii00vd = Link(
    name="ii00vd",
    description="Link element",
    label="Derived",
    url="/derived",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="rgba(255,255,255,0.2)", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ii00vd",
    tag_name="a",
    display_order=8,
    custom_attributes={"href": "/derived", "id": "ii00vd"}
)
iqt91z = Link(
    name="iqt91z",
    description="Link element",
    label="Model",
    url="/model",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iqt91z",
    tag_name="a",
    display_order=9,
    custom_attributes={"href": "/model", "id": "iqt91z"}
)
iz47xq = Link(
    name="iz47xq",
    description="Link element",
    label="Project",
    url="/project",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="iz47xq",
    tag_name="a",
    display_order=10,
    custom_attributes={"href": "/project", "id": "iz47xq"}
)
ijypwc = Link(
    name="ijypwc",
    description="Link element",
    label="Dataset",
    url="/dataset",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ijypwc",
    tag_name="a",
    display_order=11,
    custom_attributes={"href": "/dataset", "id": "ijypwc"}
)
i4d9bp = Link(
    name="i4d9bp",
    description="Link element",
    label="Datashape",
    url="/datashape",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i4d9bp",
    tag_name="a",
    display_order=12,
    custom_attributes={"href": "/datashape", "id": "i4d9bp"}
)
im17xl = Link(
    name="im17xl",
    description="Link element",
    label="Feature",
    url="/feature",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="im17xl",
    tag_name="a",
    display_order=13,
    custom_attributes={"href": "/feature", "id": "im17xl"}
)
i6itez = Link(
    name="i6itez",
    description="Link element",
    label="Configuration",
    url="/configuration",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="i6itez",
    tag_name="a",
    display_order=14,
    custom_attributes={"href": "/configuration", "id": "i6itez"}
)
it6lyh = Link(
    name="it6lyh",
    description="Link element",
    label="ConfParam",
    url="/confparam",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="it6lyh",
    tag_name="a",
    display_order=15,
    custom_attributes={"href": "/confparam", "id": "it6lyh"}
)
ign7rp = Link(
    name="ign7rp",
    description="Link element",
    label="Tool",
    url="/tool",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ign7rp",
    tag_name="a",
    display_order=16,
    custom_attributes={"href": "/tool", "id": "ign7rp"}
)
ia62nk = Link(
    name="ia62nk",
    description="Link element",
    label="LegalRequirement",
    url="/legalrequirement",
    styling=Styling(size=Size(padding="10px 15px", text_decoration="none", margin_bottom="5px"), position=Position(display="block"), color=Color(background_color="transparent", text_color="white", color_palette="default", border_radius="4px")),
    component_id="ia62nk",
    tag_name="a",
    display_order=17,
    custom_attributes={"href": "/legalrequirement", "id": "ia62nk"}
)
i698ba = ViewContainer(
    name="i698ba",
    description=" component",
    view_elements={i2g0om, ihuxi3, ih16uq, i95d6u, i944gg, i69rmf, ie5car, inr715, ii00vd, iqt91z, iz47xq, ijypwc, i4d9bp, im17xl, i6itez, it6lyh, ign7rp, ia62nk},
    styling=Styling(position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")),
    component_id="i698ba",
    display_order=1,
    custom_attributes={"id": "i698ba"}
)
i698ba_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column", flex="1")
i698ba.layout = i698ba_layout
i2vb8m = Text(
    name="i2vb8m",
    content="© 2026 BESSER. All rights reserved.",
    description="Text element",
    styling=Styling(size=Size(font_size="11px", padding_top="20px", margin_top="auto"), position=Position(alignment=Alignment.CENTER), color=Color(opacity="0.8", color_palette="default", border_top="1px solid rgba(255,255,255,0.2)")),
    component_id="i2vb8m",
    display_order=2,
    custom_attributes={"id": "i2vb8m"}
)
idqh1j = ViewContainer(
    name="idqh1j",
    description="nav container",
    view_elements={iliy51, i698ba, i2vb8m},
    styling=Styling(size=Size(width="250px", padding="20px", unit_size=UnitSize.PIXELS), position=Position(display="flex", overflow_y="auto"), color=Color(background_color="linear-gradient(135deg, #4b3c82 0%, #5a3d91 100%)", text_color="white", color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX, flex_direction="column")),
    component_id="idqh1j",
    tag_name="nav",
    display_order=0,
    custom_attributes={"id": "idqh1j"}
)
idqh1j_layout = Layout(layout_type=LayoutType.FLEX, flex_direction="column")
idqh1j.layout = idqh1j_layout
ifgfwj = Text(
    name="ifgfwj",
    content="Derived",
    description="Text element",
    styling=Styling(size=Size(font_size="32px", margin_top="0", margin_bottom="10px"), color=Color(text_color="#333", color_palette="default")),
    component_id="ifgfwj",
    tag_name="h1",
    display_order=0,
    custom_attributes={"id": "ifgfwj"}
)
ip2jky = Text(
    name="ip2jky",
    content="Manage Derived data",
    description="Text element",
    styling=Styling(size=Size(margin_bottom="30px"), color=Color(text_color="#666", color_palette="default")),
    component_id="ip2jky",
    tag_name="p",
    display_order=1,
    custom_attributes={"id": "ip2jky"}
)
table_derived_8_col_0 = FieldColumn(label="Expression", field=Derived_expression)
table_derived_8_col_1 = FieldColumn(label="Name", field=Derived_name)
table_derived_8_col_2 = FieldColumn(label="Description", field=Derived_description)
table_derived_8_col_3_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "baseMetric")
table_derived_8_col_3 = LookupColumn(label="BaseMetric", path=table_derived_8_col_3_path, field=Metric_name)
table_derived_8_col_4_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "category")
table_derived_8_col_4 = LookupColumn(label="Category", path=table_derived_8_col_4_path, field=MetricCategory_name)
table_derived_8_col_5_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "measures")
table_derived_8_col_5 = LookupColumn(label="Measures", path=table_derived_8_col_5_path, field=Measure_value)
table_derived_8_col_6_path = next(end for assoc in domain_model.associations for end in assoc.ends if end.name == "derivedBy")
table_derived_8_col_6 = LookupColumn(label="DerivedBy", path=table_derived_8_col_6_path, field=Derived_expression)
table_derived_8 = Table(
    name="table_derived_8",
    title="Derived List",
    primary_color="#2c3e50",
    show_header=True,
    striped_rows=False,
    show_pagination=True,
    rows_per_page=5,
    action_buttons=True,
    columns=[table_derived_8_col_0, table_derived_8_col_1, table_derived_8_col_2, table_derived_8_col_3, table_derived_8_col_4, table_derived_8_col_5, table_derived_8_col_6],
    styling=Styling(size=Size(width="100%", min_height="400px", unit_size=UnitSize.PERCENTAGE), color=Color(color_palette="default", primary_color="#2c3e50")),
    component_id="table-derived-8",
    display_order=2,
    custom_attributes={"chart-color": "#2c3e50", "chart-title": "Derived List", "data-source": "c573dd39-569b-4257-af67-e10f88ebdb47", "show-header": "true", "striped-rows": "false", "show-pagination": "true", "rows-per-page": "5", "action-buttons": "true", "columns": [{'field': 'expression', 'label': 'Expression', 'columnType': 'field', '_expanded': False}, {'field': 'name', 'label': 'Name', 'columnType': 'field', '_expanded': False}, {'field': 'description', 'label': 'Description', 'columnType': 'field', '_expanded': False}, {'field': 'baseMetric', 'label': 'BaseMetric', 'columnType': 'lookup', 'lookupEntity': 'd6a622b9-2432-4411-a3f2-5815dff2085e', 'lookupField': 'name', '_expanded': False}, {'field': 'category', 'label': 'Category', 'columnType': 'lookup', 'lookupEntity': '249e283c-9b00-49a3-a332-7d809cd0bc23', 'lookupField': 'name', '_expanded': False}, {'field': 'measures', 'label': 'Measures', 'columnType': 'lookup', 'lookupEntity': 'a2546a91-1913-4cac-86ac-283c39218a3a', 'lookupField': 'value', '_expanded': False}, {'field': 'derivedBy', 'label': 'DerivedBy', 'columnType': 'lookup', 'lookupEntity': 'c573dd39-569b-4257-af67-e10f88ebdb47', 'lookupField': 'expression', '_expanded': False}], "id": "table-derived-8", "filter": ""}
)
domain_model_ref = globals().get('domain_model') or next((v for k, v in globals().items() if k.startswith('domain_model') and hasattr(v, 'get_class_by_name')), None)
table_derived_8_binding_domain = None
if domain_model_ref is not None:
    table_derived_8_binding_domain = domain_model_ref.get_class_by_name("Derived")
if table_derived_8_binding_domain:
    table_derived_8_binding = DataBinding(domain_concept=table_derived_8_binding_domain, name="DerivedDataBinding")
else:
    # Domain class 'Derived' not resolved; data binding skipped.
    table_derived_8_binding = None
if table_derived_8_binding:
    table_derived_8.data_binding = table_derived_8_binding
inoi35 = ViewContainer(
    name="inoi35",
    description="main container",
    view_elements={ifgfwj, ip2jky, table_derived_8},
    styling=Styling(size=Size(padding="40px"), position=Position(overflow_y="auto"), color=Color(background_color="#f5f5f5", color_palette="default"), layout=Layout(flex="1")),
    component_id="inoi35",
    tag_name="main",
    display_order=1,
    custom_attributes={"id": "inoi35"}
)
inoi35_layout = Layout(flex="1")
inoi35.layout = inoi35_layout
isf2uk = ViewContainer(
    name="isf2uk",
    description=" component",
    view_elements={idqh1j, inoi35},
    styling=Styling(size=Size(height="100vh", font_family="Arial, sans-serif"), position=Position(display="flex"), color=Color(color_palette="default"), layout=Layout(layout_type=LayoutType.FLEX)),
    component_id="isf2uk",
    display_order=0,
    custom_attributes={"id": "isf2uk"}
)
isf2uk_layout = Layout(layout_type=LayoutType.FLEX)
isf2uk.layout = isf2uk_layout
wrapper_9.view_elements = {isf2uk}

gui_module = Module(
    name="GUI_Module",
    screens={wrapper, wrapper_10, wrapper_11, wrapper_12, wrapper_13, wrapper_14, wrapper_15, wrapper_16, wrapper_17, wrapper_18, wrapper_2, wrapper_3, wrapper_4, wrapper_5, wrapper_6, wrapper_7, wrapper_8, wrapper_9}
)

# GUI Model
gui_model = GUIModel(
    name="GUI",
    package="",
    versionCode="1.0",
    versionName="1.0",
    modules={gui_module},
    description="GUI"
)
