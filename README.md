# Mail Task Agent

A Python learning project for building an Outlook assistant that identifies tasks in incoming emails, matches them to project owners, and sends deadline reminders.

The current prototype uses synthetic emails and an in-memory mapping of project IDs to owners. When an email includes a project ID, the API looks up its owner and returns the result.

## Run locally

From the project folder on macOS, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install "fastapi[standard]"
fastapi dev api.py
```

Open [the interactive API docs](http://127.0.0.1:8000/docs) to try the endpoints.

## API endpoints

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/process_email` | Accepts an email and looks up the owner of its project. |
| `GET` | `/projects` | Lists all project-to-owner mappings. |
| `GET` | `/projects/{project_id}` | Returns the owner for one project, or `404` if the project ID is unknown. |
| `POST` | `/projects` | Adds a mapping and returns `201`. An existing project ID returns `409`. |

New mappings are stored in memory and reset when the server restarts.

## Example

Send this JSON to `POST /process_email`:

```json
{
  "subject": "Project A report",
  "body": "Please prepare the draft report by Friday.",
  "project": "A"
}
```

With the sample mappings, the response includes `"owner": "Ahmet"`.

## Roadmap

- Store project owners and tasks in PostgreSQL.
- Extract project IDs, tasks, and due dates from email text using structured LLM output.
- Schedule reminders for upcoming deadlines.
- Connect to Outlook using Microsoft Graph and OAuth.
- Add automated tests, Docker setup, and deployment instructions.

Development uses synthetic emails. Access to real company email requires approval from the organization's IT and security teams.