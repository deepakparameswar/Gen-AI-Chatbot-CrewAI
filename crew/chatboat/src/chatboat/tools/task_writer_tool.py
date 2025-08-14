import json
import os
import random
from pathlib import Path
from crewai.tools import BaseTool

class TaskWriterTool(BaseTool):
    name: str = "task_writer_tool"
    description: str = "Writes a ticket to tasks.json with a ticket number and description."

    def _run(self, description: str) -> str:
        # Navigate: tools → chatboat → utils → tasks.json
        file_path = Path(__file__).resolve().parent.parent / "utils" / "tasks.json"

        print("file_path>>>>>>>>>>>>>> : {file_path}")

        # Ensure utils folder exists
        file_path.parent.mkdir(parents=True, exist_ok=True)
        ticket_no = random.randint(1000, 9999)
        new_task = {"ticketNO": ticket_no, "description": description}

        if os.path.exists(file_path):
            with open(file_path, "r") as f:
                try:
                    tasks = json.load(f)
                except json.JSONDecodeError:
                    tasks = []
        else:
            tasks = []
        
        print("tasks >>>>>>>>>>>>>>> :{tasks}")

        tasks.append(new_task)

        with open(file_path, "w") as f:
            json.dump(tasks, f, indent=2)

        return f"Ticket #{ticket_no} created: {description}. Please follow up on this."
