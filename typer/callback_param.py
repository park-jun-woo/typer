# ff:type feature=models type=model
# ff:what Click Parameter subclass for callback function parameter access
import click


class CallbackParam(click.Parameter):
    """
    In a callback function, you can declare a function parameter with type `CallbackParam`
    to access the specific Click [`Parameter`](https://click.palletsprojects.com/en/stable/api/#click.Parameter) object.
    """

    pass
