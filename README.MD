# 🔐 GitHub Repository Privacy Manager

A Python automation project that helps users convert all their public GitHub repositories into private repositories using the GitHub API.

## 🚀 Features

- Connect to GitHub using Personal Access Token
- Fetch all repositories from a GitHub account
- Identify public repositories
- Display public repository names
- Ask for user confirmation before making changes
- Convert all public repositories into private repositories
- Cancel the operation if the user selects No

## 🛠️ Technologies Used

- Python
- PyGithub
- GitHub REST API
- OS Module

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/RajSingha143/github-repository-manager.git
```

Navigate to the project folder:

```bash
cd github-repository-manager
```

Install dependencies:

```bash
pip install PyGithub
```

## 🔑 Configuration

Set your GitHub Personal Access Token as an environment variable.

**Windows PowerShell:**

```powershell
$env:GITHUB_TOKEN="your_github_token"
```

Required token permission:

- Repository permissions
- Administration: Read and write

## ▶️ Run the Project

```bash
python main.py
```

The program displays your public repositories and asks for confirmation before converting them into private repositories.

## ⚠️ Important Notes

- Review your repositories before confirming.
- Changing visibility removes public access.
- Never share or upload your GitHub Personal Access Token.
- Use a token with appropriate permissions.

## 👨‍💻 Author

**RajSingha143**

GitHub: https://github.com/RajSingha143
