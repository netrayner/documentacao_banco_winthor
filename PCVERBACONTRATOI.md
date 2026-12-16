# 📊 Tabela: PCVERBACONTRATOI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCONTRATO | NUMBER(12,0) | Número do contrato. | CHAVE PRIMÁRIA (PK) | [PCVERBACONTRATOC](PCVERBACONTRATOC.md) |
| CODPROD | NUMBER(6,0) | Código do produto. | CHAVE PRIMÁRIA (PK) | — |
| CALCVLSEMIMPOSTO | VARCHAR2(1) | Para calcular o produto utilizando ou não o valor dos impostos. | OPERACIONAL | — |
| TIPOINDICE | VARCHAR2(1) | Tipo do índice: Calculo por Percentual ou por valor. | OPERACIONAL | — |
| VLINDICE | NUMBER(18,6) | Valor do índice (podendo ser percentual ou valor, de acordo com a opção marcada acima). | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do contrato no sistema. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data exclusão do contrato. | OPERACIONAL | — |
| DTALTERACAO | DATE | Data alteração do contrato. | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(6,0) | Código do usuário que incluiu o contrato. | OPERACIONAL | — |
| CODUSUARIOEXC | NUMBER(6,0) | Código do usuário que excluiu o contrato. | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(6,0) | Código do usuário que alterou o contrato. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
