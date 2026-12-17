-- ============================================================================
-- Extração de descrições e relacionamentos (FKs) do Oracle TOTVS WinThor
-- ============================================================================
-- Como usar:
--   1. Execute a Consulta 1 no SQL Developer / DBeaver (somente leitura).
--   2. Exporte o resultado como CSV (UTF-8, delimitador "," ou ";") para:
--      scripts/winthor_enriquecimento.csv
--   3. Execute a Consulta 2 para obter a versão atual do WinThor.
--   4. Rode no terminal:
--      python3 scripts/import_descriptions.py scripts/winthor_enriquecimento.csv
-- ============================================================================

-- ----------------------------------------------------------------------------
-- CONSULTA 1: Colunas, Descrições (ALL_COL_COMMENTS + PCDICIONARIOITEM) e FKs
-- ----------------------------------------------------------------------------
WITH fk_oracle AS (
    SELECT
        acc.owner,
        acc.table_name,
        acc.column_name,
        MIN(r_acc.table_name) AS fk_table_name
    FROM all_constraints ac
    JOIN all_cons_columns acc
      ON ac.owner = acc.owner
     AND ac.constraint_name = acc.constraint_name
    JOIN all_constraints r_ac
      ON ac.r_owner = r_ac.owner
     AND ac.r_constraint_name = r_ac.constraint_name
    JOIN all_cons_columns r_acc
      ON r_ac.owner = r_acc.owner
     AND r_ac.constraint_name = r_acc.constraint_name
     AND acc.position = r_acc.position
    WHERE ac.constraint_type = 'R'
      AND ac.table_name LIKE 'PC%'
    GROUP BY acc.owner, acc.table_name, acc.column_name
),
fk_dic AS (
    SELECT
        UPPER(TRIM(nomeobjetofilho)) AS table_name,
        UPPER(TRIM(nomecampofilho))  AS column_name,
        MIN(UPPER(TRIM(nomeobjetopai))) AS fk_table_name
    FROM pcdicionariofkitem
    GROUP BY UPPER(TRIM(nomeobjetofilho)), UPPER(TRIM(nomecampofilho))
)
SELECT
    tc.table_name  AS tabela,
    tc.column_name AS coluna,
    COALESCE(
        NULLIF(TRIM(cc.comments), ''),
        CASE
            WHEN NULLIF(TRIM(di.titulo), '') IS NOT NULL
             AND NULLIF(TRIM(di.ajuda), '') IS NOT NULL
             AND UPPER(TRIM(di.titulo)) <> UPPER(TRIM(di.ajuda))
            THEN TRIM(di.titulo) || ' — ' || TRIM(di.ajuda)
            ELSE COALESCE(NULLIF(TRIM(di.titulo), ''), NULLIF(TRIM(di.ajuda), ''))
        END
    ) AS descricao,
    COALESCE(fo.fk_table_name, fd.fk_table_name) AS fk_tabela
FROM all_tab_columns tc
LEFT JOIN all_col_comments cc
  ON cc.owner = tc.owner
 AND cc.table_name = tc.table_name
 AND cc.column_name = tc.column_name
LEFT JOIN pcdicionarioitem di
  ON UPPER(TRIM(di.nomeobjeto)) = tc.table_name
 AND UPPER(TRIM(di.nomecampo))  = tc.column_name
 AND NVL(di.criadopelocliente, 'N') <> 'S'
LEFT JOIN fk_oracle fo
  ON fo.owner = tc.owner
 AND fo.table_name = tc.table_name
 AND fo.column_name = tc.column_name
LEFT JOIN fk_dic fd
  ON fd.table_name = tc.table_name
 AND fd.column_name = tc.column_name
WHERE tc.owner = SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA')
  AND tc.table_name LIKE 'PC%'
ORDER BY tc.table_name, tc.column_id;

-- ----------------------------------------------------------------------------
-- CONSULTA 2: Versão do WinThor / última atualização do banco
-- ----------------------------------------------------------------------------
SELECT
    MAX(versao)        AS winthor_version,
    TO_CHAR(MAX(dtatualizacao), 'YYYY-MM-DD') AS extracted_at
FROM pcversaobd;
