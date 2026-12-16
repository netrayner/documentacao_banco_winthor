# 📊 Tabela: PCPARCELDEPTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPARCEL | NUMBER(6,0) | Sequêncial do registro | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| CODDEPTO | NUMBER(6,0) | Código do Departamento | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da Seção | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(6,0) | Código da Categoria | OPERACIONAL | — |
| CODSUBCATEGORIA | NUMBER(6,0) | Código da Subcategoria | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| VLMINPARCELA | NUMBER(6,2) | Valor mínimo da parcela | OPERACIONAL | — |
| QTMAXPARCELA | NUMBER(4,0) | Quantidade Máxima de Parcelas | OPERACIONAL | — |
| VENCIMENTO | NUMBER(4,0) | Quantidade de Dias para vencimento | OPERACIONAL | — |
| USADIAFIXO | VARCHAR2(1) | Usar Dia Fixo (S / N) | OPERACIONAL | — |
| DIAFIXO | NUMBER(2,0) | Dia Fixo | OPERACIONAL | — |
| PERTXFIN | NUMBER(8,4) | Valor de acréscimo/ desconto | OPERACIONAL | — |
| TXJUROS | NUMBER(4,2) | Valor da taxa de juros | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Status(A / I) | OPERACIONAL | — |
| CODFUNCINATIVACAO | NUMBER(6,0) | Código do Funcionário Responsável pela Inativação | OPERACIONAL | — |
| DTINATIVACAO | DATE | Data de Inativação | OPERACIONAL | — |
| MOTIVOINATIVACAO | VARCHAR2(90) | Motivo da Inativação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
