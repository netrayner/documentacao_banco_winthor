# 📊 Tabela: PCLISTAPRESENTEC

> **Descrição (Oracle):** Tabela de cabeçalho da lista de presente

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMLISTA | NUMBER(6,0) | Número de Identificação da Lista | CHAVE PRIMÁRIA (PK) | — |
| DTCADASTRO | DATE | Data do Cadastro da Lista | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de Validade da Lista | OPERACIONAL | — |
| TIPOEVENTO | VARCHAR2(2) | Tipo do Evento | OPERACIONAL | — |
| DATAEVENTO | DATE | Data do evento | OPERACIONAL | — |
| CIDADEEVENTO | VARCHAR2(100) | Cidade do Evento | OPERACIONAL | — |
| UFEVENTO | VARCHAR2(2) | UF do evento | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Codigo do Cliente Cadastrado | OPERACIONAL | — |
| NOMETITULAR | VARCHAR2(30) | Nome do 1º titular da Lista | OPERACIONAL | — |
| SOBRENOMETITULAR | VARCHAR2(50) | Sobrenome do titular da lista | OPERACIONAL | — |
| EMAILTITULAR | VARCHAR2(200) | Email do titular da lista | OPERACIONAL | — |
| CPFTITULAR | VARCHAR2(11) | CPF do titular da Lista | OPERACIONAL | — |
| ENDERECOTITULAR | VARCHAR2(100) | Endereço do Titular da Lista | OPERACIONAL | — |
| NUMEROTITULAR | VARCHAR2(20) | Número do Endereço do Titular da Lista | OPERACIONAL | — |
| COMPLETITULAR | VARCHAR2(50) | Complemento do Endereço do Titular da Lista | OPERACIONAL | — |
| CIDADETITULAR | VARCHAR2(100) | Cidade do Titular da Lista | OPERACIONAL | — |
| UFTITULAR | VARCHAR2(2) | UF do Titular da Lista | OPERACIONAL | — |
| TELEFONETITULAR | VARCHAR2(20) | Telefone do Titular da Lista | OPERACIONAL | — |
| CELULARTITULAR | VARCHAR2(20) | Celular do Titular da Lista | OPERACIONAL | — |
| CEPTITULAR | VARCHAR2(9) | CEP do Titular da Lista | OPERACIONAL | — |
| NOMECOMPLE | VARCHAR2(30) | Nome do 2º Titular da Lista | OPERACIONAL | — |
| SOBRENOMECOMPLE | VARCHAR2(50) | Sobrenome do 2º Titular da Lista | OPERACIONAL | — |
| EMAILCOMPLE | VARCHAR2(200) | EMAIL do 2º Titular da Lista | OPERACIONAL | — |
| NOMEPAITITULAR | VARCHAR2(100) | Nome do Pai do Titular da Lista | OPERACIONAL | — |
| NOMEMAETITULAR | VARCHAR2(100) | Nome da Mãe do Titular da Lista | OPERACIONAL | — |
| NOMEPAICOMPLE | VARCHAR2(100) | Nome do Pai do 2º Titular da Lista | OPERACIONAL | — |
| NOMEMAECOMPLE | VARCHAR2(100) | Nome da Mãe do 2º Titular da Lista | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Situação da Lista (Ativa ou Inativa) | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(6,0) | Codigo do Funcionário que Cadastrou a Lista | OPERACIONAL | — |
| DTINATIVACAO | DATE | Data de Inativação da Lista | OPERACIONAL | — |
| MOTIVOINATIVACAO | VARCHAR2(4000) | Motivo da Inativação da Lista | OPERACIONAL | — |
| CODFUNCINATIVACAO | NUMBER(6,0) | Codigo do Funcionário que Inativou a Lista | OPERACIONAL | — |
| MENSAGEM | CLOB | Mensagem para o Titular da Lista | OPERACIONAL | — |
| BAIRROTITULAR | VARCHAR2(50) | Bairro do Titular | OPERACIONAL | — |
| CODCREDITO | NUMBER(6,0) | Codigo do Crédito Gerado na PCCRECLI | OPERACIONAL | — |
| DTFECHAMENTO | DATE | Data do Encerramento da Lista | OPERACIONAL | — |
| LOCALEVENTO | VARCHAR2(40) | Local do evento | OPERACIONAL | — |
| ACEITAQTACIMAINFORMADA | VARCHAR2(1) | Permite que seja vendido quandidade dos itens acima da quantidade informada pelo dono da lista | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
