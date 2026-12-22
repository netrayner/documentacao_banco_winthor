# 📊 Tabela: PCBENSGRUPO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPO | NUMBER(6,0) | Indica o código do grupo de bens. | CHAVE PRIMÁRIA (PK) | — |
| DESCGRUPO | VARCHAR2(60) | Indica a descrição do grupo de bens. | OPERACIONAL | — |
| CODPLANOCONTA | NUMBER(5,0) | Indica o código do plano de contas. | OPERACIONAL | — |
| TAXADEPRECIACAO | NUMBER(10,2) | Indica a taxa de depreciação. | OPERACIONAL | — |
| CONTAATIVO | VARCHAR2(60) | Indica a conta do ativo. | OPERACIONAL | — |
| CONTADEPRECIACAO | VARCHAR2(12) | Indica a conta de depreciação. | OPERACIONAL | — |
| CONTADESPDEPRECIACAO | VARCHAR2(12) | Indica a conta despesa depreciação. | OPERACIONAL | — |
| CODHISTORICO | NUMBER(4,0) | Indica o código do historico. | OPERACIONAL | — |
| CONTAATIVOCORRIGIDO | VARCHAR2(12) | Conta do ativo para o valor corrigido | OPERACIONAL | — |
| CONTADEPRECIACAOCORRIGIDO | VARCHAR2(12) | Conta depereciação para o valor corrigido | OPERACIONAL | — |
| CONTADESPDEPRECIACAOCORRIGIDO | VARCHAR2(12) | Conta despesa de depreciação para o valor corrigido | OPERACIONAL | — |
| CODHISTORICOCORRIGIDO | NUMBER(4,0) | Código do histórico para o valor corrigido | OPERACIONAL | — |
| CONTAATIVOATRIBUIDO | VARCHAR2(12) | Conta do ativo para o valor atribuido | OPERACIONAL | — |
| CONTADEPRECIACAOATRIBUIDO | VARCHAR2(12) | Conta depreciação para o valor atribuido | OPERACIONAL | — |
| CONTADESPDEPRECIACAOATRIBUIDO | VARCHAR2(12) | Conta despesa de depreciação para o valor atribuido | OPERACIONAL | — |
| CODHISTORICOATRIBUIDO | NUMBER(4,0) | Código do histórico para o valor atribuido | OPERACIONAL | — |
| TIPOCONTABILIZACAO | VARCHAR2(1) | Tipo de valor para contabilização | OPERACIONAL | — |
| FORMULAVALORCORRIGIDO | VARCHAR2(500) | Formula do valor corrigido | OPERACIONAL | — |
| FORMULAVALORATRIBUIDO | VARCHAR2(500) | Formula do valor atribuido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
