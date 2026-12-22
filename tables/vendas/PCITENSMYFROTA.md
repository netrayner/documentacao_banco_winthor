# 📊 Tabela: PCITENSMYFROTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPO | VARCHAR2(3) | Grupo do Lançamento. | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW(16) | Chave da integração. | OPERACIONAL | — |
| VIAGEM | VARCHAR2(80) | Viagem do Lançamento. | OPERACIONAL | — |
| CODVEICULO | NUMBER(4,0) | Veículo do Lançamento. | OPERACIONAL | — |
| ITEM | VARCHAR2(80) | Item do Lançamento. | OPERACIONAL | — |
| DATALANCAMENTO | DATE | Data lançamento. | OPERACIONAL | — |
| DATAVENCIMENTO | DATE | Data vencimento. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Parceiro do Lançamento. | OPERACIONAL | — |
| QUANTIDADE | NUMBER(12,4) | Quantidade. | OPERACIONAL | — |
| VALORUNITARIO | NUMBER(12,4) | Valor unitário. | OPERACIONAL | — |
| ROTA | VARCHAR2(80) | Rota do Lançamento. | OPERACIONAL | — |
| DOCUMENTO | VARCHAR2(40) | Documento do Lançamento. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(2000) | Observação do Lançamento. | OPERACIONAL | — |
| INTEGRADO | VARCHAR2(1) | Lançamento integrado com PCLANC. | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta gerencial do lançamento. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial do lançamento. | OPERACIONAL | — |
| NUMBANCO | NUMBER(14,2) | Número do Banco de movimentação financeira. | OPERACIONAL | — |
| CODMOEDA | VARCHAR2(4) | Moeda de movimentação financeira. | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Identificação do lançamento no contas a pagar. | OPERACIONAL | — |
| CONTASAPAGAR | VARCHAR2(1) | Define se o lançamento é de contas a pagar ou de contas pagas. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da Nota Fiscal. | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(10) | Indica o código do item da despesa na SofitView | OPERACIONAL | — |
| DTULTALTERSOFITVIEW | DATE | Data da ultima alteração de despesa | OPERACIONAL | — |
| DTEXCLUSAOSOFITVIEW | DATE | Data de exclusão da despesa | OPERACIONAL | — |
| QTPARCELAS | VARCHAR2(6) | QUANTIDADE DE PARCELAS | OPERACIONAL | — |
| RETEMIMPOSTO | VARCHAR2(1) | Retenção de imposto referente a serviços | OPERACIONAL | — |
| GERALIVROFISCAL | VARCHAR2(1) | Gerar livro fiscal | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
