# 📊 Tabela: PCNEGFORNEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PERCIPI | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERICM | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCBON | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCFRETE | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| CUSTOREP | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCDESC | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC1 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC2 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC3 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC4 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC5 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC6 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC7 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC8 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC9 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC10 | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERICMSANTECIPADO | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PERCOUTRASDESP | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCFRETEFOB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESPADICIONAL | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESPFIN | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCICMRED | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCALIQINT | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERPIS | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| VLPAUTA | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCSUFRAMA | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| CUSTOREPTAB | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCDESC1TAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC2TAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC3TAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC4TAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC5TAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC6TAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC7TAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC8TAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC9TAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESC10TAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESCTAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCFRETETAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCFRETEFOBTAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCDESPFINTAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| VLBONIFICTAB | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| PERCBONTAB | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| CODFISCAL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFISCALINTER | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFISCALBONIFIC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFISCALBONIFICINTER | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTULTALTERPOLITICA | DATE | Sem descrição | OPERACIONAL | — |
| EMANALISE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCDESCFIN | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| PERCALIQEXT | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| VLIPIPESO | NUMBER(12,4) | Sem descrição | OPERACIONAL | — |
| DTCONFIRMACAO | DATE | Sem descrição | OPERACIONAL | — |
| REDBASEIVA | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo de Substituição Tributária na Entrada. | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo da Aliquota Externa ref a substituição Tributária na Entrada. | OPERACIONAL | — |
| PERCIMPPRODUTORURAL | NUMBER(18,6) | Indica o percentual do imposto do produtor rural. | OPERACIONAL | — |
| PERCSEGURO | NUMBER(12,4) | Indica o percentual de seguro. | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(12,4) | Indica o percentual de outras despesas dentro da NF. | OPERACIONAL | — |
| DTULTALTCOM | DATE | Data última atualização política | OPERACIONAL | — |
| CUSTOREPANT | NUMBER(18,6) | Preço de Compra Anterior | OPERACIONAL | — |
| DTVIGENCIAPOLITICA | DATE | Data da vigência da política comercial | OPERACIONAL | — |
| CODROTINAULTALTER | NUMBER(8,0) | Código da rotina última alteração | OPERACIONAL | — |
| CODUSUULTALTCOM | NUMBER(8,0) | Código do usuário última alteração | OPERACIONAL | — |
| CODROTINAULTALTCOM | NUMBER(8,0) | Código da rotina última alteração comercial | OPERACIONAL | — |
| CODUSUULTALTCOMTAB | NUMBER(8,0) | Código do usuário última alteração politica comercial futura | OPERACIONAL | — |
| CODROTINAULTALTCOMTAB | NUMBER(8,0) | Código do rotina última alteração politica comercial futura | OPERACIONAL | — |
| PERCBONIFIC | NUMBER(18,6) | % Bonificação Dinheiro | OPERACIONAL | — |
| VERBADINPORPERC | VARCHAR2(1) | Calcular verba dinheiro por percentual | OPERACIONAL | — |
| PERCBONOUTRAS | NUMBER(18,6) | % Bonificação Outras Verbas | OPERACIONAL | — |
| PERCBONIFICTAB | NUMBER(18,6) | % Bonificação Dinheiro | OPERACIONAL | — |
| PERCBONOUTRASTAB | NUMBER(18,6) | % Bonificação Outras Verbas Futuro | OPERACIONAL | — |
| CODCOMERCIAL | VARCHAR2(20) | Código comercial | OPERACIONAL | — |
| PRAZOENTREGA | NUMBER(4,0) | Prazo de entrega da mercadoria | OPERACIONAL | — |
| PERCDESPDENTRONFTAB | NUMBER(12,4) | Percentual de despesa dentro NF Futuro | OPERACIONAL | — |
| PERCSEGUROTAB | NUMBER(12,4) | Percentual do seguro futuro | OPERACIONAL | — |
| CUSTOREPANT2 | NUMBER(18,6) | Preço Tabela Anterior 2 | OPERACIONAL | — |
| CUSTOREPANT3 | NUMBER(18,6) | Preço de Tabela anterior 3 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
