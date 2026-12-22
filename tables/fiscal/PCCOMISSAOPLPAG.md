# 📊 Tabela: PCCOMISSAOPLPAG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | OPERACIONAL | — |
| PERCDESCINI | NUMBER(12,6) | % desconto inicial | OPERACIONAL | — |
| PERCDESCFIM | NUMBER(12,6) | % desconto final | OPERACIONAL | — |
| PERCOMINT | NUMBER(8,4) | % comissão rca interno | OPERACIONAL | — |
| PERCOMEXT | NUMBER(8,4) | % comissão rca externo | OPERACIONAL | — |
| PERCOMREP | NUMBER(8,4) | % comissão rca representante | OPERACIONAL | — |
| CODFAIXA | NUMBER(8,0) | Código da faixa | CHAVE PRIMÁRIA (PK) | — |
| TIPO | VARCHAR2(2) | Tipo de plano de pagamento | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do departamento | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da seção | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| CLASSEPRODUTO | VARCHAR2(1) | Classe do produto | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
