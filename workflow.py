from patient import create_patient_resource
from procedure import create_procedure_resource
from base import send_resource_to_hapi_fhir, get_resource_from_hapi_fhir, search_patient_by_document

if __name__ == "__main__":
    # ----- Paciente -----
    family_name = "Quiroga"
    given_name = "Lucia"
    birth_date = "2002-12-27"
    gender = "female"
    phone = None
    document = "44655502"

    # Buscar si el paciente ya existe
    print("Buscando paciente por documento...")
    bundle = search_patient_by_document(document)

    if bundle and bundle.get("total", 0) > 0:
        patient_id = bundle["entry"][0]["resource"]["id"]
        print(f"\nPaciente ya existente, id: {patient_id}")
    else:
        patient = create_patient_resource(family_name, given_name, birth_date, gender, phone, document)
        patient_id = send_resource_to_hapi_fhir(patient, 'Patient')

    # ----- Procedure -----
    if patient_id:
        print("\nCreando recurso Procedure...")
        procedure = create_procedure_resource(
            patient_id=patient_id,
            status="completed",
            code="80146002",
            display="Appendectomy",
            performed_date="2026-06-14"
        )
        procedure_id = send_resource_to_hapi_fhir(procedure, 'Procedure')

        # Leer el recurso creado
        if procedure_id:
            print("\nLeyendo recurso Procedure creado...")
            get_resource_from_hapi_fhir(procedure_id, 'Procedure')