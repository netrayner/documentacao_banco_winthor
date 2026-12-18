# 📊 Tabela: PCLOGCONTROLELIVROFISCAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLOG | NUMBER(6,0) | Código do Log. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data de geração do log. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| MES | NUMBER(2,0) | Mês de encerramento. | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano de encerramento. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Cód.Funcionario que gerou o Log. | OPERACIONAL | — |
| TERMINAL | VARCHAR2(200) | Terminal de execução. | OPERACIONAL | — |
| STATUSCONTROLE | VARCHAR2(1) | Status do Controle (E — Encerrado/A — Abertura). | OPERACIONAL | — |
| DIAS | VARCHAR2(15) | Gravar dias encerrados. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
