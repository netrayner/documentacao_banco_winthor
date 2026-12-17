# 📊 Tabela: PCESTADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| UF | VARCHAR2(2) | UF | CHAVE PRIMÁRIA (PK) | — |
| ESTADO | VARCHAR2(15) | Estado | OPERACIONAL | — |
| CODIGO | VARCHAR2(2) | Código da UF. | OPERACIONAL | — |
| IESUBSTTRIBUT | VARCHAR2(20) | Iesubsttribut | OPERACIONAL | — |
| CODIBGE | NUMBER(10,0) | Código IBGE | OPERACIONAL | — |
| CODPAIS | NUMBER(4,0) | País | OPERACIONAL | — |
| CALCVLCONTABILNFCF | VARCHAR2(1) | Indica se gera notas de cupom fiscal com valores zerados no livro fiscal. | OPERACIONAL | — |
| CODFORNECGERACAOGNRE | NUMBER(6,0) | Indica o código do fornecedor da GNRE. | OPERACIONAL | — |
| CODFORNECGERACAOFECP | NUMBER(6,0) | Indica o código do fornecedor do FECP ¿ Fundo Estadual de Combate a Pobreza | OPERACIONAL | — |
| CODFORNECGERACAOFUNCEP | NUMBER(6,0) | Código Fornecedor geração do FUNCEP. | OPERACIONAL | — |
| CODESTADUAL | NUMBER(6,0) | Código estadual. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
