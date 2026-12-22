# 📊 Tabela: PCSUGESTAODEVOLUCAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMSUGESTAODEVOLUCAO | NUMBER(6,0) | Código do número da sugestão de devolução | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data de criação | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota fiscal | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| QUANTIDADE | NUMBER(22,6) | Quantidade devolvida | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(100) | Observação | OPERACIONAL | — |
| DTUTILIZACAO | DATE | Data de utilização da sugestão | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário que utilizou a sugestão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
