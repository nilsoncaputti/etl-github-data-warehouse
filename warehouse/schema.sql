CREATE TABLE raw_repositories (
    repo_id BIGINT PRIMARY KEY,
    name TEXT,
    full_name TEXT,
    created_at TIMESTAMP,
    language TEXT,
    stargazers_count INTEGER
);

CREATE TABLE raw_commits (
    commit_sha TEXT PRIMARY KEY,
    repo_id BIGINT,
    author TEXT,
    commit_date TIMESTAMP,
    message TEXT
);

CREATE TABLE raw_pull_requests (
    pr_id BIGINT PRIMARY KEY,
    repo_id BIGINT,
    user_login TEXT,
    state TEXT,
    created_at TIMESTAMP,
    merged_at TIMESTAMP
);