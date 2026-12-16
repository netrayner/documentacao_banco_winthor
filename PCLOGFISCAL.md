# 📊 Tabela: PCLOGFISCAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data de alteração | OPERACIONAL | — |
| REGISTRO | VARCHAR2(7) | Registro de identificação da movimentação fiscal | OPERACIONAL | — |
| CODIGO | NUMBER(10,0) | Código de identificação do lançamento | OPERACIONAL | — |
| VALORALFA | VARCHAR2(2000) | Valor novo | OPERACIONAL | — |
| VALORALFAANT | VARCHAR2(2000) | Valor anterior | OPERACIONAL | — |
| TABELA | VARCHAR2(30) | Nome da Tabela | OPERACIONAL | — |
| COLUNA | VARCHAR2(30) | Nome da Coluna | OPERACIONAL | — |
| DTSPED | DATE | Data de geração do Sped | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial da Operação | OPERACIONAL | — |
| OBS | VARCHAR2(30) | Observação do Log | OPERACIONAL | — |
| DTMOVANT | DATE | Data de movimentação anterior ao log | OPERACIONAL | — |
| DTINICIAL | DATE | Data inicial da descrição anterior | OPERACIONAL | — |
| DTFINAL | DATE | Data final da descrição anterior | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
