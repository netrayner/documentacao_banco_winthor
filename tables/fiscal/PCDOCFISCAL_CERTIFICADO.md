# 📊 Tabela: PCDOCFISCAL_CERTIFICADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial que o Certificado Assina | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| CERTIFICADO | VARCHAR2(500) | Nome do Certificado | OPERACIONAL | — |
| SENHA | VARCHAR2(200) | Senha para abrir o Certificado | OPERACIONAL | — |
| BROWSER | NUMBER(1,0) | Fonte do Certificado | OPERACIONAL | — |
| SERIAL | VARCHAR2(100) | Serial do Certificado | OPERACIONAL | — |
| VALIDADE | DATE | Data de validade do Certificado | OPERACIONAL | — |
| CNPJ | VARCHAR2(14) | CNPJ para o qual o Certificado foi Emitido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
