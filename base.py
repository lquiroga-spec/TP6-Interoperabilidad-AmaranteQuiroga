import requests
from patient import create_patient_resource


# Enviar el recurso FHIR al servidor HAPI FHIR
def send_resource_to_hapi_fhir(resource,resource_type):
    url = f"http://hapi.fhir.org/baseR4/{resource_type}"
    headers = {"Content-Type": "application/fhir+json"}
    resource_json = resource.json()

    response = requests.post(url, headers=headers, data=resource_json)

    if response.status_code == 201:
        print("Recurso creado exitosamente")
        
        # Devolver el ID del recurso creado
        return response.json()['id']
    else:
        print(f"Error al crear el recurso: {response.status_code}")
        print(response.json())
        return None

# Buscar el recurso por ID 
def get_resource_from_hapi_fhir(resource_id, resource_type):
    url = f"http://hapi.fhir.org/baseR4/{resource_type}/{resource_id}"
    response = requests.get(url, headers={"Accept": "application/fhir+json"})

    if response.status_code == 200:
        resource = response.json()
        print(resource)
    else:
        print(f"Error al obtener el recurso: {response.status_code}")
        print(response.json())

# Buscar pacientes por número de documento (identifier)
def search_patient_by_document(document):
    url = "http://hapi.fhir.org/baseR4/Patient"
    params = {
        "identifier": f"https://www.argentina.gob.ar/dni|{document}"
    }
    response = requests.get(url, headers={"Accept": "application/fhir+json"}, params=params)
    if response.status_code == 200:
        bundle = response.json()
        total = bundle.get("total", 0)
        print(f"Pacientes encontrados: {total}")
        if total > 0:
            for entry in bundle["entry"]:
                print(entry["resource"])
        return bundle
    else:
        print(f"Error al buscar el recurso: {response.status_code}")
        print(response.json())
        return None