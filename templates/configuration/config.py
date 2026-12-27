"""ADAPT: the options of an installation, in the language of the project. The file .env, its check and its explanations come from here."""

import ipaddress
import secrets
import sys
from collections.abc import Callable


def port(value: str) -> None:
    if not (value.isascii() and value.isdigit() and 0 < int(value) < 65536):
        raise ValueError("a number from 1 to 65535")


def address(value: str) -> None:
    try:
        ipaddress.IPv4Address(value)
    except ValueError:
        raise ValueError("an IPv4 address, such as 127.0.0.1") from None


OPTIONS: dict[str, tuple[str, str, Callable[[str], None]]] = {
    "BIND_ADDRESS": ("Address where it listens. 0.0.0.0 is every network of the machine.", "127.0.0.1", address),
    "HTTP_PORT": ("Port of the web, from 1 to 65535.", "8080", port),
}
SECRETS = ("POSTGRES_PASSWORD",)


def read(text: str) -> dict[str, str]:
    lines = (line.strip() for line in text.splitlines())
    return dict(line.split("=", 1) for line in lines if "=" in line and not line.startswith("#"))


def update(text: str, changes: dict[str, str]) -> str:
    """Check everything, and add what is missing. What is already there is kept as it is."""
    unknown = changes.keys() - OPTIONS.keys()
    if unknown:
        raise ValueError(f"Unknown option: {', '.join(sorted(unknown))}. They are: {', '.join(OPTIONS)}.")
    values = {**read(text), **changes}
    for name, (_, default, check) in OPTIONS.items():
        try:
            check(values.get(name, default))
        except ValueError as error:
            raise ValueError(f"{name} has to be {error}.") from None
    for name in SECRETS:
        if name in values and not values[name]:
            raise ValueError(f"{name} is empty.")
    lines = [
        f"{line.split('=', 1)[0]}={changes[line.split('=', 1)[0]]}" if line.split("=", 1)[0] in changes else line
        for line in text.splitlines()
    ]
    present = read(text)
    if not text:
        lines.append("# The options of __PROJECT__. After a change, run: ./__PROJECT__ start")
    for name, (explanation, default, _) in OPTIONS.items():
        if name not in present:
            lines += ["", f"# {explanation}", f"{name}={changes.get(name, default)}"]
    for name in SECRETS:
        if name not in present:
            lines += ["", "# Secret, generated for this installation. Keep a copy, and do not change it."]
            lines += [f"{name}={secrets.token_hex(24)}"]
    return "\n".join(lines) + "\n"


def main(arguments: list[str]) -> None:
    """Read .env from the standard input and write the new one in the standard output."""
    if not all("=" in argument for argument in arguments):
        sys.exit("The options are written NAME=value.")
    try:
        sys.stdout.write(update(sys.stdin.read(), dict(a.split("=", 1) for a in arguments)))
    except ValueError as error:
        sys.exit(str(error))
