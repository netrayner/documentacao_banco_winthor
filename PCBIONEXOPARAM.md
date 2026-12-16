# 📊 Tabela: PCBIONEXOPARAM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| USUARIOWS | VARCHAR2(100) | Esta coluna armazena o usuário que será utilizado na comunicação com o webservice da Bioinexo | OPERACIONAL | — |
| SENHAWS | VARCHAR2(100) | Esta coluna armazena a senha que será utilizado na comunicação com o webservice da Bioinexo | OPERACIONAL | — |
| URLWS | VARCHAR2(200) | Esta coluna armazena a URL que será utilizado na comunicação com o webservice da Bioinexo | OPERACIONAL | — |
| ULTTOKEMPDC | NUMBER(10,0) | Token de validação | OPERACIONAL | — |
| ULTTOKEMWJC | NUMBER(10,0) | Token de validação | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Esta coluna armazena o RCA que será utilizado na comunicação com o webservice da Bioinexo | OPERACIONAL | — |
| MOSTRARIMPOSTOS | VARCHAR2(1) | Esta coluna determina se será apresentado ao usuário da rotina os impostos dos produtos contidos na cotação | OPERACIONAL | — |
| MEDICAMENTO | VARCHAR2(1) | Esta coluna determina se o produto é ou não um medicamento | OPERACIONAL | — |
| UTILIZAFATORCONVERSAO | VARCHAR2(1) | Esta coluna informa se o produto utilizará o fator de convesão para a Bionexo | OPERACIONAL | — |
| PRAZOENTREGADIAS | NUMBER(5,0) | Esta coluna armazena o prazo para entrega dos produtos | OPERACIONAL | — |
| VLRFATURAMENTOMIN | NUMBER(8,2) | Esta coluna armazena o valor mínimo aceito pela distribuição para faturamento de uma cotação | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Esta coluna determina o código da praça que será utilizado no pedido da cotação | OPERACIONAL | — |
| INCLUIRCLIAUTO | VARCHAR2(1) | Esta coluna determina se o cliente da cotação será incluso ou não automaticamente | OPERACIONAL | — |
| NUMDECIMAISVENDA | NUMBER(4,0) | Esta coluna determina o número de casas decimais aceitas pela integração | OPERACIONAL | — |
| FORMAPAGAMENTO | NUMBER(10,0) | Forma de pagamento a ser utilizada na integração | OPERACIONAL | — |
| TIPOFRETE | VARCHAR2(3) | Tipo de frente utilizado na integração | OPERACIONAL | — |
| QTDEDIASVALIDPROPOSTA | NUMBER(5,0) | Esta coluna determina a quantidade de dias aceito na proposta/retorno da cotação | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do parâmetro, obrigatório | CHAVE PRIMÁRIA (PK) | — |
| DESCINTERMEDIADOR | VARCHAR2(60) | Descrição Intermediador | OPERACIONAL | — |
| CNPJINTERMEDIADOR | VARCHAR2(20) | CNPJ Intermediador | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
