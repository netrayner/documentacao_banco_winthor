# 📊 Tabela: PCFINALIZADORA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFINALIZADORA | NUMBER(4,0) | Codigo da Finalizadora. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(100) | Descrição da Finalizadora. | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Codigo do Plano de Pagamento. | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Codigo da Cobrança. | OPERACIONAL | — |
| VLMINIMO | NUMBER(15,2) | Valor Minimo . | OPERACIONAL | — |
| VLMAXIMO | NUMBER(15,2) | Valor Maximo. | OPERACIONAL | — |
| IMPRIMEVINCULADO | VARCHAR2(1) | Imprime Vinculado. | OPERACIONAL | — |
| NUMVIAS | NUMBER(3,0) | Numero de Vias a serem impressas. | OPERACIONAL | — |
| ESPECIE | VARCHAR2(6) | Especie . | OPERACIONAL | — |
| VERIFICALIMITE | VARCHAR2(1) | Verificar Limite. | OPERACIONAL | — |
| AUTORIZALIMITE | VARCHAR2(1) | Autorizar Limite. | OPERACIONAL | — |
| LERCMC7 | VARCHAR2(1) | Ler CMC7(Tarja Magnetica do cheque). | OPERACIONAL | — |
| PERMITEDESCONTO | VARCHAR2(1) | Permite Desconto. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | OPERACIONAL | — |
| PERMITETROCO | VARCHAR2(1) | Permitir efetuar troco na venda | OPERACIONAL | — |
| PERMITEPARCELAMENTO | VARCHAR2(1) | Permite parcelar pagamento | OPERACIONAL | — |
| VALORMINIMOPARCELA | NUMBER(18,2) | Valor mínimo por parcela | OPERACIONAL | — |
| SOLICITACLIENTE | VARCHAR2(1) | Cliente deve ser informado na venda | OPERACIONAL | — |
| USACOMOENTRADA | VARCHAR2(1) | Usa como entrada | OPERACIONAL | — |
| CONSULTACHEQUESITEF | VARCHAR2(1) | Indicação de uso de consulta de cheque | OPERACIONAL | — |
| DTINATIVACAO | DATE | Data da Inativação | OPERACIONAL | — |
| CODFUNCINATIVACAO | NUMBER(10,0) | Funcionário que inativou cadastro | OPERACIONAL | — |
| QTMAXPARCELAS | NUMBER(4,0) | Quantidade Máxima de parcelas | OPERACIONAL | — |
| PERTXFIN | NUMBER(8,4) | Valor para definir acréscimo/desconto da finalizadora | OPERACIONAL | — |
| PARCELAMENTOLOJA | VARCHAR2(1) | Identifica se o parcelamento será realizado pela loja | OPERACIONAL | — |
| TIPOJUROS | VARCHAR2(1) | Identifica se o Juros sera simples(S) ou composto(C) | OPERACIONAL | — |
| PARCELAINICIOJUROS | NUMBER(2,0) | A partir de qual parcela será cobrado Juros | OPERACIONAL | — |
| CODFILIALINTEGRACAO | NUMBER(3,0) | Código da Filial de Integração | OPERACIONAL | — |
| CODCOBINTEGRACAO | VARCHAR2(4) | Código de cobrança para integração Consinco (TEF) | OPERACIONAL | — |
| CODPLPAGINTEGRACAO | NUMBER(4,0) | Código de plano de pagamento para integração Consinco (TEF) | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteracao do campo | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data alteracao | OPERACIONAL | — |
| NUMBINCARTAO | VARCHAR2(9) | Numero do BIN de Cartão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
