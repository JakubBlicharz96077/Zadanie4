import json
from jinja2 import Environment, FileSystemLoader


def main():
    print("Uruchomiono generator")

    with open("interface.json", "r", encoding="utf-8") as file:
        interface = json.load(file)

    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template("serializer.py.j2")

    code = template.render(
        name=interface["name"],
        fields=interface["fields"]
    )

    with open("generated_serializer.py", "w", encoding="utf-8") as file:
        file.write(code)

    print("Wygenerowano plik generated_serializer.py")


if __name__ == "__main__":
    main()