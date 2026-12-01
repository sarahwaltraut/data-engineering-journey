--- Le nombre de matchs, le nombre total de buts, et la moyenne de buts par match, arrondie à 2 décimales.

SELECT COUNT(*) as nbre_matchs, SUM(buts_dom) + SUM(buts_ext) as total_buts, ROUND(AVG(buts_dom + buts_ext)::NUMERIC,2) as moyenne_buts
FROM matchs;

--- La répartition des résultats (H, D, A) en nombre et en pourcentage.

SELECT resultat,
       COUNT(*) AS nb,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct
FROM matchs
GROUP BY resultat
ORDER BY nb DESC;

--- Le classement de la saison : points de chaque équipe (3 pour une victoire, 1 pour un nul), avec un RANK(). Indice : une CTE avec un UNION ALL des équipes à domicile et à l'extérieur, comme dans ton projet.

WITH resultats AS (
    -- Une ligne par équipe et par match, vue depuis l'équipe à domicile...
    SELECT equipe_dom AS equipe,
           CASE resultat WHEN 'H' THEN 3 WHEN 'D' THEN 1 ELSE 0 END AS points,
           CASE WHEN resultat = 'H' THEN 1 ELSE 0 END AS victoire,
           CASE WHEN resultat = 'D' THEN 1 ELSE 0 END AS nul,
           CASE WHEN resultat = 'A' THEN 1 ELSE 0 END AS defaite,
           buts_dom AS buts_pour,
           buts_ext AS buts_contre
    FROM matchs
    UNION ALL
    -- ...puis depuis l'équipe à l'extérieur (H et A sont inversés)
    SELECT equipe_ext,
           CASE resultat WHEN 'A' THEN 3 WHEN 'D' THEN 1 ELSE 0 END,
           CASE WHEN resultat = 'A' THEN 1 ELSE 0 END,
           CASE WHEN resultat = 'D' THEN 1 ELSE 0 END,
           CASE WHEN resultat = 'H' THEN 1 ELSE 0 END,
           buts_ext,
           buts_dom
    FROM matchs
)
SELECT RANK() OVER (ORDER BY SUM(points) DESC,
                             SUM(buts_pour) - SUM(buts_contre) DESC) AS rang,
       equipe,
       COUNT(*)                          AS joues,
       SUM(victoire)                     AS v,
       SUM(nul)                          AS n,
       SUM(defaite)                      AS d,
       SUM(buts_pour)                    AS bp,
       SUM(buts_contre)                  AS bc,
       SUM(buts_pour) - SUM(buts_contre) AS diff,
       SUM(points)                       AS points
FROM resultats
GROUP BY equipe
ORDER BY rang, equipe;


--- Pour chaque équipe, son match à domicile le plus prolifique (le plus de buts au total).

WITH classes AS (
    SELECT equipe_dom,
           equipe_ext,
           date_match,
           buts_dom,
           buts_ext,
           buts_dom + buts_ext AS total_buts,
           ROW_NUMBER() OVER (
               PARTITION BY equipe_dom
               ORDER BY buts_dom + buts_ext DESC, date_match
           ) AS rn
    FROM matchs
)
SELECT equipe_dom               AS equipe,
       date_match,
       equipe_ext               AS adversaire,
       buts_dom || '-' || buts_ext AS score,
       total_buts
FROM classes
WHERE rn = 1
ORDER BY total_buts DESC, equipe;