# 📊 Tabela: PCCONTATO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código Cliente | OPERACIONAL | — |
| NOMECONTATO | VARCHAR2(40) | Nome Contato | OPERACIONAL | — |
| TIPOCONTATO | VARCHAR2(1) | Tipo Contato | OPERACIONAL | — |
| CGCCPF | VARCHAR2(18) | CGC_CPF — Indica CNPJ/CPF sem mascara. | OPERACIONAL | — |
| DTNASCIMENTO | DATE | Data Nascimento | OPERACIONAL | — |
| HOBBIE | VARCHAR2(50) | Hobbie | OPERACIONAL | — |
| TIME | VARCHAR2(30) | Time | OPERACIONAL | — |
| NOMECONJUGE | VARCHAR2(40) | Nome Cônjuge | OPERACIONAL | — |
| DTNASCCONJUGE | DATE | Data Nasc. Cônjuge | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| BAIRRO | VARCHAR2(30) | Bairro | OPERACIONAL | — |
| CIDADE | VARCHAR2(30) | Cidade | OPERACIONAL | — |
| CEP | VARCHAR2(9) | CEP | OPERACIONAL | — |
| CARGO | VARCHAR2(30) | Cargo | OPERACIONAL | — |
| TELEFONE | VARCHAR2(18) | Telefone | OPERACIONAL | — |
| CELULAR | VARCHAR2(18) | Celular | OPERACIONAL | — |
| EMAIL | VARCHAR2(50) | Email | OPERACIONAL | — |
| AUTORCH | VARCHAR2(1) | Auto. CH — Autorizado Assinar Cheque | OPERACIONAL | — |
| ESTADO | VARCHAR2(2) | Estado | OPERACIONAL | — |
| DOC | VARCHAR2(20) | Documento | OPERACIONAL | — |
| CODCONTATO | NUMBER(6,0) | Código Contato | CHAVE PRIMÁRIA (PK) | — |
| PARTICIPSOCIO | NUMBER(5,2) | Participação Sócio | OPERACIONAL | — |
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
