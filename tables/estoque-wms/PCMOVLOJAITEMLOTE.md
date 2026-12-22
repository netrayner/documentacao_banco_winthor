# 📊 Tabela: PCMOVLOJAITEMLOTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMOVLOJA | NUMBER(6,0) | Código sequencial | CHAVE PRIMÁRIA (PK) | [PCMOVLOJAITEM](../outros/PCMOVLOJAITEM.md) |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCMOVLOJAITEM](../outros/PCMOVLOJAITEM.md) |
| NUMSEQ | NUMBER(20,0) | Número sequência de inclusão. | CHAVE PRIMÁRIA (PK) | — |
| QTLANCAMENTO | NUMBER(22,6) | Quantidade do lançamento | OPERACIONAL | — |
| QTFRENTELOJAANT | NUMBER(22,6) | Quantidade anterior da loja antes da alteração | OPERACIONAL | — |
| QTFRENTELOJAATUAL | NUMBER(22,6) | Quantidade atualizada da loja | OPERACIONAL | — |
| MOTIVO | VARCHAR2(200) | Motivo de alteração da quantidade aplicada | OPERACIONAL | — |
| CODFUNCAD | NUMBER(8,0) | Código do funcionário de cadastro | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da venda. | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de validade do lote | OPERACIONAL | — |
| DTFABRICACAO | DATE | Data de fabricação do lote | OPERACIONAL | — |
| QTREGISTRADA | NUMBER(22,6) | Quantidade registrada da primeira contagem | OPERACIONAL | — |
| QTREGISTRADA2 | NUMBER(22,6) | Quantidade registrada da segunda contagem | OPERACIONAL | — |
| QTREGISTRADA3 | NUMBER(22,6) | Quantidade registrada da terceira contagem | OPERACIONAL | — |
| CODFUNCCONT1 | NUMBER(8,0) | Código do funcionario da primeira contagem | OPERACIONAL | — |
| CODFUNCCONT2 | NUMBER(8,0) | Código do funcionario da segunda contagem | OPERACIONAL | — |
| CODFUNCCONT3 | NUMBER(8,0) | Código do funcionario da terceira contagem | OPERACIONAL | — |
| DATACONT1 | DATE | Data da primeira contagem | OPERACIONAL | — |
| DATACONT2 | DATE | Data da segunda contagem | OPERACIONAL | — |
| DATACONT3 | DATE | Data da terceira contagem | OPERACIONAL | — |
| CANCELADO | VARCHAR2(1) | Verificar se está cancelado | OPERACIONAL | — |
| QTCANCEL | NUMBER(22,6) | Quantidade Cancelada | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Cód. Auxiliar | OPERACIONAL | — |
| QTDEVOLVIDA | NUMBER(22,6) | Quantidade devolvida ao estoque | OPERACIONAL | — |
| CODAGREGACAO | VARCHAR2(20) | Responsavel por armazenar o código de agregação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
