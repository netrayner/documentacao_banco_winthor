# 📊 Tabela: PCREINFR1000

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| GRUPOID | NUMBER(8,0) | Identificador grupo empresas | OPERACIONAL | — |
| CLASSIFTRIB | CHAR(2) | Classificação tributaria | OPERACIONAL | — |
| SITUACAOEMPRESA | CHAR(1) | Situação da empresa | OPERACIONAL | — |
| ENTEFEDERATIVO | CHAR(1) | Ente federativo | OPERACIONAL | — |
| CNPJEFR | CHAR(18) | CNPJ do Ente Federativo responsáveil | OPERACIONAL | — |
| ENTREGAECD | CHAR(1) | Empresa enterega ECD | OPERACIONAL | — |
| INDICATIVOCPRB | CHAR(1) | Indicativo desoneração da folha pelo CPRB | OPERACIONAL | — |
| ACORDOISENCAOMULTA | CHAR(1) | Acordo internacional para isenção de multa | OPERACIONAL | — |
| NOMERESPCONTRIB | VARCHAR2(100) | Nome do responsavel pelo contribuinte | OPERACIONAL | — |
| CPFRESPCONTRIB | CHAR(14) | CPF do responsavel pelo contribuinte | OPERACIONAL | — |
| TELRESPOCONTRIB | VARCHAR2(15) | Telefone do responsavel pelo contribuinte | OPERACIONAL | — |
| CELRESPCONTRIB | VARCHAR2(15) | Celular do responsavel pelo contribuinte | OPERACIONAL | — |
| EMAILRESPCONTRIB | VARCHAR2(50) | Email do responsavel pelo contribuinte | OPERACIONAL | — |
| RAZAOSOCIALDESENV | VARCHAR2(100) | Razão social da empresa de desenvolvimento | OPERACIONAL | — |
| CNPJDESENV | CHAR(18) | CNPJ da empresa de desenvolvimento | OPERACIONAL | — |
| CONTATODESENV | VARCHAR2(50) | Contato da empresa de desenvolvimento | OPERACIONAL | — |
| TELCONTATODESENV | VARCHAR2(15) | Telefone da empresa de desenvolvimento | OPERACIONAL | — |
| EMAILCONTATODESENV | VARCHAR2(50) | Email da empresa de desenvolvimento | OPERACIONAL | — |
| INIVALID | VARCHAR2(7) | Inicio da validade | OPERACIONAL | — |
| FIMVALID | VARCHAR2(7) | Final da validade | OPERACIONAL | — |
| DTTRANSMISSAO | DATE | Data de transmissão | OPERACIONAL | — |
| TIPOTRANSMISSAO | VARCHAR2(50) | Tipo da transmissão | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Código do funcionario ultima alteração | OPERACIONAL | — |
| DTULTALTER | DATE | Data da ultima alteração | OPERACIONAL | — |
| ID_XML | VARCHAR2(100) | Id do XML de envio | OPERACIONAL | — |
| ENVIADO_ASSINCRONO | VARCHAR2(1) | Campo de controle para transmissão modo assíncrono. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
