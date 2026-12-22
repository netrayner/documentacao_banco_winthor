# 📊 Tabela: PCCONTROLEVASILHAMEEMB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONTROLE | NUMBER(10,0) | Código controle vasilhame | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODVASILHAME | NUMBER(6,0) | Código do vasilhame | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Codigo da embalagem vinculada | OPERACIONAL | — |
| QTENTRADA | NUMBER(22,8) | Quantidade recebida de vasilhame | OPERACIONAL | — |
| QTSAIDA | NUMBER(22,8) | Quantidade saida de vasilhame | OPERACIONAL | — |
| VENDIDO | VARCHAR2(1) | Vasilhame foi vendido | OPERACIONAL | — |
| MATRICULA | NUMBER(8,0) | Matricula do usuario que recebeu | OPERACIONAL | — |
| DTENTRADA | DATE | Data de entrada do vasilhame | OPERACIONAL | — |
| QTESTORNO | NUMBER(22,8) | Quantidade de vasilhame estornado | OPERACIONAL | — |
| CODFUNCESTORNO | NUMBER(8,0) | Funcionario que realizou o estorno | OPERACIONAL | — |
| DTESTORNO | DATE | Data e hora da realização do estorno | OPERACIONAL | — |
| MAQUINAENTRADA | VARCHAR2(30) | Nome maquina que realizou o entrada | OPERACIONAL | — |
| MAQUINAESTORNO | VARCHAR2(30) | Nome maquina que realizou o estorno | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
