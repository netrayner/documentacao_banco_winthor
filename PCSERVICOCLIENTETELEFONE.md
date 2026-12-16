# 📊 Tabela: PCSERVICOCLIENTETELEFONE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| FONTE | VARCHAR2(255) | Fonte de origem deste telefone | OPERACIONAL | — |
| NUMERO | VARCHAR2(50) | Número de telefone | OPERACIONAL | — |
| CODCLIENTE | NUMBER(10,0) | Codigo identificador do cliente | CHAVE ESTRANGEIRA (FK) | [PCSERVICOCLIENTE](PCSERVICOCLIENTE.md) |
| CODTELEFONE | NUMBER(10,0) | Código de identificação do endereço | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
