
def generate_usecase(requirement, analysis):
    entities = analysis["entities"][:4]
    lines = [
        "flowchart LR",
        "  Visitor[Visitor] --> Browse[Explore app]",
        "  User[Authenticated User] --> Create[Create and manage records]",
        "  User --> Track[Track status and history]",
        "  Admin[Admin] --> Configure[Configure roles and settings]",
        "  Admin --> Review[Review audit activity]",
    ]
    for entity in entities:
        label = entity.title()
        lines.append(f"  Create --> {label}[{label} service]")
        lines.append(f"  {label} --> Database[(Database)]")
    return "\n".join(lines)
