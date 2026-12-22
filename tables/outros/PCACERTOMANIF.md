# 📊 Tabela: PCACERTOMANIF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(6,0) | Defiine o Código do Produto do Acerto | OPERACIONAL | — |
| QT13 | NUMBER(20,6) | Define a quantidade do produto do pedido TV13 | OPERACIONAL | — |
| QT14 | NUMBER(20,6) | Define a quantidade do produto do pedido TV14 | OPERACIONAL | — |
| QTDERRUBADO | NUMBER(20,6) | Define a quantidade derrubada na devolução | OPERACIONAL | — |
| QTAVARIA | NUMBER(20,6) | Define a quantidade avariada na devolução | OPERACIONAL | — |
| QTSEPARADAMANIF | NUMBER(20,6) | Define a quantidade separada do Manifesto | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Define o número do Carregamento | OPERACIONAL | — |
| PUNIT | NUMBER(18,6) | Define o preço unitário do Produto | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Define o código do funcionário responsável pelo acerto | OPERACIONAL | — |
| DATA | DATE | Define a data do Acerto | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Define o código da Filial | OPERACIONAL | — |
| VALORVALE | NUMBER(18,6) | Define o valor do vale para o RCA | OPERACIONAL | — |
| DERRUBOUCARGA | VARCHAR2(1) | Define se derrubou carga(Sim ou Não) | OPERACIONAL | — |
| QTDEVOLVIDA | NUMBER(20,6) | Define a quantidade devolvida | OPERACIONAL | — |
| FECHADA | VARCHAR2(1) | Define se o acerto já foi fechado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
