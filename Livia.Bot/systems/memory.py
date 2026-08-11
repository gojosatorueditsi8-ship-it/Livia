from systems.database import (
    add_user,
    add_message,
    get_user
)



def remember(user):

    add_user(
        user.id,
        user.name
    )

    add_message(
        user.id
    )



def profile(user):

    data = get_user(
        user.id
    )

    return data