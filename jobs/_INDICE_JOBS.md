# ⏱️ Scheduler Jobs do Oracle WinThor

- **Total de jobs mapeados:** **3**

| Job | Tipo | Ativo | Estado | Intervalo | Comentários |
| --- | --- | :---: | --- | --- | --- |
| `DBMS_JOB$_1` | PLSQL_BLOCK | TRUE | SCHEDULED | TRUNC(sysdate + 1) + 8/24 | — |
| `JOB_ATUALIZA_SALDO` | — | TRUE | SCHEDULED | — | — |
| `JOB_ROTINA_706` | PLSQL_BLOCK | TRUE | SCHEDULED | FREQ=DAILY;BYHOUR=17;BYMINUTE=38 | JOB CRIADA PARA ATENDER PROCESSO AUTOMATICO DA ROTINA 706 DO WINTHOR |
