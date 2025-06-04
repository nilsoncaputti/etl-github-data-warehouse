import psycopg2
from extract_repos import fetch_repositories


conn = psycopg2.connect(
    dbname="github_dw",
    user="postgres",
    password="postgres",
    host="localhost"
)

cur = conn.cursor()


def load_repos(org):

    df = fetch_repositories(org)

    for _, row in df.iterrows():

        cur.execute(
            """
            INSERT INTO raw_repositories
            (repo_id,name,full_name,created_at,language,stargazers_count)
            VALUES (%s,%s,%s,%s,%s,%s)
            ON CONFLICT (repo_id) DO NOTHING
            """,
            (
                row.repo_id,
                row.name,
                row.full_name,
                row.created_at,
                row.language,
                row.stargazers_count
            )
        )

    conn.commit()


if __name__ == "__main__":

    load_repos("apache")