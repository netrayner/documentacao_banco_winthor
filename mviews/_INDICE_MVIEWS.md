# 🗂️ Materialized Views do Oracle WinThor

- **Total de materialized views mapeadas:** **2**

| MView | Refresh Mode | Refresh Method | Build | Fast Refresh | Staleness | Query |
| --- | --- | --- | --- | :---: | --- | --- |
| `VW_INT_C5_EMBPROD_MAT` | DEMAND | FORCE | PREBUILT | NO | STALE | `SELECT * FROM VW_INT_C5_EMBPROD` |
| `VW_INT_C5_FAMDIV_MAT` | DEMAND | FORCE | IMMEDIATE | NO | STALE | `SELECT * FROM VW_INT_C5_FAMDIVISAO` |
