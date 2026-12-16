# 📊 Tabela: PCRECEITAPRODUCAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto produzido | CHAVE PRIMÁRIA (PK) | — |
| PRODUZIDOUNIDADE | NUMBER(22,6) | Unidade da produção | OPERACIONAL | — |
| PRODUZIDOKG | NUMBER(22,6) | KG produzido por receita | OPERACIONAL | — |
| PRODUZIDOPESO | NUMBER(22,6) | Peso produzido por receita | OPERACIONAL | — |
| CAPACIDADEEQUIPMAX | NUMBER(22,6) | Capacidade máxima do equipamento | OPERACIONAL | — |
| CAPACIDADEEQUIPMIN | NUMBER(22,6) | Capacidade mínima do equipamento | OPERACIONAL | — |
| TEMPOPREPARO | NUMBER(22,6) | Tempo de preparo | OPERACIONAL | — |
| PESOINGREDIENTE | NUMBER(22,6) | Peso total dos ingredientes | OPERACIONAL | — |
| PERDAEMKG | NUMBER(22,6) | Perda em KG | OPERACIONAL | — |
| PERDAEMPRECENTUAL | NUMBER(22,6) | Perda em percentual | OPERACIONAL | — |
| PRECOUNIDADE | NUMBER(22,6) | Preço por unidade | OPERACIONAL | — |
| PRECOKG | NUMBER(22,6) | Preço por KG | OPERACIONAL | — |
| PRECOMAODEOBRA | NUMBER(22,6) | Preço por mão de obras | OPERACIONAL | — |
| PRECOEMBALAGEM | NUMBER(22,6) | Preço por embalagem | OPERACIONAL | — |
| PRECOINGREDIENTES | NUMBER(22,6) | Preço por ingredientes | OPERACIONAL | — |
| PRECOFINAL | NUMBER(22,6) | Preço final | OPERACIONAL | — |
| PRODUZIRNASEGUNDA | VARCHAR2(1) | Produz na segunga | OPERACIONAL | — |
| PRODUZIRNATERCA | VARCHAR2(1) | Produz na terça | OPERACIONAL | — |
| PRODUZIRNAQUARTA | VARCHAR2(1) | Produz na quarta | OPERACIONAL | — |
| PRODUZIRNAQUINTA | VARCHAR2(1) | Produz na quinta | OPERACIONAL | — |
| PRODUZIRNASEXTA | VARCHAR2(1) | Produz na sexta | OPERACIONAL | — |
| PRODUZIRNSASABADO | VARCHAR2(1) | Produz no sábado | OPERACIONAL | — |
| PRODUZIRNADOMINGO | VARCHAR2(1) | Produz no domingo | OPERACIONAL | — |
| SETOR | VARCHAR2(15) | Setor | OPERACIONAL | — |
| QTPRODUCAO01 | NUMBER(22,6) | Quantidade para produção 1 | OPERACIONAL | — |
| QTPRODUCAO02 | NUMBER(22,6) | Quantidade para produção 2 | OPERACIONAL | — |
| QTPRODUCAO03 | NUMBER(22,6) | Quantidade para produção 3 | OPERACIONAL | — |
| QTPRODUCAO04 | NUMBER(22,6) | Quantidade para produção 4 | OPERACIONAL | — |
| QTPRODUCAO05 | NUMBER(22,6) | Quantidade para produção 5 | OPERACIONAL | — |
| QTPRODUCAO06 | NUMBER(22,6) | Quantidade para produção 6 | OPERACIONAL | — |
| QTPRODUCAO07 | NUMBER(22,6) | Quantidade para produção 7 | OPERACIONAL | — |
| QTPRODUCAO08 | NUMBER(22,6) | Quantidade para produção 8 | OPERACIONAL | — |
| ETIQUETATITULO | VARCHAR2(100) | Título da etiqueta | OPERACIONAL | — |
| ETIQUETAINGREDIENTE | CLOB | Ingredientes na etiqueta | OPERACIONAL | — |
| NUMDIASVENCIMENTO | NUMBER(4,0) | Número de dias de vencimento / validade | OPERACIONAL | — |
| MODOFAZER | CLOB | Modo de fazer | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(8,0) | Código do usuário que incluiu | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(8,0) | Código do usuário que alterou | OPERACIONAL | — |
| PRODUZIRNASABADO | VARCHAR2(1) | Produz no sábado | OPERACIONAL | — |
| PERDAEMPERCENTUAL | NUMBER(18,6) | Percentual de perda na produção | OPERACIONAL | — |
| CUSTOKG | NUMBER(22,6) | Custo por kg | OPERACIONAL | — |
| CUSTOEMBALAGEM | NUMBER(22,6) | Custo da embalagem | OPERACIONAL | — |
| CODSETORPRODUCAO | VARCHAR2(5) | Código do setor de produção | OPERACIONAL | — |
| TOTALKG | NUMBER(22,6) | Valor total por kg | OPERACIONAL | — |
| ESTOQUEPRODUTOKG | VARCHAR2(1) | Estoque do produto por KG senão por Unidade | OPERACIONAL | — |
| PERCVARIACAOPRODUCAO | NUMBER(22,6) | Percentual de variação de produção permitida | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
