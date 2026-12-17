-- ============================================================================
-- Extração de Comentários de Tabelas, Views e Cabeçalhos PL/SQL (Oracle)
-- ============================================================================
-- Consultas SOMENTE LEITURA, usando USER_* (rápido) e ignorando objetos WRAPPED.
--
-- Como usar no PL/SQL Developer:
--   Consulta 1 -> exportar CSV para scripts/winthor_tab_comments.csv
--   Consulta 2 -> exportar CSV para scripts/winthor_source_comments.csv
--
-- Depois rode:
--   python3 scripts/import_comments.py
-- ============================================================================

-- ----------------------------------------------------------------------------
-- CONSULTA 1: Comentários de Tabelas e Views (USER_TAB_COMMENTS)
-- Salvar como: scripts/winthor_tab_comments.csv
-- ----------------------------------------------------------------------------
SELECT
    table_name AS objeto,
    table_type AS tipo,
    TRIM(comments) AS comentario
FROM user_tab_comments
WHERE comments IS NOT NULL
  AND TRIM(comments) IS NOT NULL
  AND (table_name LIKE 'PC%' OR table_name LIKE 'VW%' OR table_name LIKE 'V_%')
ORDER BY table_type, table_name;

-- ----------------------------------------------------------------------------
-- CONSULTA 2: Comentários de Cabeçalho (linhas 1..60, objetos NÃO wrapped)
-- Salvar como: scripts/winthor_source_comments.csv
-- ----------------------------------------------------------------------------
WITH wrapped_objs AS (
    SELECT /*+ MATERIALIZE */ DISTINCT name, type
    FROM user_source
    WHERE line = 1
      AND UPPER(text) LIKE '%WRAPPED%'
)
SELECT
    s.type AS tipo,
    s.name AS objeto,
    s.line AS linha,
    TRIM(REGEXP_REPLACE(s.text, '[' || CHR(10) || CHR(13) || ']+$', '')) AS texto
FROM user_source s
WHERE s.type IN ('FUNCTION', 'PROCEDURE', 'PACKAGE', 'TRIGGER')
  AND s.line <= 60
  AND (s.name LIKE 'PC%' OR s.name LIKE 'F_%' OR s.name LIKE 'P_%' OR s.name LIKE 'PKG_%' OR s.name LIKE 'TRG_%')
  AND NOT EXISTS (
      SELECT 1
      FROM wrapped_objs w
      WHERE w.name = s.name
        AND w.type = s.type
  )
  AND (
         REGEXP_LIKE(TRIM(s.text), '^(--|/\*|\*)')
  )
  AND NOT REGEXP_LIKE(TRIM(s.text), '^(--|/\*|\*)\s*[-=*_]{3,}\s*(\*/)?$')
ORDER BY s.type, s.name, s.line;
