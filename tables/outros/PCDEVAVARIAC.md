# 📊 Tabela: PCDEVAVARIAC

> **Descrição (Oracle):** Tabela para Cadastro de Trocas e Avarias de Fornecedor.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de saída avaria. | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Código fornecedor a devolver | OPERACIONAL | — |
| DATA | DATE | Data/hora da geração da pré-devolução | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código do funcionário de lançamento | OPERACIONAL | — |
| ROTINALANC | NUMBER(6,0) | Código da rotina de lançamento | OPERACIONAL | — |
| CODGRUPOAVARIA | NUMBER(6,0) | Cód. Grupo de Avaria | OPERACIONAL | — |
| NUMREMESSA | NUMBER(10,0) | Número de remessa ao fornecedor do processo de garantia; | OPERACIONAL | — |
| DTEXPORTACAOWMS | DATE | Data da exportação do WMS | OPERACIONAL | — |
| DTIMPORTACAOWMS | DATE | Data de importação do WMS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
