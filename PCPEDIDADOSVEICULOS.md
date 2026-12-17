# 📊 Tabela: PCPEDIDADOSVEICULOS

> **Descrição (Oracle):** Tabela p/ Armazenar Dados veículo novos

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Número da sequencia do produto | OPERACIONAL | — |
| CHASSI | VARCHAR2(17) | Chassi do Veículo | OPERACIONAL | — |
| CODCOR | NUMBER(4,0) | Código da Cor | OPERACIONAL | — |
| DESCCOR | VARCHAR2(40) | Descrição da Cor | OPERACIONAL | — |
| POTMOTOR | VARCHAR2(10) | Potência Motor | OPERACIONAL | — |
| CILINDRADAS | VARCHAR2(4) | Cilindradas do Motor | OPERACIONAL | — |
| PESOLIQUIDO | NUMBER(18,4) | Peso Liquido | OPERACIONAL | — |
| PESOBRUTO | NUMBER(18,4) | Peso Bruto | OPERACIONAL | — |
| SERIE | VARCHAR2(9) | Série | OPERACIONAL | — |
| TPCOMBUSTIVEL | VARCHAR2(2) | Tipo de Comnustível | OPERACIONAL | — |
| NUMMOTOR | VARCHAR2(21) | Número do Motor | OPERACIONAL | — |
| CMT | NUMBER(18,4) | Capacidade Maxima de Tração | OPERACIONAL | — |
| DISTANCIAEIXO | NUMBER(18,4) | Distância entre eixos | OPERACIONAL | — |
| ANOMOD | NUMBER(4,0) | Ano Modelo | OPERACIONAL | — |
| ANOFAB | NUMBER(4,0) | Ano Fabricação | OPERACIONAL | — |
| TPPINTURA | NUMBER(1,0) | Tipo de Pintura | OPERACIONAL | — |
| TPVEICULO | VARCHAR2(2) | Tipo de veículo | OPERACIONAL | — |
| ESPECIEVEICULO | VARCHAR2(1) | Espécie veículo | OPERACIONAL | — |
| VIN | VARCHAR2(1) | VIN(chassi) remarcado | OPERACIONAL | — |
| CONDVEICULO | VARCHAR2(1) | Condição Veículo | OPERACIONAL | — |
| CODMODELO | VARCHAR2(10) | Código Marca Modelo | OPERACIONAL | — |
| CODCORDENATRAM | NUMBER(2,0) | Código cor Denatram | OPERACIONAL | — |
| LOTACAO | NUMBER(3,0) | Lotação | OPERACIONAL | — |
| TPRESTRICAO | NUMBER(1,0) | Tipo de restrição | OPERACIONAL | — |
| TPOPERACAO | NUMBER(1,0) | Tipo da Operação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
