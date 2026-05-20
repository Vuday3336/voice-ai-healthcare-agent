patients = [

    {
        "name": "Ravi",
        "appointment": "Tomorrow 10 AM"
    },

    {
        "name": "Kumar",
        "appointment": "Friday 4 PM"
    },

    {
        "name": "Priya",
        "appointment": "Monday 2 PM"
    }
]


def send_reminders():

    reminders = []

    for patient in patients:

        reminders.append(

            f"Reminder sent to "
            f"{patient['name']} "
            f"for appointment "
            f"{patient['appointment']}"
        )

    return reminders