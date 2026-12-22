# 📊 Tabela: PCVERBACONTRATOC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCONTRATO | NUMBER(12,0) | Número do contrato. | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor. | OPERACIONAL | — |
| CALCVLSEMIMPOSTO | VARCHAR2(1) | Para calcular o produto utilizando ou não o valor dos impostos. | OPERACIONAL | — |
| GERADESCONTOFIN | VARCHAR2(1) | Se o valor da verba gerado será utilizado ou não para desconto de duplicada do contas a pagar. | OPERACIONAL | — |
| TIPOCONTRATO | VARCHAR2(1) | Tipo de contrato: Por Fornecedor ou Por Produto. | OPERACIONAL | — |
| TIPOINDICE | VARCHAR2(1) | Tipo do índice: Calculo por Percentual ou por Valor. | OPERACIONAL | — |
| VLINDICE | NUMBER(18,6) | Valor do índice (podendo ser percentual ou valor, de acordo com a opção marcada acima). | OPERACIONAL | — |
| PRAZOPAGTO | NUMBER(3,0) | Prazo de pagamento da verba gerada. | OPERACIONAL | — |
| TIPOVERBA | VARCHAR2(1) | Tipo da verba: Mercadoria, Dinheiro ou Outros. | OPERACIONAL | — |
| CODTIPOVERBA | NUMBER(10,0) | Código do tipo da verba. | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da conta gerencial. | OPERACIONAL | — |
| DTINICIAL | DATE | Data inicial da virgência do contrato. | OPERACIONAL | — |
| DTFINAL | DATE | Data final da virgência do contrato. | OPERACIONAL | — |
| DTCONTRATO | DATE | Data do acordo do contrato com o fornecedor. | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do contrato no sistema. | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data exclusão do contrato. | OPERACIONAL | — |
| DTALTERACAO | DATE | Data alteração do contrato. | OPERACIONAL | — |
| HISTORICO1 | VARCHAR2(40) | Historico para geração da verba. | OPERACIONAL | — |
| HISTORICO2 | VARCHAR2(40) | Historico para geração de verbas, continuação. | OPERACIONAL | — |
| SUPERVISOR | VARCHAR2(40) | Supervisor responsável pela fornecedor. | OPERACIONAL | — |
| REPRESENTANTE | VARCHAR2(40) | Nome do fornecedor/responsável. | OPERACIONAL | — |
| REPRESENTCPF | VARCHAR2(30) | CPF/CNPJ do fornecedor/responsável. | OPERACIONAL | — |
| REPRESENTRG | VARCHAR2(30) | RG do fornecedor/responsável. | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Código da rotina que gerou o contrato. | OPERACIONAL | — |
| CODUSUARIOINC | NUMBER(6,0) | Código do usuário que incluiu o contrato. | OPERACIONAL | — |
| CODUSUARIOEXC | NUMBER(6,0) | Código do usuário que excluiu o contrato. | OPERACIONAL | — |
| CODUSUARIOALT | NUMBER(6,0) | Código do usuário que alterou o contrato. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
