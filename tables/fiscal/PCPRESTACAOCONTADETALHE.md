# 📊 Tabela: PCPRESTACAOCONTADETALHE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPRESTACAODETALHE | NUMBER(10,0) | Código Chave Primária da Item Despesa | CHAVE PRIMÁRIA (PK) | — |
| NUMPRESTACAOCONTA | NUMBER(10,0) | Código Chave Extrangeira para Prestação | CHAVE ESTRANGEIRA (FK) | [PCPRESTACAOCONTA](PCPRESTACAOCONTA.md) |
| DTDESPESA | DATE | Data da Despesa | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código Chave Extrangeira da Conta | CHAVE ESTRANGEIRA (FK) | [PCCONTA](../financeiro/PCCONTA.md) |
| CODCIDADE | NUMBER(6,0) | Código Chave Extrangeira da Cidade | CHAVE ESTRANGEIRA (FK) | [PCCIDADE](../outros/PCCIDADE.md) |
| DETALHAMENTO | VARCHAR2(50) | Descrição do Detalhamento | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(2) | Tipo de Documento | OPERACIONAL | — |
| NUMDOCUMENTO | NUMBER(22,0) | Número do Documento | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor da Despesa | OPERACIONAL | — |
| STATUSDESPESA | VARCHAR2(2) | Status da Despesa | OPERACIONAL | — |
| CODAPROVADOR1 | NUMBER(10,0) | Código Primeiro Aprovador | OPERACIONAL | — |
| CODAPROVADOR2 | NUMBER(10,0) | Código Segundo Aprovador | OPERACIONAL | — |
| STATUSAPROVADOR1 | VARCHAR2(1) | Status do Primeiro Aprovador | OPERACIONAL | — |
| STATUSAPROVADOR2 | VARCHAR2(1) | Status do Segundo Aprovador | OPERACIONAL | — |
| MOTIVOAPROVACAO1 | VARCHAR2(50) | Motivo do Primeiro Aprovador | OPERACIONAL | — |
| MOTIVOAPROVACAO2 | VARCHAR2(50) | Motivo do Segundo Aprovador | OPERACIONAL | — |
| DTHORAAPROVACAO | DATE | Data da Aprovação | OPERACIONAL | — |
| CODUSUARIOALTERACAO | NUMBER(10,0) | Código Usuário alteração | OPERACIONAL | — |
| DTHORAALTERACAO | DATE | Data da Alteração | OPERACIONAL | — |
| RECNUM | NUMBER(10,0) | Código Chave Extrangeira para PCLANC | CHAVE ESTRANGEIRA (FK) | [PCLANC](../financeiro/PCLANC.md) |

---
*Documentação gerada automaticamente.*
