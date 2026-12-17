# 📊 Tabela: PCITEMLOG

> **Descrição (Oracle):** Tabela de log dos itens do pedido de compra.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ACAO | VARCHAR2(10) | Ação feito no registro | OPERACIONAL | — |
| USUARIO | VARCHAR2(40) | Usuário da rede que modificou | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(40) | Programa utilizado na modificação | OPERACIONAL | — |
| DTACAO | DATE | Data da modificação | OPERACIONAL | — |
| ROTINALANC | NUMBER(6,0) | Rotina responsável pelo registro | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| NUMSEQ | NUMBER(6,0) | Número de sequencia do item no pedido | OPERACIONAL | — |
| PCOMPRA | NUMBER(18,6) | Preço de compra | OPERACIONAL | — |
| QTPEDIDA | NUMBER(20,6) | Quantidade pedida | OPERACIONAL | — |
| QTENTREGUE | NUMBER(20,6) | Quantidade já entregue | OPERACIONAL | — |
| PERCDESC | NUMBER(12,4) | Percentual de desconto comercial | OPERACIONAL | — |
| PERCFRETE | NUMBER(18,6) | Percentual de frete CIF | OPERACIONAL | — |
| PERCDESPDENTRONF | NUMBER(18,6) | Percentual outras despesas dentro da NF | OPERACIONAL | — |
| PERCSEGURO | NUMBER(18,6) | Percentual de seguro | OPERACIONAL | — |
| PERIPI | NUMBER(12,4) | Percentual de IPI | OPERACIONAL | — |
| PERCST | NUMBER(12,4) | Percentual de ST NF | OPERACIONAL | — |
| PERCIVA | NUMBER(12,4) | Percentual de IVA | OPERACIONAL | — |
| PERCALIQINT | NUMBER(12,4) | Percentual de alíquota interna | OPERACIONAL | — |
| PERCALIQEXT | NUMBER(12,4) | Percentual de alíquota externa para ST NF | OPERACIONAL | — |
| TIPOCALCST | VARCHAR2(1) | Tipo de cálculo do ST (NF, Guia, Ambos ou BCR) | OPERACIONAL | — |
| VLPAUTA | NUMBER(18,6) | Valor de pauta do ST | OPERACIONAL | — |
| VLADICIONALBCST | NUMBER(18,6) | Valor adicional para base de calculo do ST | OPERACIONAL | — |
| PERCALIQEXTGUIA | NUMBER(12,4) | Percentual de alíquota externa para ST Guia | OPERACIONAL | — |
| REDBASEIVA | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo de Substituição Tributária na Entrada. | OPERACIONAL | — |
| REDBASEALIQEXT | NUMBER(18,6) | Será utilizado para Redução da Base de Cálculo da Aliquota Externa ref a substituição Tributária na Entrada. | OPERACIONAL | — |
| CODFUNCALTER | NUMBER(8,0) | Código do funcionário que fez a alteração no pedido de compra, cadastro pela rotina 528 | OPERACIONAL | — |
| MOTIVO | VARCHAR2(60) | Motivo cancelamento | OPERACIONAL | — |
| PERCBONIFIC | NUMBER(18,6) | percentual de bonificação dinheiro | OPERACIONAL | — |
| VLBONIFIC | NUMBER(18,6) | valor de bonificação dinheiro | OPERACIONAL | — |
| PERCBON | NUMBER(12,4) | percentual de bonificação mercadoria | OPERACIONAL | — |
| PERCBONOUTRAS | NUMBER(18,6) | percentual de bonificação outras | OPERACIONAL | — |
| VLBONIFICOUTRAS | NUMBER(18,6) | valor de bonificação outras | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
