# 📊 Tabela: PCPIXCOBRANCADADOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| FILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| LINK | VARCHAR2(250) | URL do endereço do QRCODE gerado | OPERACIONAL | — |
| QRCODE | VARCHAR2(4000) | QRCODE retornado pela API | OPERACIONAL | — |
| NUMTRANSPAGDIGITAL | VARCHAR2(100) | Número da transação digital retornada pelo API do PIX | CHAVE PRIMÁRIA (PK) | — |
| VENCIMENTO | TIMESTAMP(6) | Data de vencimento do título | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(4000) | Descrição das informações do PIX | OPERACIONAL | — |
| NUMTRANSVENDA | VARCHAR2(30) | Número da transação do título a receber vinculado ao PIX | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da prestação do título vinculado ao PIX | OPERACIONAL | — |
| JUROS | NUMBER(10,2) | Juros vinculado ao Pix gerado | OPERACIONAL | — |
| EMAIL_ENVIADO | VARCHAR2(1) | Informação se o email foi ou não enviado com os dados da cobrança do PIX | OPERACIONAL | — |
| EXPIRACAO | TIMESTAMP(6) | Data de expiração do título | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
