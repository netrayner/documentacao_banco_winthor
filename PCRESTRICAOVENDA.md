# 📊 Tabela: PCRESTRICAOVENDA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODRESTRICAO | NUMBER(10,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Número da região | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | OPERACIONAL | — |
| CODPRACA | NUMBER(4,0) | Código da praça | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do rca | OPERACIONAL | — |
| CODATIV | NUMBER(6,0) | Código da atividade | OPERACIONAL | — |
| CLASSEPRODUTO | VARCHAR2(1) | Classe do produto | OPERACIONAL | — |
| CODEPTO | NUMBER(6,0) | Indica a restrição de venda por departamento. | OPERACIONAL | — |
| CODSEC | NUMBER(6,0) | Indica a restrição de venda por seção. | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Código do Supervisor. | OPERACIONAL | — |
| TIPOFJ | VARCHAR2(1) | Tipo do cliente (F-Física J-Jurídico). | OPERACIONAL | — |
| CONDVENDA | NUMBER(5,0) | Tipo de venda | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Origem do pedido (O-Todas, T-Telemarketing, B-Balcão, R-Balcão Reserva, C-Call Center, F-Força de Vendas, W-WEB). | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| FRETEDESPACHO | VARCHAR2(1) | Frete despacho. | OPERACIONAL | — |
| VALORMINIMOVENDA | NUMBER(18,6) | Valor mínimo de venda. | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Restrigir venda utilizando codauxiliar | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da cobrança | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do plano de pagameno | OPERACIONAL | — |
| MOTIVO | VARCHAR2(50) | MOTIVO DA RESTRICAO DA VENDA | OPERACIONAL | — |
| CODMARCA | NUMBER(8,0) | Indica o código da marca. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
