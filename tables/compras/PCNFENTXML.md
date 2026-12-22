# 📊 Tabela: PCNFENTXML

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CNPJ | VARCHAR2(18) | Gravar o CNPJ do Fornecedor\tGravar o CNPJ do Fornecedor | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Gravar o número da nota que está dando entrada\tGravar o número da nota que está dando entrada | OPERACIONAL | — |
| SERIE | VARCHAR2(3) | Gravar a série da nota de entrada\tGravar a série da nota de entrada | OPERACIONAL | — |
| DTEMISSAO | DATE | Gravar a data de emissão da nota de entrada\tGravar a data de emissão da nota de entrada | OPERACIONAL | — |
| DADOSXML | CLOB | Gravar os dados do XML\tGravar os dados do XML | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Gravar o NUMTRANSENT\tGravar o NUMTRANSENT | OPERACIONAL | — |
| DATA | DATE | Gravar a Data de entrada do XML\tGravar a Data de entrada do XML | OPERACIONAL | — |
| CODFUNC | NUMBER(10,0) | Gravar o Cód. Func que fez a operação\tGravar o Cód. Func que fez a operação | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(44) | Chave NFe | OPERACIONAL | — |
| CODFORNEC | NUMBER(7,0) | Código do fornecedor | OPERACIONAL | — |
| LOG_PROCESS | CLOB | Log dos possíveis motivos da não importação | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação da importação automatica | OPERACIONAL | — |
| ORDEM | NUMBER(4,0) | Ordem da importação | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de inclusão do XML | OPERACIONAL | — |
| TENTATIVAS | NUMBER(5,0) | Número de tentaivas de processamento | OPERACIONAL | — |
| NATOPERNFE | VARCHAR2(60) | Natureza da operação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
