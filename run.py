from app import create_app, db
import logging
import json
import markdown

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[
                        logging.FileHandler("app.log"),
                        logging.StreamHandler()
                    ])

def export_logs_to_json():
    with open("app.log", "r") as log_file:
        logs = log_file.readlines()

    log_entries = []
    for log in logs:
        parts = log.split(" - ")
        if len(parts) >= 3:
            log_entries.append({
                "timestamp": parts[0],
                "level": parts[1],
                "message": " - ".join(parts[2:]).strip()
            })

    with open("logs.json", "w") as json_file:
        json.dump(log_entries, json_file, indent=4)

def export_logs_to_markdown():
    with open("app.log", "r") as log_file:
        logs = log_file.readlines()

    md_content = "# Log Summary\n\n"
    for log in logs:
        parts = log.split(" - ")
        if len(parts) >= 3:
            md_content += f"- **{parts[0]}** [{parts[1]}]: {parts[2]}\n"

    with open("logs.md", "w") as md_file:
        md_file.write(md_content)

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Initialize the database
    app.run(debug=True)

    # Example commands to export logs
    export_logs_to_json()
    export_logs_to_markdown()