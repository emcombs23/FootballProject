select TEAMS,
	GP,
    "3RD%" AS down3Pct,
    CAST(PEN AS FLOATL)/17.0 AS PenaltyPerGame,
    CAST("PEN YDS" AS FLOAT)/17.0 AS PenaltyYdsPerGame
from downsData;

SELECT "NFL Team", W
FROM winsData;

SELECT TEAM, "Yards/G" AS YardsPerGame, "Rush/G"AS RushYardsPerGame, "Pass/G" AS PassYardsPerGame, "Pts/G" AS PointsPerGame
from offensiveData;

SELECT TEAMS, "PA/G", "YDS/G", "PYDS/G", "RYDS/G", SCK
from defensiveData;


SELECT
    COALESCE(w."NFL Team", o.TEAM, d.TEAMS, df.TEAMS) AS Team,
    w.W AS Wins,
    d."3RD%" AS down3Pct,
    CAST(d.PEN AS REAL) / 17.0 AS PenaltyPerGame,
    CAST(d."PEN YDS" AS REAL) / 17.0 AS PenaltyYdsPerGame,
    o."Yards/G" AS YardsPerGame,
    o."Rush/G" AS RushYardsPerGame,
    o."Pass/G" AS PassYardsPerGame,
    o."Pts/G" AS PointsPerGame,
    df."PA/G" AS PointsAgainstPerGame,
    o."Pts/G" - df."PA/G" AS PointsDiffPerGame,
    df."YDS/G" AS YardsAgainstPerGame,
    df."PYDS/G" AS PassYardsAgainstPerGame,
    df."RYDS/G" AS RushYardsAgainstPerGame,
    df.SCK AS Sacks
    FROM winsData w
    LEFT JOIN offensiveData o ON w."NFL Team" = o.TEAM
    LEFT JOIN downsData d ON w."NFL Team" = d.TEAMS
    LEFT JOIN defensiveData df ON w."NFL Team" = df.TEAMS
    ORDER BY Team;

