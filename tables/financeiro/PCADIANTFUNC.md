# 📊 Tabela: PCADIANTFUNC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMADIANTAMENTO | NUMBER(10,0) | Código chave primária de Adiantamento | CHAVE PRIMÁRIA (PK) | — |
| TIPOADIANTAMENTO | VARCHAR2(1) | Tipo de Adiantamento(V=viagem, A=avulso) | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| DTSOLICITACAO | DATE | Data da solicitação de Adiantamento | OPERACIONAL | — |
| DTINICIOVIAGEM | DATE | Data da início da viagem | OPERACIONAL | — |
| DTFIMVIAGEM | DATE | Data do fim da viagem | OPERACIONAL | — |
| PROJETO | VARCHAR2(50) | Descrição do projeto | OPERACIONAL | — |
| TIPOSOLICITANTE | VARCHAR2(1) | Tipo Solicitante (F=funcionário, M=Motorista, V=Vendedor(RCA)) | OPERACIONAL | — |
| CODSOLICITANTE | NUMBER(8,0) | Código do solicitatne | OPERACIONAL | — |
| VALORADIANTAMENTO | NUMBER(12,2) | Valor do Adiantamento | OPERACIONAL | — |
| MOTIVOADIANTAMENTO | VARCHAR2(150) | Descrição de motivo adiantamento | OPERACIONAL | — |
| STATUSADIANTAMENTO | VARCHAR2(1) | Status do adiantamento | OPERACIONAL | — |
| OBSADIANTAMENTO1 | VARCHAR2(150) | Observação primero aprovador | OPERACIONAL | — |
| OBSADIANTAMENTO2 | VARCHAR2(150) | Observação segundo aprovador | OPERACIONAL | — |
| CODAPROVADOR1 | NUMBER(8,0) | Código primeiro aprovador | OPERACIONAL | — |
| CODAPROVADOR2 | NUMBER(8,0) | Código segundo aprovador | OPERACIONAL | — |
| STATUSAPROVADOR1 | VARCHAR2(1) | Status primeiro aprovador | OPERACIONAL | — |
| STATUSAPROVADOR2 | VARCHAR2(1) | Status segundo aprovador | OPERACIONAL | — |
| DTHORAAPROVACAO | DATE | Data aprovação | OPERACIONAL | — |
| NUMPRESTACAOCONTA | NUMBER(10,0) | Chave extrangeira para Prestação Conta | CHAVE ESTRANGEIRA (FK) | [PCPRESTACAOCONTA](../fiscal/PCPRESTACAOCONTA.md) |

---
*Documentação gerada automaticamente.*
