# 📊 Tabela: PCCONFIGSISTCONDOPERLOG

> **Descrição (Oracle):** Condições Comerciais geradas para o Sistema de Pedido Eletrônico

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSISTEMA | VARCHAR2(20) | Código do Sistema | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial | CHAVE PRIMÁRIA (PK) | — |
| ARQUIVO | VARCHAR2(200) | Nome do Arquivo | CHAVE PRIMÁRIA (PK) | — |
| TIPOREGISTRO | VARCHAR2(20) | Tipo de Registro | CHAVE PRIMÁRIA (PK) | — |
| TIPOCODIGOPRINCIPAL | VARCHAR2(2) | Tipo de Código Principal | CHAVE PRIMÁRIA (PK) | — |
| CODIGOPRINCIPAL | VARCHAR2(20) | Código Principal | CHAVE PRIMÁRIA (PK) | — |
| TIPOCODIGOSECUNDARIO | VARCHAR2(2) | Tipo de Código Secundário | CHAVE PRIMÁRIA (PK) | — |
| CODIGOSECUNDARIO | VARCHAR2(20) | Código Secundário | CHAVE PRIMÁRIA (PK) | — |
| TIPOCODIGOCOMPLEMENTAR | VARCHAR2(2) | Tipo de Código Complementar | CHAVE PRIMÁRIA (PK) | — |
| CODIGOCOMPLEMENTAR | VARCHAR2(20) | Código Complementar | CHAVE PRIMÁRIA (PK) | — |
| CONTEUDO | VARCHAR2(3000) | Conteúdo Atual do Registro | OPERACIONAL | — |
| NOVOCONTEUDO | VARCHAR2(3000) | Novo Conteúdo do Registro | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Operação Atual com relação aos dados enviados anteriormente (I-Inclusão, A-Alteração ou E-Exclusão) | OPERACIONAL | — |
| NOVAOPERACAO | VARCHAR2(1) | Nova operação com relação aos dados enviados anteriormente (I-Inclusão, A-Alteração ou E-Exclusão) | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data de Exportação | OPERACIONAL | — |
| DTIMPORTACAO | DATE | Data de Importação | OPERACIONAL | — |
| STATUSEXPORTACAO | NUMBER(1,0) | Status da Exportação | OPERACIONAL | — |
| STATUSIMPORTACAO | NUMBER(1,0) | Status da Importação | OPERACIONAL | — |
| OBSEXPORTACAO | VARCHAR2(1000) | Observações da Exportação | OPERACIONAL | — |
| OBSIMPORTACAO | VARCHAR2(1000) | Observações da Importação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
