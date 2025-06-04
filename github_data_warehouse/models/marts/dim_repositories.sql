SELECT
    repo_id,
    name,
    language,
    stargazers_count,
    created_at
FROM {{ ref('stg_repositories') }}