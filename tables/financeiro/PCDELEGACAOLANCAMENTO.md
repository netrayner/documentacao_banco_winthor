# 📊 Tabela: PCDELEGACAOLANCAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDELEGACAOLANCAMENTO | NUMBER(10,0) | Código Chave Primária do Lançamento | CHAVE PRIMÁRIA (PK) | — |
| CODDELEGACAO | NUMBER(10,0) | Código Chave Extrangeira para Delegação | CHAVE ESTRANGEIRA (FK) | [PCDELEGACAOATIVIDADE](../outros/PCDELEGACAOATIVIDADE.md) |
| TIPOFUNCSOLICITANTE | VARCHAR2(1) | Tipo Solicitante (F=funcionário, M=Motorista, V=Vendedor(RCA)) | OPERACIONAL | — |
| CODSOLICITANTE | NUMBER(8,0) | Código do Solicitante | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
