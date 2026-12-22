# 📊 Tabela: PCINTEGRACAOLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATALOG | DATE | Data e hora da tentativa de importação. | OPERACIONAL | — |
| CODFUNCLOG | NUMBER(8,0) | Funcionário logado na rotina. | OPERACIONAL | — |
| TABELA | VARCHAR2(40) | Tabela a qual pertence o registro rejeitado. | OPERACIONAL | — |
| IDENTIFICACAO | VARCHAR2(500) | Texto com dados que identifiquem o registro que não foi importado (notadamente, a chave primária, se houver). | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Motivo da rejeição. | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo de log (E-Erro, A-Aviso). | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
