# 📊 Tabela: PCPRESTACAOCONTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPRESTACAOCONTA | NUMBER(10,0) | Código Chave Primária da Prestação | CHAVE PRIMÁRIA (PK) | — |
| TIPOPRESTACAOCONTA | VARCHAR2(1) | Tipo de Conta(V=viagem, A=avulsa) | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Chave Extrangeira para filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| DTINICIOPRESTACAOCONTA | DATE | Data início da Prestação | OPERACIONAL | — |
| DTFIMPRESTACAOCONTA | DATE | Data Final da Prestação | OPERACIONAL | — |
| PROJETO | VARCHAR2(50) | Descrição do Projeto | OPERACIONAL | — |
| TIPOSOLICITANTE | VARCHAR2(1) | Tipo de Solicitante (F=funcionário, M=Motorista, V=Vendedor(RCA)) | OPERACIONAL | — |
| CODSOLICITANTE | NUMBER(8,0) | Código do Solicitante | OPERACIONAL | — |
| MOTIVOPRESTACAOCONTA | VARCHAR2(150) | Descrição do Motivo da Prestação | OPERACIONAL | — |
| STATUSPRESTACAOCONTA | VARCHAR2(2) | Status da Prestação de Conta | OPERACIONAL | — |
| DTHORAAPROVACAO | DATE | Data de aprovação da Prestação | OPERACIONAL | — |
| DTSOLICITACAO | DATE | Data de solicitação da Prestação | OPERACIONAL | — |
| BLOQUEIOFORAPRAZO | VARCHAR2(1) | Bloqueio Fora do prazo | OPERACIONAL | — |
| CODUSUARIOINCLUSAO | NUMBER(8,0) | Código do usuário de inclusão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
