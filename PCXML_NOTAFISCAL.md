# 📊 Tabela: PCXML_NOTAFISCAL

> **Descrição (Oracle):** Tabela responsável por armazenar dados de xml para a comparação

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| CODFORNEC | NUMBER(9,0) | Código do fornecedor | OPERACIONAL | — |
| CODCLI | NUMBER(9,0) | Código do cliente | OPERACIONAL | — |
| IDE_CHAVENFE | VARCHAR2(44) | Chave da Nfe conforme xml | OPERACIONAL | — |
| IDE_CUF | VARCHAR2(2) | Uf conforme xml | OPERACIONAL | — |
| IDE_CNF | NUMBER(9,0) | Número da nota fiscal conforme xml | OPERACIONAL | — |
| IDE_NATOP | VARCHAR2(50) | Natureza da operação conforme xml | OPERACIONAL | — |
| IDE_MOD | VARCHAR2(2) | Modelo da nota fiscal conforme xml | OPERACIONAL | — |
| IDE_SERIE | VARCHAR2(3) | Série da nota fiscal conforme xml | OPERACIONAL | — |
| IDE_NNF | NUMBER(9,0) | Número de controle da nota conforme xml | OPERACIONAL | — |
| IDE_DHEMI | DATE | Data e hora de missão conforme xml | OPERACIONAL | — |
| IDE_DHSAIENT | DATE | Data e hora de saida conforme xml | OPERACIONAL | — |
| IDE_TPNF | VARCHAR2(1) | Tipo de nota fiscal | OPERACIONAL | — |
| IDE_IDDEST | VARCHAR2(1) | Identificador do destinatário conforme xml | OPERACIONAL | — |
| IDE_CMUNFG | VARCHAR2(8) | Código de município | OPERACIONAL | — |
| IDE_TPIMP | VARCHAR2(1) | Tipo importacao | OPERACIONAL | — |
| IDE_TPEMIS | VARCHAR2(1) | Tipo emissao | OPERACIONAL | — |
| IDE_CDV | VARCHAR2(1) | Código digito verificador | OPERACIONAL | — |
| IDE_TPAMB | VARCHAR2(1) | Tipo ambiente | OPERACIONAL | — |
| IDE_FINNFE | VARCHAR2(2) | Finalidade nfe | OPERACIONAL | — |
| IDE_INDFINAL | VARCHAR2(2) | Identificador final | OPERACIONAL | — |
| IDE_INDPRES | VARCHAR2(2) | Indicador de presença | OPERACIONAL | — |
| IDE_PROCEMI | VARCHAR2(2) | Processo de emissao | OPERACIONAL | — |
| IDE_VERPROC | VARCHAR2(20) | Versão processada | OPERACIONAL | — |
| EMIT_CNPJ | VARCHAR2(15) | Cnpj do emitente | OPERACIONAL | — |
| EMIT_XNOME | VARCHAR2(150) | Nome do Emitente | OPERACIONAL | — |
| EMIT_XLGR | VARCHAR2(100) | Endereço do emitente | OPERACIONAL | — |
| EMIT_NRO | VARCHAR2(120) | Número endereco emitente | OPERACIONAL | — |
| EMIT_XBAIRRO | VARCHAR2(120) | Bairro emitente | OPERACIONAL | — |
| EMIT_CMUN | VARCHAR2(15) | Código municipio emitente | OPERACIONAL | — |
| EMIT_XMUN | VARCHAR2(50) | Descrição município emitente | OPERACIONAL | — |
| EMIT_UF | VARCHAR2(2) | If do emitente | OPERACIONAL | — |
| EMIT_CEP | VARCHAR2(15) | CEP do emitente | OPERACIONAL | — |
| EMIT_CPAIS | NUMBER(4,0) | Código pais emitente | OPERACIONAL | — |
| EMIT_XPAIS | VARCHAR2(25) | Descrição país emitente | OPERACIONAL | — |
| EMIT_FONE | VARCHAR2(15) | Telefone pais emitente | OPERACIONAL | — |
| EMIT_IE | VARCHAR2(15) | Inscrição estadual | OPERACIONAL | — |
| EMIT_CRT | VARCHAR2(15) | Código regime tributário | OPERACIONAL | — |
| DEST_CNPJ | VARCHAR2(15) | CNPJ destinatário | OPERACIONAL | — |
| DEST_XNOME | VARCHAR2(150) | Nome destinatário | OPERACIONAL | — |
| DEST_XLGR | VARCHAR2(50) | Endereço destinatário | OPERACIONAL | — |
| DEST_NRO | VARCHAR2(8) | Número destinatário | OPERACIONAL | — |
| DEST_XCPL | VARCHAR2(40) | Complemento endereço destinatário | OPERACIONAL | — |
| DEST_XBAIRRO | VARCHAR2(30) | Bairro destinatário | OPERACIONAL | — |
| DEST_CMUN | VARCHAR2(15) | Código município destinatário | OPERACIONAL | — |
| DEST_XMUN | VARCHAR2(25) | Descrição município destinatário | OPERACIONAL | — |
| DEST_UF | VARCHAR2(2) | UF destinatário | OPERACIONAL | — |
| DEST_CEP | VARCHAR2(15) | CEP destinatário | OPERACIONAL | — |
| DEST_CPAIS | VARCHAR2(15) | Código país destinatário | OPERACIONAL | — |
| DEST_XPAIS | VARCHAR2(20) | Descrição país destinatário | OPERACIONAL | — |
| DEST_FONE | VARCHAR2(15) | Telefone destinatário | OPERACIONAL | — |
| DEST_INDIEDEST | VARCHAR2(1) | Indicador inscrição estadual destinatário | OPERACIONAL | — |
| DEST_IE | VARCHAR2(15) | Inscrição estadual destinatário | OPERACIONAL | — |
| DEST_EMAIL | VARCHAR2(50) | Email destinatário | OPERACIONAL | — |
| ENTREGA_CNPJ | VARCHAR2(15) | Cnpj Entrega | OPERACIONAL | — |
| ENTREGA_XLGR | VARCHAR2(50) | Endereço entrega | OPERACIONAL | — |
| ENTREGA_NRO | VARCHAR2(10) | Número entrega | OPERACIONAL | — |
| ENTREGA_XCPL | VARCHAR2(40) | Complemento endereço entrega | OPERACIONAL | — |
| ENTREGA_XBAIRRO | VARCHAR2(25) | Bairro entrega | OPERACIONAL | — |
| ENTREGA_CMUN | VARCHAR2(15) | Código município entrega | OPERACIONAL | — |
| ENTREGA_XMUN | VARCHAR2(40) | Descrição município entrega | OPERACIONAL | — |
| ENTREGA_UF | VARCHAR2(2) | UF entrega | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
