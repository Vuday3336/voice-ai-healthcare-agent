appointments = []


VALID_DOCTORS = [

    "cardiologist",

    "dermatologist",

    "dentist",

    "neurologist"
]


def validate_doctor(
    doctor
):

    return doctor in VALID_DOCTORS


def check_availability(

    doctor,

    date,

    time
):

    for appt in appointments:

        if (

            appt["doctor"] == doctor
            and
            appt["date"] == date
            and
            appt["time"] == time
        ):

            return False

    return True


def book_appointment(

    patient,

    doctor,

    date,

    time
):

    if not validate_doctor(
        doctor
    ):

        return {

            "success": False,

            "message":
            "Invalid doctor"
        }

    available = check_availability(

        doctor,

        date,

        time
    )

    if not available:

        return {

            "success": False,

            "message":
            "Slot already booked",

            "alternatives": [

                "2 PM",

                "4 PM"
            ]
        }

    appointment = {

        "patient": patient,

        "doctor": doctor,

        "date": date,

        "time": time,

        "status": "booked"
    }

    appointments.append(
        appointment
    )

    return {

        "success": True,

        "message":
        f"Appointment booked with {doctor} on {date} at {time}"
    }


def cancel_appointment(

    patient,

    doctor
):

    for appt in appointments:

        if (

            appt["patient"] == patient
            and
            appt["doctor"] == doctor
        ):

            appt["status"] = "cancelled"

            return {

                "success": True,

                "message":
                "Appointment cancelled"
            }

    return {

        "success": False,

        "message":
        "Appointment not found"
    }


def reschedule_appointment(

    patient,

    doctor,

    new_date,

    new_time
):

    for appt in appointments:

        if (

            appt["patient"] == patient
            and
            appt["doctor"] == doctor
        ):

            available = check_availability(

                doctor,

                new_date,

                new_time
            )

            if not available:

                return {

                    "success": False,

                    "message":
                    "New slot unavailable"
                }

            appt["date"] = new_date

            appt["time"] = new_time

            return {

                "success": True,

                "message":
                f"Appointment rescheduled to {new_date} at {new_time}"
            }

    return {

        "success": False,

        "message":
        "Appointment not found"
    }