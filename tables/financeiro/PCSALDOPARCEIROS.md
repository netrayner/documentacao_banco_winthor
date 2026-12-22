# 📊 Tabela: PCSALDOPARCEIROS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPLANOCONTA | NUMBER(5,0) | Código do plano de contas utilizado no exercício. | CHAVE PRIMÁRIA (PK) | — |
| MES | NUMBER(2,0) | Mês referente ao saldo consolidado | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Ano referente ao saldo consolidado | CHAVE PRIMÁRIA (PK) | — |
| CODREDUZIDO_PC | VARCHAR2(12) | Código da conta do plano. | CHAVE PRIMÁRIA (PK) | — |
| CODPARCEIRO | NUMBER(10,0) | Código referente ao parceiro do gestão. | CHAVE PRIMÁRIA (PK) | — |
| TIPOPARCEIRO | VARCHAR2(1) | Define qual o tipo do parceiro; fornecedor, RCA, cliente e etc. | CHAVE PRIMÁRIA (PK) | — |
| VALORDEBITO | NUMBER(22,2) | Valor de débito | OPERACIONAL | — |
| VALORCREDITO | NUMBER(22,2) | Valor de crédito | OPERACIONAL | — |
| VLRDEBENCERRAMENTO | NUMBER(22,2) | Valor débito antes do encerramento | OPERACIONAL | — |
| VLRCREDENCERRAMENTO | NUMBER(22,2) | Valor crédito antes do encerramento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
