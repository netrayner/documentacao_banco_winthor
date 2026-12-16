# 📊 Tabela: PCGIRODIACENARIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código do cenário | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| NIVEL | VARCHAR2(33) | Nível ou tabela de origem do registro | OPERACIONAL | — |
| NIVELITEM | NUMBER(10,0) | Código do nível | OPERACIONAL | — |
| CODFIGURA | NUMBER(6,0) | Código da figura de giro | OPERACIONAL | — |
| TIPOMEDIDA | VARCHAR2(1) | Tipo da medida: Faturamento ou quantidade | OPERACIONAL | — |
| FORMULA | NUMBER(10,0) | Código da fórmula | OPERACIONAL | — |
| FREQUENCIA | VARCHAR2(30) | Frequência de compra | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| CODUSUARIOCAD | NUMBER(8,0) | Código do usuário que cadastrou | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
