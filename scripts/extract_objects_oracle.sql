-- ============================================================================
-- Extração de Views, Functions/Packages/Procedures e Triggers (Oracle WinThor)
-- ============================================================================
-- Otimizado com views USER_* (evita varredura de permissões cross-schema) e
-- UNION ALL no lugar de OR em *_ARGUMENTS (evita ORA-00932 e full scan lento).
--
-- Execute cada consulta no PL/SQL Developer e exporte como CSV para `scripts/`:
--   Consulta 1 -> scripts/winthor_views.csv
--   Consulta 2 -> scripts/winthor_plsql.csv
--   Consulta 3 -> scripts/winthor_triggers.csv
--
-- Depois rode:
--   python3 scripts/build_objects_docs.py
-- ============================================================================

-- ----------------------------------------------------------------------------
-- CONSULTA 1: Views (Colunas + Tabelas PC* referenciadas)
-- Salvar como: scripts/winthor_views.csv
-- ----------------------------------------------------------------------------
WITH view_deps AS (
    SELECT /*+ MATERIALIZE */
        d.name AS view_name,
        LISTAGG(d.referenced_name, ', ') WITHIN GROUP (ORDER BY d.referenced_name) AS tabelas_base
    FROM (
        SELECT DISTINCT name, referenced_name
        FROM user_dependencies
        WHERE type = 'VIEW'
          AND referenced_type IN ('TABLE', 'VIEW')
          AND referenced_name LIKE 'PC%'
    ) d
    GROUP BY d.name
)
SELECT
    v.view_name AS view_name,
    tc.column_name AS coluna,
    CASE
        WHEN tc.data_type IN ('VARCHAR2', 'CHAR', 'NVARCHAR2', 'NCHAR', 'RAW')
            THEN tc.data_type || '(' || tc.data_length || ')'
        WHEN tc.data_type = 'NUMBER' AND tc.data_precision IS NOT NULL
            THEN 'NUMBER(' || tc.data_precision || ',' || NVL(tc.data_scale, 0) || ')'
        ELSE tc.data_type
    END AS tipo_tamanho,
    vd.tabelas_base AS tabelas_base
FROM user_views v
JOIN user_tab_columns tc
  ON tc.table_name = v.view_name
LEFT JOIN view_deps vd
  ON vd.view_name = v.view_name
WHERE (v.view_name LIKE 'PC%' OR v.view_name LIKE 'VW%' OR v.view_name LIKE 'V_%')
ORDER BY v.view_name, tc.column_id;

-- ----------------------------------------------------------------------------
-- CONSULTA 2: Functions, Procedures e Packages (Assinaturas + Dependências PC*)
-- Salvar como: scripts/winthor_plsql.csv
-- ----------------------------------------------------------------------------
WITH plsql_deps AS (
    SELECT /*+ MATERIALIZE */
        d.name AS object_name,
        DECODE(d.type, 'PACKAGE BODY', 'PACKAGE', d.type) AS object_type,
        LISTAGG(d.referenced_name, ', ') WITHIN GROUP (ORDER BY d.referenced_name) AS tabelas_ref
    FROM (
        SELECT DISTINCT name, type, referenced_name
        FROM user_dependencies
        WHERE type IN ('FUNCTION', 'PROCEDURE', 'PACKAGE', 'PACKAGE BODY')
          AND referenced_type IN ('TABLE', 'VIEW')
          AND referenced_name LIKE 'PC%'
    ) d
    GROUP BY d.name, DECODE(d.type, 'PACKAGE BODY', 'PACKAGE', d.type)
),
procs AS (
    SELECT /*+ MATERIALIZE */
        object_type,
        object_name,
        procedure_name,
        subprogram_id
    FROM user_procedures
    WHERE object_type IN ('FUNCTION', 'PROCEDURE', 'PACKAGE')
      AND (object_name LIKE 'PC%' OR object_name LIKE 'F_%' OR object_name LIKE 'P_%' OR object_name LIKE 'PKG_%')
),
args AS (
    SELECT /*+ MATERIALIZE */
        NVL(package_name, object_name) AS root_object_name,
        CASE WHEN package_name IS NOT NULL THEN object_name ELSE NULL END AS procedure_name,
        argument_name,
        in_out,
        data_type,
        position,
        sequence
    FROM user_arguments
    WHERE data_level = 0
      AND (
             NVL(package_name, object_name) LIKE 'PC%'
          OR NVL(package_name, object_name) LIKE 'F_%'
          OR NVL(package_name, object_name) LIKE 'P_%'
          OR NVL(package_name, object_name) LIKE 'PKG_%'
      )
)
SELECT
    p.object_type AS object_type,
    p.object_name AS object_name,
    p.procedure_name AS procedure_name,
    a.argument_name AS argument_name,
    a.in_out AS in_out,
    a.data_type AS data_type,
    a.position AS position,
    pd.tabelas_ref AS tabelas_ref
FROM procs p
LEFT JOIN args a
  ON a.root_object_name = p.object_name
 AND (
        (p.object_type = 'PACKAGE' AND a.procedure_name = p.procedure_name)
     OR (p.object_type IN ('FUNCTION', 'PROCEDURE') AND a.procedure_name IS NULL)
 )
LEFT JOIN plsql_deps pd
  ON pd.object_name = p.object_name
 AND pd.object_type = p.object_type
ORDER BY p.object_type, p.object_name, p.subprogram_id, a.sequence;

-- ----------------------------------------------------------------------------
-- CONSULTA 3: Triggers em Tabelas PC* (Eventos + Dependências)
-- Salvar como: scripts/winthor_triggers.csv
-- ----------------------------------------------------------------------------
WITH trg_deps AS (
    SELECT /*+ MATERIALIZE */
        d.name AS trigger_name,
        LISTAGG(d.referenced_name, ', ') WITHIN GROUP (ORDER BY d.referenced_name) AS tabelas_ref
    FROM (
        SELECT DISTINCT name, referenced_name
        FROM user_dependencies
        WHERE type = 'TRIGGER'
          AND referenced_type IN ('TABLE', 'VIEW')
          AND referenced_name LIKE 'PC%'
    ) d
    GROUP BY d.name
)
SELECT
    t.trigger_name AS trigger_name,
    t.table_name AS table_name,
    t.trigger_type AS trigger_type,
    t.triggering_event AS triggering_event,
    t.status AS status,
    td.tabelas_ref AS tabelas_ref
FROM user_triggers t
LEFT JOIN trg_deps td
  ON td.trigger_name = t.trigger_name
WHERE t.table_name LIKE 'PC%'
ORDER BY t.table_name, t.trigger_name;
