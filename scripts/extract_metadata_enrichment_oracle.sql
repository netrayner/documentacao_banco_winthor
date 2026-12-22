-- ============================================================================
-- Enriquecimento de metadados do WinThor (SOMENTE LEITURA, SEM DADOS SENSÍVEIS)
-- ============================================================================
-- Salve cada resultado como CSV em `scripts/extracts/`:
--   1. scripts/extracts/winthor_check_constraints.csv
--   2. scripts/extracts/winthor_dependencies.csv
--   3. scripts/extracts/winthor_table_stats.csv
--   4. scripts/extracts/winthor_rotinas.csv
--   5. scripts/extracts/winthor_param_descricoes.csv
--
-- SEGURANÇA:
--   - Não extrai valores de parâmetros (apenas nomes/descrições).
--   - Não extrai usuários, senhas, permissões, DB links ou caminhos de SO.
-- ============================================================================

-- 1. CHECK CONSTRAINTS (valores válidos) -> scripts/extracts/winthor_check_constraints.csv
SELECT
    c.table_name,
    c.constraint_name,
    cc.column_name,
    c.search_condition
FROM user_constraints c
JOIN user_cons_columns cc
  ON cc.constraint_name = c.constraint_name
 AND cc.table_name = c.table_name
WHERE c.constraint_type = 'C'
  AND c.table_name LIKE 'PC%'
  AND c.search_condition IS NOT NULL
ORDER BY c.table_name, c.constraint_name, cc.position;

-- 2. DEPENDÊNCIAS ENTRE OBJETOS -> scripts/extracts/winthor_dependencies.csv
SELECT
    name AS object_name,
    type AS object_type,
    referenced_name,
    referenced_type
FROM user_dependencies
WHERE referenced_owner = USER
  AND referenced_name LIKE 'PC%'
  AND type IN ('VIEW', 'PROCEDURE', 'FUNCTION', 'PACKAGE', 'PACKAGE BODY', 'TRIGGER', 'MATERIALIZED VIEW')
ORDER BY referenced_name, type, name;

-- 3. ESTATÍSTICAS DE TABELAS (porte para performance SQL) -> scripts/extracts/winthor_table_stats.csv
SELECT
    table_name,
    num_rows,
    blocks,
    avg_row_len,
    TO_CHAR(last_analyzed, 'YYYY-MM-DD') AS last_analyzed
FROM user_tables
WHERE table_name LIKE 'PC%'
ORDER BY NVL(num_rows, 0) DESC, table_name;

-- 4. ROTINAS DO WINTHOR -> scripts/extracts/winthor_rotinas.csv
SELECT
    r.codigo,
    r.nomerotina,
    r.codmodulo,
    m.modulo,
    r.codsubmodulo,
    s.submodulo,
    r.descricao,
    r.ajuda,
    r.status,
    r.exibirmenu,
    r.rotinaweb
FROM pcrotina r
LEFT JOIN pcmodulo m
  ON m.codmodulo = r.codmodulo
LEFT JOIN pcsubmodulo s
  ON s.codmodulo = r.codmodulo
 AND s.codsubmodulo = r.codsubmodulo
ORDER BY r.codigo;

-- 5. METADADOS DE PARÂMETROS DE FILIAL (SEM VALORES) -> scripts/extracts/winthor_param_descricoes.csv
SELECT
    id,
    nome AS parametro,
    titulo,
    porfilial,
    tipodados,
    textoajuda
FROM pcmetaparamfilial
ORDER BY id, nome;

-- 6. METADADOS DE PARÂMETROS WMS (SEM VALORES) -> scripts/extracts/winthor_param_wms.csv
SELECT DISTINCT
    nome AS parametro,
    titulo,
    processo,
    tipo,
    descricao
FROM pcparametrowms
ORDER BY processo, nome;
