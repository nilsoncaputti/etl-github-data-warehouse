SELECT
    language,
    COUNT(*) AS repo_count,
    SUM(stargazers_count) AS total_stars
FROM {{ ref('dim_repositories') }}
GROUP BY language