-- ============================================================================
-- Extração de objetos extras do Oracle WinThor (SOMENTE LEITURA, SEM DADOS SENSÍVEIS)
-- ============================================================================
-- Inclui:
--   1. Sequences          (USER_SEQUENCES)
--   2. Índices            (USER_INDEXES + USER_IND_COLUMNS)
--   3. Materialized Views (USER_MVIEWS)
--   4. Types              (USER_TYPES)
--   5. Jobs               (USER_SCHEDULER_JOBS — sem credenciais)
--   6. Synonyms           (USER_SYNONYMS — apenas locais, sem DB_LINK)
--   7. Queues             (USER_QUEUES)
--
-- Não inclui (segurança/infra): Users, Roles, Profiles, Database links,
-- Directories (caminhos de SO), Recycle bin, Tablespaces, Clusters.
--
-- Como usar no SQL*Plus / SQLcl / PL/SQL Developer:
--   Execute cada bloco abaixo e exporte o resultado como CSV em `scripts/`:
--     - scripts/winthor_sequences.csv
--     - scripts/winthor_indexes.csv
--     - scripts/winthor_mviews.csv
--     - scripts/winthor_types.csv
--     - scripts/winthor_jobs.csv
--     - scripts/winthor_synonyms.csv
--     - scripts/winthor_queues.csv
-- ============================================================================

-- 1. SEQUENCES -> scripts/winthor_sequences.csv
SELECT
    sequence_name,
    min_value,
    max_value,
    increment_by,
    cycle_flag,
    order_flag,
    cache_size,
    last_number
FROM user_sequences
ORDER BY sequence_name;

-- 2. ÍNDICES -> scripts/winthor_indexes.csv
SELECT
    i.table_name,
    i.index_name,
    i.index_type,
    i.uniqueness,
    LISTAGG(c.column_name, ', ') WITHIN GROUP (ORDER BY c.column_position) AS columns
FROM user_indexes i
JOIN user_ind_columns c
  ON c.index_name = i.index_name
 AND c.table_name = i.table_name
WHERE i.table_name LIKE 'PC%'
GROUP BY i.table_name, i.index_name, i.index_type, i.uniqueness
ORDER BY i.table_name, i.index_name;

-- 3. MATERIALIZED VIEWS -> scripts/winthor_mviews.csv
SELECT
    mview_name,
    refresh_mode,
    refresh_method,
    build_mode,
    fast_refreshable,
    staleness,
    query
FROM user_mviews
ORDER BY mview_name;

-- 4. TYPES -> scripts/winthor_types.csv
SELECT
    type_name,
    typecode,
    attributes,
    methods,
    incomplete,
    final
FROM user_types
ORDER BY type_name;

-- 5. SCHEDULER JOBS -> scripts/winthor_jobs.csv
SELECT
    job_name,
    job_type,
    enabled,
    state,
    repeat_interval,
    comments
FROM user_scheduler_jobs
ORDER BY job_name;

-- 6. SYNONYMS (apenas sem db_link) -> scripts/winthor_synonyms.csv
SELECT
    synonym_name,
    table_owner,
    table_name
FROM user_synonyms
WHERE db_link IS NULL
ORDER BY synonym_name;

-- 7. QUEUES -> scripts/winthor_queues.csv
SELECT
    name AS queue_name,
    queue_table,
    queue_type,
    max_retries,
    retry_delay,
    enqueue_enabled,
    dequeue_enabled
FROM user_queues
ORDER BY name;
