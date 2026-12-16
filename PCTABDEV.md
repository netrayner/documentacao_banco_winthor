# 📊 Tabela: PCTABDEV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDEVOL | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| MOTIVO | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| PERCESTCOM | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| ESTORNACOMISSAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODMOTNESTLE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODMOTFORNECNESTLE | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PERCESTCOMMOT | NUMBER(6,2) | Percentual de estorno para comissão de motorista. Será aplicado só na geração do relatório de apuração de comissão para motorista. | OPERACIONAL | — |
| MANTERDEBITODESCFIN | VARCHAR2(1) | Manter o débito relativo ao desconto financeiro. | OPERACIONAL | — |
| MANTERCREDITO | VARCHAR2(1) | Manter o débito relativo ao desconto financeiro. | OPERACIONAL | — |
| BLOQUEIACLIENTE | VARCHAR2(1) | Motivo da devolução determina uma possível condição de bloqueio do cliente. | OPERACIONAL | — |
| RETORNOVENDANAOENTREGUEAODEST | VARCHAR2(1) | Define é uma operação de Retorno de Venda não entregue ao destinatário | OPERACIONAL | — |
| CODMOTDEVDORI | NUMBER(5,0) | Código do motivo de devolução com a integração DORI | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
