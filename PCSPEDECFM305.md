# 📊 Tabela: PCSPEDECFM305

> **Descrição (Oracle):** Lançamento parte B do LALUR com reflexo na parte A

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador único do registro (PK) | CHAVE PRIMÁRIA (PK) | — |
| IDLANCAMENTO | NUMBER | ID da tabela PCSPEDECFLANCAMENTO | CHAVE ESTRANGEIRA (FK) | [PCSPEDECFLANCAMENTO](PCSPEDECFLANCAMENTO.md) |
| IDM010 | NUMBER(8,0) | ID da tabela PCSPEDECFM010. Conta selecionada pelo usuário na tela de lançamento | CHAVE ESTRANGEIRA (FK) | [PCSPEDECFM010](PCSPEDECFM010.md) |
| VALOR | NUMBER(22,4) | Valor total dos lançamentos adicionados ou excluídos da conta | OPERACIONAL | — |
| INDICADOR | CHAR(1) | Indicador do Valor Total dos Lançamentos: D = Prejuízos ou valores que reduzam o lucro real em períodos subsequentes ou C = Valores que aumentam o lucro real em períodos subsequentes | OPERACIONAL | — |
| LALUR | CHAR(1) | S = LALUR ou N = LACS | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação do registro no banco de dados | OPERACIONAL | — |
| TIPOPERIODO | CHAR(1) | Tipo de período | OPERACIONAL | — |
| PERIODOLANC | NUMBER(2,0) | Mês de lançamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
