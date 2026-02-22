# repogator-sandbox

A sandbox project for demonstrating [RepoGator](https://repogator.gojoble.online/) — an AI-powered GitHub assistant that automatically enriches issues and reviews pull requests.

## What happens here

Every time you open an **issue** or **pull request**, RepoGator's agents kick in automatically:

- **Issues** → Requirements Agent analyzes the issue and posts a structured comment with acceptance criteria, edge cases, complexity estimate, and suggested labels
- **Pull Requests** → Code Review Agent reviews the diff and posts a structured review with severity ratings and suggestions

## Try it yourself

### Test the Requirements Agent

Open a new issue with any feature request or bug report. For example:

- *"Add user authentication with email and password"*
- *"Search results are slow when filtering by multiple tags"*
- *"Allow users to export their data as CSV"*

Within ~30 seconds, RepoGator will post a structured requirements analysis as a comment.

### Test the Code Review Agent

Create a branch, make any code change, and open a pull request. RepoGator will review the diff and post feedback.

## Project: Task Manager API

This sandbox simulates a simple Task Manager REST API — a realistic enough codebase for meaningful code reviews.

```
task-manager/
├── app.py          # Flask app with routes
├── models.py       # Task and User models
├── auth.py         # Authentication helpers
└── requirements.txt
```

## Live dashboard

[https://repogator.gojoble.online/](https://repogator.gojoble.online/)
