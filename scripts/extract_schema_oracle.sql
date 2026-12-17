-- ============================================================================
-- Extração COMPLETA do Schema Oracle TOTVS WinThor (para diff e sincronização)
-- ============================================================================
-- Como usar no PL/SQL Developer / SQL Developer / DBeaver:
--   1. Execute a consulta abaixo (somente leitura).
--   2. Exporte o resultado como CSV para:
--      scripts/winthor_schema_atual.csv
--   3. Avise aqui ou rode:
--      python3 scripts/sync_schema.py scripts/winthor_schema_atual.csv --dry-run
-- ============================================================================

WITH pk_cols AS (
    SELECT DISTINCT
        acc.owner,
        acc.table_name,
        acc.column_name
    FROM all_constraints ac
    JOIN all_cons_columns acc
      ON ac.owner = acc.owner
     AND ac.constraint_name = acc.constraint_name
    WHERE ac.constraint_type = 'P'
      AND ac.table_name LIKE 'PC%'
),
fk_oracle AS (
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
        UPPER(TRIM(nomeobjetofilho))    AS table_name,
        UPPER(TRIM(nomecampofilho))     AS column_name,
        MIN(UPPER(TRIM(nomeobjetopai))) AS fk_table_name
    FROM pcdicionariofkitem
    GROUP BY UPPER(TRIM(nomeobjetofilho)), UPPER(TRIM(nomecampofilho))
)
SELECT
    tc.table_name  AS tabela,
    tc.column_name AS coluna,
    CASE
        WHEN tc.data_type IN ('VARCHAR2', 'CHAR', 'NVARCHAR2', 'NCHAR', 'RAW')
            THEN tc.data_type || '(' || tc.data_length || ')'
        WHEN tc.data_type = 'NUMBER' AND tc.data_precision IS NOT NULL
            THEN 'NUMBER(' || tc.data_precision || ',' || NVL(tc.data_scale, 0) || ')'
        ELSE tc.data_type
    END AS tipo_tamanho,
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
    CASE
        WHEN pk.column_name IS NOT NULL THEN 'CHAVE PRIMÁRIA (PK)'
        WHEN COALESCE(fo.fk_table_name, fd.fk_table_name) IS NOT NULL THEN 'CHAVE ESTRANGEIRA (FK)'
        ELSE 'OPERACIONAL'
    END AS restricao,
    COALESCE(fo.fk_table_name, fd.fk_table_name) AS fk_tabela
FROM all_tab_columns tc
JOIN all_tables t
  ON t.owner = tc.owner
 AND t.table_name = tc.table_name
LEFT JOIN all_col_comments cc
  ON cc.owner = tc.owner
 AND cc.table_name = tc.table_name
 AND cc.column_name = tc.column_name
LEFT JOIN pcdicionarioitem di
  ON UPPER(TRIM(di.nomeobjeto)) = tc.table_name
 AND UPPER(TRIM(di.nomecampo))  = tc.column_name
 AND NVL(di.criadopelocliente, 'N') <> 'S'
LEFT JOIN pk_cols pk
  ON pk.owner = tc.owner
 AND pk.table_name = tc.table_name
 AND pk.column_name = tc.column_name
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
