from fhir.resources.procedure import Procedure
from fhir.resources.reference import Reference
from fhir.resources.codeableconcept import CodeableConcept
from fhir.resources.coding import Coding

# Crear el recurso FHIR de procedimiento
def create_procedure_resource(patient_id, status, code, display, performed_date=None):
    procedure = Procedure.construct()

    # Estado del procedimiento (obligatorio)
    procedure.status = status

    # Paciente sobre el que se realizó el procedimiento (obligatorio)
    procedure.subject = Reference(reference=f"Patient/{patient_id}")

    # Código del procedimiento (qué se hizo)
    coding = Coding(system="http://snomed.info/sct", code=code, display=display)
    procedure.code = CodeableConcept(coding=[coding], text=display)

    # Fecha en la que se realizó el procedimiento
    if performed_date:
        procedure.performedDateTime = performed_date

    return procedure