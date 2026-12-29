# OnePocket - Team Working Agreement

## 1. Branch Naming

All team members must create a separate branch for each task.

Branch naming format:

`name` or `name-taskname`

Examples:

1. `ajay`
2. `ajay-home`
3. `ajay-wallet`
4. `sarika-dashboard`
5. `sarika-database`
6. `nandha-login`

A separate branch must be created for each task.

## 2. Pull Request Rules

- Create one Pull Request for each task.
- Every Pull Request must be reviewed by at least one teammate.
- Merge changes into the main branch only after review.
- Never push directly to the main branch.

## 3. Git Workflow

Before starting work:

`git pull origin main`

Before stopping work:

`git add .`

`git commit -m "Task description"`

`git push origin branch-name`

Always pull the latest changes before starting a new task.

## 4. Security Rules

- Never commit passwords or secret keys.
- Never push `.env` files to GitHub.
- Follow the project's `.gitignore` rules.
- Keep sensitive information secure.

## 5. Module Ownership

Each member is responsible for their assigned module.

| Member | Module |
|---|---|
| Sarika | Repository and Git setup |
| Varsha | Python environment |
| Muthu | Backend app factory and configuration |
| Ajay | Home route and testing |
| Gokul | Team working agreement |
| Member 6 | Assigned project module |

The final ownership table must be confirmed by all team members.

## 6. Team Meeting

The team will schedule a meeting to discuss and agree on the shared checkout function.

All members must read this document and reply "OK" in the team group chat.

## 7. Team Collaboration

- Write clean and readable code.
- Test changes before pushing.
- Communicate problems with teammates.
- Review each other's code.
- Keep the main branch stable.
