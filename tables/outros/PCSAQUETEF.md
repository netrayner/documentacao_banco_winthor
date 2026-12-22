# 📊 Tabela: PCSAQUETEF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDECF | NUMBER(26,6) | Numeração do pedido frente de caixa | CHAVE PRIMÁRIA (PK) | — |
| DTEMISSAO | DATE | Data de emissao do saque | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Numero do cupom | OPERACIONAL | — |
| CCF | NUMBER(10,0) | Numero do CCF | OPERACIONAL | — |
| VLSAQUE | NUMBER(10,2) | Valor do Saque | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(20) | Rotina do Lançamento | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matricula do Usuário | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Numero do Caixa | CHAVE PRIMÁRIA (PK) | — |
| RAZAOBENEFICIADA | VARCHAR2(60) | Razao social beneficiada | OPERACIONAL | — |
| CNPJ | VARCHAR2(14) | CNPJ do Saque TEF | OPERACIONAL | — |
| MD5PAF | VARCHAR2(200) | Assinatura MD5 do registro do PAF | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
