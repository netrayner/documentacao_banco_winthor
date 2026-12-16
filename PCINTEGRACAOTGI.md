# 📊 Tabela: PCINTEGRACAOTGI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial integrada com TGI | OPERACIONAL | — |
| USUARIO | VARCHAR2(50) | Nome de usuário utilizado para logar no TGI | OPERACIONAL | — |
| SENHA | VARCHAR2(50) | Senha utilizada para logar no TGI | OPERACIONAL | — |
| CODCLIENTE | VARCHAR2(11) | Código do cliente que utiliza TGI | OPERACIONAL | — |
| CODEMPRESAPCP | VARCHAR2(4) | Código da empresa no sistema PCP | OPERACIONAL | — |
| NOTIFICAR | VARCHAR2(1) | Indica se a empresa notifica e protesta ou se protesta diretamente | OPERACIONAL | — |
| TXCOBRANCA | NUMBER(7,2) | Informar a taxa de cobrança cadastrada no TGI | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do banco da empresa | OPERACIONAL | — |
| AGCONTA | VARCHAR2(9) | Número da agência | OPERACIONAL | — |
| CODCONTA | VARCHAR2(11) | Código da conta | OPERACIONAL | — |
| CARTEIRA | VARCHAR2(5) | Número da carteira da empresa junto ao banco | OPERACIONAL | — |
| NUMCONVENIO | NUMBER(10,0) | Número do convênio da empresa junto ao banco | OPERACIONAL | — |
| CODCONF | VARCHAR2(11) | Código interno do TGI | OPERACIONAL | — |
| VLCARTORIONOTIFICACAO | NUMBER(7,2) | Valor da notificação no cartório | OPERACIONAL | — |
| BASEPRODUCAO | VARCHAR2(1) | Tipo da base utilizada no Tgi | OPERACIONAL | — |
| CODFILIALCOB | VARCHAR2(2) | Código da filial de cobrança no Tgi | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da cobrança enviada ao TGI | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
