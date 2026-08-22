import datetime
import os


def save_document(response_text: str, directory: str = "./output"):
    """Export a travel plan to a Markdown file."""
    os.makedirs(directory, exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(directory, f"AI_Trip_Planner_{timestamp}.md")
    content = f"# AI Travel Plan\n\n{response_text}\n"
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)
    return filename
