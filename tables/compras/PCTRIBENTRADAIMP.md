# 📊 Tabela: PCTRIBENTRADAIMP

> **Descrição (Oracle):** Tabela de Terminais Portuários.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NCM | VARCHAR2(15) | Código NCM da mercadoria de importação. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial que recebe a mercadoria de importação. | CHAVE PRIMÁRIA (PK) | — |
| CODPAIS | NUMBER(10,0) | Código do País de Origem da mercadoria de importação. | CHAVE PRIMÁRIA (PK) | — |
| CODFIGURA | NUMBER(8,0) | Código da Figura Tributária da mercadoria de importação. | OPERACIONAL | — |
| APLICREDBASEIVAPLIQ | VARCHAR2(1) | Aplicar redução base IVA preço liquido | OPERACIONAL | — |
| APLICREDBASEIVAPLIQBCR | VARCHAR2(1) | Aplicar redução base IVA preço liquido BCR | OPERACIONAL | — |
| CODTRIBPISCOFINS | NUMBER(4,0) | Código da figura tributária para cálculo do PIS/COFINS | OPERACIONAL | — |
| CODEXCECAOPISCOFINS | NUMBER(6,0) | Código da exceção PIS/COFINS | CHAVE ESTRANGEIRA (FK) | [PCEXPISCOFINS](../fiscal/PCEXPISCOFINS.md) |
| CODPORTO | NUMBER(10,0) | CÓdigo do porto | CHAVE PRIMÁRIA (PK) | — |
| OBS | VARCHAR2(200) | Observação Tributação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
