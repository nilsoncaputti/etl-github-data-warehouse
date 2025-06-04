from github_client import github_request
import pandas as pd


def fetch_repositories(org):

    repos = github_request(f"/orgs/{org}/repos")

    data = []

    for repo in repos:
        data.append({
            "repo_id": repo["id"],
            "name": repo["name"],
            "full_name": repo["full_name"],
            "created_at": repo["created_at"],
            "language": repo["language"],
            "stargazers_count": repo["stargazers_count"]
        })

    return pd.DataFrame(data)


if __name__ == "__main__":

    df = fetch_repositories("apache")

    print(df.head())