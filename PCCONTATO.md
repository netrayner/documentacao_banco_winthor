# 📊 Tabela: PCCONTATO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NOMECONTATO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TIPOCONTATO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CGCCPF | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| DTNASCIMENTO | DATE | Sem descrição | OPERACIONAL | — |
| HOBBIE | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| TIME | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| NOMECONJUGE | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| DTNASCCONJUGE | DATE | Sem descrição | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| BAIRRO | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CIDADE | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| CEP | VARCHAR2(9) | Sem descrição | OPERACIONAL | — |
| CARGO | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| TELEFONE | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| CELULAR | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| EMAIL | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| AUTORCH | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ESTADO | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DOC | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| CODCONTATO | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PARTICIPSOCIO | NUMBER(5,2) | Sem descrição | OPERACIONAL | — |
| DTSOCIEDADE | DATE | Data de entrada do socio no contrato social. | OPERACIONAL | — |
| OBS | VARCHAR2(1000) | Indica a observação do contrato. | OPERACIONAL | — |
| CGCCPFAUX | VARCHAR2(14) | Indica CNPJ/CPF sem mascara. | OPERACIONAL | — |
| RG | VARCHAR2(20) | Registro geral para contato procurador. | OPERACIONAL | — |
| AUTORIZADO | VARCHAR2(1) | Contato autorizado | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do banco | OPERACIONAL | — |
| AGENCIA | VARCHAR2(6) | Agência | OPERACIONAL | — |
| CONTA | VARCHAR2(10) | Conta corrente | OPERACIONAL | — |
| MOTIVONAOAUTORIZADO | VARCHAR2(2000) | Motivo de não ser autorizado | OPERACIONAL | — |
| DTBLOQUEIO | DATE | Data de bloqueio | OPERACIONAL | — |
| DTDESBLOQUEIO | DATE | Data de desbloqueio | OPERACIONAL | — |
| CODFUNCBLOQUEIO | NUMBER(8,0) | Cód. funcionário de bloqueio | OPERACIONAL | — |
| CODFUNCDESBLOQUEIO | NUMBER(8,0) | Cód. funcionário de desbloqueio | OPERACIONAL | — |
| SENHA | VARCHAR2(32) | Senha de login do contato do cliente | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
