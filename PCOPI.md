# 📊 Tabela: PCOPI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOP | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTNECESSIDADE | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| QTREQUISITADO | NUMBER(20,8) | Campo que armazena o valor consumido atual do produto, esse valor é resultado da soma de todos os (qtrequisitado) da tabela pcopilote para o referido produto caso seja controlado por lote | OPERACIONAL | — |
| QTPERDA | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| RESERVALIBERADA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ACEITAREQACIMAPREV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMETAPA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| ARQETAPA | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| QTRESERVATUAL | NUMBER(20,8) | Campo que armazena a reserva atual do produto, esse valor é resultado da soma de todos os (qt-qtrequisitado) da tabela pcopilote para o referido produto caso seja controlado por lote | OPERACIONAL | — |
| QTRESERVALTERAR | NUMBER(20,8) | Campo volátil que armazena valores de reserva para inlcuir(valor maior que zero) ou baixar(valor menor que zero) a ser utilizado pelo serviço | OPERACIONAL | — |
| DTWMS | DATE | Data de Inicio do WMS | OPERACIONAL | — |
| CODDEPOSITO | NUMBER(10,0) | Código do depósito onde o estoque esta armazenado na filial | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
