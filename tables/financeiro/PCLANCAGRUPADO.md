# 📊 Tabela: PCLANCAGRUPADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAGRUPAMENTO | NUMBER(10,0) | Código do Agrupamento | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| DTLANC | DATE | Data do Lançamento | OPERACIONAL | — |
| TIPOPARCEIRO | VARCHAR2(1) | Tipo do Parceiro do Contas á Pagar | OPERACIONAL | — |
| CODPARCEIRO | NUMBER(9,0) | Código do Parceiro do Contas á Pagar | OPERACIONAL | — |
| PARCEIRO | VARCHAR2(60) | Nome do Parceiro | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor do Título | OPERACIONAL | — |
| BOLETO | VARCHAR2(1) | Se esse Título é Boleto | OPERACIONAL | — |
| FORMAPAGTO | VARCHAR2(4) | Forma de Pagamento | OPERACIONAL | — |
| TIPOSERVICO | VARCHAR2(2) | Tipo do Serviço | OPERACIONAL | — |
| CODCOBSEFAZ | VARCHAR2(4) | Código da Cobrança no SEFAZ - Regra no Fornecedor | OPERACIONAL | — |
| LINHADIGITAVEL | VARCHAR2(70) | Linha Digitável do Título | OPERACIONAL | — |
| CODIGOBARRA | VARCHAR2(44) | Código de Barras do Título | OPERACIONAL | — |
| CODTIPOCHAVEPIX | VARCHAR2(2) | Código do Tipo da Chave PIX | OPERACIONAL | — |
| TIPOCHAVEPIX | VARCHAR2(20) | Descrição da Chave PIX, Conforme o Código Escolhido | OPERACIONAL | — |
| CHAVEPIX | VARCHAR2(100) | Chave do PIX | OPERACIONAL | — |
| QRCODEPIX | VARCHAR2(500) | QRCODE do PIX | OPERACIONAL | — |
| NUMBCODESTTRANSF | NUMBER(4,0) | Número do Banco para Transferência ou TED | OPERACIONAL | — |
| NUMAGDESTTRANSF | NUMBER(6,0) | Número da Agência para Transferência ou TED | OPERACIONAL | — |
| NUMCCDESTTRANSF | NUMBER(12,0) | Número da Conta Corrente para Transferência ou TED | OPERACIONAL | — |
| NUMDVDESTTRANSF | VARCHAR2(2) | Dígito Verificador da Conta Corrente para Transferência ou TED | OPERACIONAL | — |
| DTVENC | DATE | Data de Vencimento do Título | OPERACIONAL | — |
| DTBAIXA | DATE | Data de Baixa de Título | OPERACIONAL | — |
| DTESTORNOBAIXA | DATE | Data de Estorno da Baixa | OPERACIONAL | — |
| DTCOMPETENCIA | DATE | Data de Competência do Pagamento | OPERACIONAL | — |
| CODFUNCINCLUSAO | NUMBER(8,0) | Código do Funcionário que Incluiu o Título | OPERACIONAL | — |
| CODFUNCULTALTERACAO | NUMBER(8,0) | Código do Funcionário que fez última Alteração | OPERACIONAL | — |
| CODFUNCBAIXA | NUMBER(8,0) | Código do Funcionário que Executou a Baixa | OPERACIONAL | — |
| CODFUNCESTORNOBAIXA | NUMBER(8,0) | Código do Funcionário que Executou o Estorno da Baixa | OPERACIONAL | — |
| CODROTINAINCLUSAO | VARCHAR2(40) | Código da Rotina que Incluiu o Título | OPERACIONAL | — |
| CODROTINABAIXA | VARCHAR2(40) | Código da Rotina que Baixou o Título | OPERACIONAL | — |
| CODROTINAULTALTERACAO | VARCHAR2(40) | Código da Rotina que fez a Última Alteração | OPERACIONAL | — |
| DTCANCEL | DATE | Data de Cancelamento do Agrupamento | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Código do Funcionário que Cancelou o Agrupamento | OPERACIONAL | — |
| NUMBORDERO | NUMBER(6,0) | Número do Borderô | OPERACIONAL | — |
| DTBORDER | DATE | Data da Inclusão em Borderô | OPERACIONAL | — |
| VPAGOBORDERO | NUMBER(14,2) | Valor Pago no Borderô | OPERACIONAL | — |
| VPAGO | NUMBER(12,2) | Valor Pago | OPERACIONAL | — |
| NUMSEQBORDERO | NUMBER(6,0) | Sequência Dentro do Borderô | OPERACIONAL | — |
| NUMCHEQUE | VARCHAR2(20) | Número do Cheque para Pagamento | OPERACIONAL | — |
| DTCHEQ | DATE | Data da Inclusão em Cheque | OPERACIONAL | — |
| PORTADORCHEQUE | VARCHAR2(40) | Portador do Cheque | OPERACIONAL | — |
| NUMBANCO | NUMBER(4,0) | Número do Banco onde foi Baixado | OPERACIONAL | — |
| TIPOLANC | VARCHAR2(1) | Tipo do Lançamento - Confirmado (C) ou Provisionado (P) | OPERACIONAL | — |
| AUTENTICACAO | VARCHAR2(64) | Autenticação Enviada pelo Banco no ato do Pagamento | OPERACIONAL | — |
| ASSINATURA | VARCHAR2(40) | Usuário que Assinou o Cheque ou Borderô | OPERACIONAL | — |
| DTASSINATURA | DATE | Data da Assinatura | OPERACIONAL | — |
| MOEDA | VARCHAR2(1) | Moeda que foi feito a Baixa | OPERACIONAL | — |
| AGENDAMENTO | VARCHAR2(1) | Se é Pagamento Borderô Agendado | OPERACIONAL | — |
| DTAGENDAMENTO | DATE | Data de Agrupamento para Pagamento do Borderô | OPERACIONAL | — |
| DTIMPRESSAO | DATE | Data de Impressão do Borderô / Cheque | OPERACIONAL | — |
| HISTORICO | VARCHAR2(200) | Histórico do lançamento | OPERACIONAL | — |
| NFSERVICO | VARCHAR2(1) | Campo para indicar se o título gerado é referente a uma nota fiscal de serviço. | OPERACIONAL | — |
| NUMNOTASERVICO | VARCHAR2(60) | Número da nota de serviço | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
