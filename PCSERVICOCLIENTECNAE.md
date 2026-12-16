# 📊 Tabela: PCSERVICOCLIENTECNAE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCNAE | NUMBER(10,0) | Código identificador do cnae | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(255) | Descrição do cnae | OPERACIONAL | — |
| PRIMARIO | CHAR(1) | Se o cnae é primário, será igual a "S". Caso contrário "N" | OPERACIONAL | — |
| CODCLIENTE | NUMBER(10,0) | Código identificador do cliente | CHAVE ESTRANGEIRA (FK) | [PCSERVICOCLIENTE](PCSERVICOCLIENTE.md) |
| NUMERO | VARCHAR2(50) | Numero do cnae | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
