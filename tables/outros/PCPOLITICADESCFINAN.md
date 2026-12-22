# 📊 Tabela: PCPOLITICADESCFINAN

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPOLITICADESC | NUMBER(10,0) | Código da Política de Desconto Financeiro | CHAVE PRIMÁRIA (PK) | — |
| CODCLIENTE | NUMBER(6,0) | Cliente Relacionado | OPERACIONAL | — |
| CODPRODUTO | NUMBER(6,0) | Produto Para o desconto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Região do cliente | OPERACIONAL | — |
| DTINICIO | DATE | Data de Inicio da Vigencia do desconto | OPERACIONAL | — |
| DTFIM | DATE | Data Final da Vigência do Desconto | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Código do Departamento | OPERACIONAL | — |
| PERDESC | NUMBER(8,2) | Percentual do Desconto | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Código do Funcionário de cadastrou a política de desconto | OPERACIONAL | — |
| DTCADASTRO | DATE | Data do Cadastro da Política | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do Funcionário que alterou a politica | OPERACIONAL | — |
| DTULTALTER | DATE | Data da Alteração | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do Fornecedor para o Desconto Financeiro | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Código da seção para a politica de desconto | OPERACIONAL | — |
| VLMAXDESCONTO | NUMBER(22,6) | Valor máximo de desconto que poderá ser aplicado na campanha | OPERACIONAL | — |
| VENDABALCAO | VARCHAR2(1) | Define se a campanha deverá ser validada na venda Balcão. | OPERACIONAL | — |
| VENDABALCAORESERVA | VARCHAR2(1) | Define se a campanha deverá ser validada na venda Balcão Reserva. | OPERACIONAL | — |
| VENDATELEMARK | VARCHAR2(1) | Define se a campanha deverá ser validada no Telemarketing. | OPERACIONAL | — |
| VENDACALLCENTER | VARCHAR2(1) | Define se a campanha deverá ser validada no Call Center. | OPERACIONAL | — |
| VENDAFV | VARCHAR2(1) | Define se a campanha deverá ser validada no Força de Vendas. | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(500) | Observação da politica de desconto financeira | OPERACIONAL | — |
| TIPODATADESCFIN | VARCHAR2(1) | Indica qual data sera utilizada para gerar o desconto financeiro da campanha. | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
