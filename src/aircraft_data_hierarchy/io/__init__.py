"""Import/Export codecs and typed errors for ADH (CPACS 3.5.1, DaveML 2.0.2, JSON, YAML)."""

from .adh_io import load_adh_json, load_adh_yaml, save_adh_json, save_adh_yaml
from .cpacs_io import (
    export_cpacs_document,
    export_cpacs_xml,
    import_cpacs_document,
    import_cpacs_xml,
    validate_cpacs_xml,
)
from .daveml_io import (
    export_daveml_document,
    export_daveml_xml,
    import_daveml_document,
    import_daveml_xml,
    validate_daveml_xml,
)
from .errors import (
    ADHError,
    DuplicateIdentifierError,
    ExportValidationError,
    ReferenceIntegrityError,
    SchemaValidationError,
)

__all__ = [
    "ADHError",
    "DuplicateIdentifierError",
    "ExportValidationError",
    "ReferenceIntegrityError",
    "SchemaValidationError",
    "export_cpacs_document",
    "export_cpacs_xml",
    "export_daveml_document",
    "export_daveml_xml",
    "import_cpacs_document",
    "import_cpacs_xml",
    "import_daveml_document",
    "import_daveml_xml",
    "load_adh_json",
    "load_adh_yaml",
    "save_adh_json",
    "save_adh_yaml",
    "validate_cpacs_xml",
    "validate_daveml_xml",
]
