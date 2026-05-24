def success_response(message, seats):
    response = {}
    response["success"] = True
    response["message"] = message
    response["seats"] = seats

    return response


def failure_response(message):

    response = {}

    response["success"] = False

    response["message"] = message

    response["seats"] = []

    return response