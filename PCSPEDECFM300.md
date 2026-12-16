# 📊 Tabela: PCSPEDECFM300

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Identificador único do registro (PK) | CHAVE PRIMÁRIA (PK) | — |
| IDLANCAMENTO | NUMBER | ID da tabela PCSPEDECFLANCAMENTO | CHAVE ESTRANGEIRA (FK) | [PCSPEDECFLANCAMENTO](PCSPEDECFLANCAMENTO.md) |
| VALOR | NUMBER(22,4) | Valor do lançamento | OPERACIONAL | — |
| ORIGEM | CHAR(1) | M=Manual, F=Fórmula, S=Saldo, L=Lançamento. Preencher quando incluir Lançamento de contas ou Saldo de contas na parte A do LALUR | OPERACIONAL | — |
| ORIGEMCODPLANOCONTA | NUMBER(22,0) | Cód do plano de contas de origem. Preencher quando incluir Lançamento de contas ou Saldo de contas na parte A do LALUR | OPERACIONAL | — |
| ORIGEMCODCONTA | VARCHAR2(12) | Cód da conta de origem. Preencher quando incluir Lançamento de contas ou Saldo de contas na parte A do LALUR | OPERACIONAL | — |
| ORIGEMSEQ | NUMBER(22,0) | Sequência do lançamento. Preencher quando incluir Lançamento de contas ou Saldo de contas na parte A do LALUR | OPERACIONAL | — |
| ORIGEMNUMLANCTO | NUMBER(22,0) | Nº do lançamento. Preencher quando incluir Lançamento de contas ou Saldo de contas na parte A do LALUR | OPERACIONAL | — |
| ORIGEMMES | NUMBER(22,0) | Mês do lançamento. Preencher quando incluir Lançamento de contas ou Saldo de contas na parte A do LALUR | OPERACIONAL | — |
| ORIGEMANO | NUMBER(22,0) | Ano do lançamento. Preencher quando incluir Lançamento de contas ou Saldo de contas na parte A do LALUR | OPERACIONAL | — |
| LALUR | CHAR(1) | S = LALUR ou N = LACS | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação do registro no banco de dados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
