# 📊 Tabela: PCINVENTROT

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMINVENT | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT1 | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QT2 | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QT3 | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTESTGER | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| DATACONT1 | DATE | Sem descrição | OPERACIONAL | — |
| DATACONT2 | DATE | Sem descrição | OPERACIONAL | — |
| DATACONT3 | DATE | Sem descrição | OPERACIONAL | — |
| QT1CX | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QT2CX | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QT3CX | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QT1CT | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QT2CT | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QT3CT | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QT1UN | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QT2UN | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QT3UN | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QT1LJ | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QT2LJ | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| QT3LJ | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| NUMSEQ | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCATUALIZACAO | NUMBER(8,0) | Código do funcionario da atualização. | OPERACIONAL | — |
| DTATUALIZACAO | DATE | Data da atualização. | OPERACIONAL | — |
| CODFUNCMONTAGEM | NUMBER(8,0) | Indica o código do funcionário montador do bônus. | OPERACIONAL | — |
| CODLOCAL | VARCHAR2(20) | Código do local. | CHAVE PRIMÁRIA (PK) | — |
| QTAVARIA1 | NUMBER(18,4) | Quantidade avaria primeira contagem. | OPERACIONAL | — |
| QTAVARIA2 | NUMBER(18,4) | Quantidade avaria segunda contagem. | OPERACIONAL | — |
| QTAVARIA3 | NUMBER(18,4) | Quantidade avaria terceira contagem. | OPERACIONAL | — |
| INVENTAVARIA | VARCHAR2(1) | Inventariar avarias. | OPERACIONAL | — |
| AVARIAATUALIZADA | VARCHAR2(1) | Avarias atualizadas. | OPERACIONAL | — |
| QTCONT | NUMBER(22,8) | Estoque Contábil do produto. | OPERACIONAL | — |
| CUSTO | NUMBER(18,6) | Custo do produto. | OPERACIONAL | — |
| DATAFECCONT1 | DATE | Data de conferência. | OPERACIONAL | — |
| DATAFECCONT2 | DATE | Data de conferência. | OPERACIONAL | — |
| DATAFECCONT3 | DATE | Data de conferência. | OPERACIONAL | — |
| CODFUNCFEC1 | NUMBER(8,0) | Código do funcionário. | OPERACIONAL | — |
| CODFUNCFEC2 | NUMBER(8,0) | Código do funcionário. | OPERACIONAL | — |
| CODFUNCFEC3 | NUMBER(8,0) | Código do funcionário. | OPERACIONAL | — |
| QTEST | NUMBER(22,8) | Estoque Contábil do produto | OPERACIONAL | — |
| QTUTILIZAATUALIZACAO | NUMBER(22,8) | Quantidade utilizada na atualização do estoque. | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Usuário cancelamento | OPERACIONAL | — |
| INVENTARIASOMENTEAVARIA | VARCHAR2(1) | Inventaria somente avaria | OPERACIONAL | — |
| CODFUNCCONT1 | NUMBER(8,0) | Código do primeiro funcionário da contagem | OPERACIONAL | — |
| CODFUNCCONT2 | NUMBER(8,0) | Código do segundo funcionário da contagem | OPERACIONAL | — |
| CODFUNCCONT3 | NUMBER(8,0) | Código do terceiro funcionário da contagem | OPERACIONAL | — |
| DTATUALIZACAONUMSERIE | DATE | Data de atualização inventario num. Serie. | OPERACIONAL | — |
| NOME | VARCHAR2(50) | Nome do inventário | OPERACIONAL | — |
| ALTEROUCONTAGEM | VARCHAR2(1) | Flag para validar se houve alteração na contagem do inventário | OPERACIONAL | — |
| QTINDENIZ | NUMBER(20,6) | QTINDENIZ antes da atualização do inventario | OPERACIONAL | — |
| GERARNFENTRADA | VARCHAR2(1) | Indica se foi gerada NF de entrada do inventário pela 1188. | OPERACIONAL | — |
| QTESTGER1 | NUMBER(22,8) | Quantidade de estoque gerencial no momento da contagem. | OPERACIONAL | — |
| QTESTGER2 | NUMBER(22,8) | Quantidade de estoque gerencial no momento da contagem. | OPERACIONAL | — |
| QTESTGER3 | NUMBER(22,8) | Quantidade de estoque gerencial no momento da contagem. | OPERACIONAL | — |
| QTRESERV1 | NUMBER(22,8) | Quantidade de estoque reservado no momento da contagem. | OPERACIONAL | — |
| QTRESERV2 | NUMBER(22,8) | Quantidade de estoque reservado no momento da contagem. | OPERACIONAL | — |
| QTRESERV3 | NUMBER(22,8) | Quantidade de estoque reservado no momento da contagem. | OPERACIONAL | — |
| QTINDENIZ1 | NUMBER(22,8) | Quantidade de estoque em avaria no momento da contagem. | OPERACIONAL | — |
| QTINDENIZ2 | NUMBER(22,8) | Quantidade de estoque em avaria no momento da contagem. | OPERACIONAL | — |
| QTINDENIZ3 | NUMBER(22,8) | Quantidade de estoque em avaria no momento da contagem. | OPERACIONAL | — |
| ZERARESTOQUESEMCONTAGEM | VARCHAR2(1) | Zerar estoque dos produtos sem contagem | OPERACIONAL | — |
| TIPOCONT | VARCHAR2(1) | Tipo de contagem no inventário | OPERACIONAL | — |
| DEPOSITO | VARCHAR2(1) | Identifica se o registro de inventário e por depósito | OPERACIONAL | — |
| QTESTDEPOSITO | NUMBER(22,8) | Quantidade atual do estoque quando se iniciou o inventário | OPERACIONAL | — |
| QTESTDEPOSITOSALDO | NUMBER(22,8) | Quantidade total de estoque dos demais depósitos | OPERACIONAL | — |
| CONSIDERARSOMENTEPRIMEIRACONT | VARCHAR2(1) | Flag para validar se considera somente a primeira contagem. | OPERACIONAL | — |
| ATUALIZARINVENTARIOCOMAUSENCIA | VARCHAR2(1) | Flag para verificar se atualiza o inventário mesmo sem digitar todos os itens. | OPERACIONAL | — |
| ZERARESTOQUESEMCONTATUALIZACAO | VARCHAR2(1) | Flag para verificar se permite zerar estoque na ausência de contagem na atualização. | OPERACIONAL | — |
| EDITARCENTRODECUSTO | VARCHAR2(1) | Flag para verificar se permite editar centro de custo. | OPERACIONAL | — |
| HISTORICOLANCAMENTO | VARCHAR2(200) | Histórico de lançamentos. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
