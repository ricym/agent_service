import uuid

tickets = []


def create_ticket(description, priority="中"):

    ticket_id = str(uuid.uuid4())[:8]

    ticket = {
        "id": ticket_id,
        "description": description,
        "priority": priority
    }

    tickets.append(ticket)

    return ticket
