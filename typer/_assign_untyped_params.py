# ff:func feature=core type=util control=sequence
# ff:what Assign untyped callback parameter names to ctx and click_param roles
import click


def _assign_untyped_params(
    *,
    untyped_names: list[str],
    ctx_name: str | None,
    click_param_name: str | None,
) -> tuple[str | None, str | None]:
    if not untyped_names:
        return ctx_name, click_param_name
    if ctx_name is None:
        ctx_name = untyped_names.pop(0)
    if click_param_name is None and untyped_names:
        click_param_name = untyped_names.pop(0)
    if untyped_names:
        raise click.ClickException(
            "Too many CLI parameter callback function parameters"
        )
    return ctx_name, click_param_name
