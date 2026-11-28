from github import Github
import os

token = os.getenv("GITHUB_TOKEN")
g = Github(token)

user = g.get_user()

repos = user.get_repos()

print("GitHub:", user.login)

# Show public repositories
public_repos = [repo for repo in repos if not repo.private]

print("\nPublic repositories:")

for index, repo in enumerate(public_repos, start=1):
    print(index, repo.name)

# Ask for confirmation
confirm = input("\nDo you want to make ALL public repositories private? (yes/no): ")

if confirm.lower() == "yes":

    for repo in public_repos:
        repo.edit(private=True)
        print("Converted to Private:", repo.name)

    print("\nAll repositories processed!")

else:
    print("Operation cancelled!")

