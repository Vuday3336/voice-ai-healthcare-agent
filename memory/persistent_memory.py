import json
import os


MEMORY_FILE = "patient_memory.json"


def load_memory():

    if not os.path.exists(
        MEMORY_FILE
    ):

        return {}

    with open(
        MEMORY_FILE,
        "r"
    ) as f:

        return json.load(f)


def save_memory(data):

    with open(
        MEMORY_FILE,
        "w"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )


def save_patient_memory(

    patient_id,

    memory_data
):

    data = load_memory()

    data[patient_id] = memory_data

    save_memory(data)


def get_patient_memory(
    patient_id
):

    data = load_memory()

    return data.get(
        patient_id,
        {}
    )