# 📊 Tabela: PCINTEGRACAOCORE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(20,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| IDWINTHOR | NUMBER(10,0) | Id referente ao tipo de integraçao realizado com o winthor. Ex: numtransvenda, codprod, codcli | OPERACIONAL | — |
| DATACRIACAO | DATE | Data de criação da tabela | OPERACIONAL | — |
| IDROTASERVICO | NUMBER(10,0) | Chave estrangeira que faz referência a tabela de rota serviço | OPERACIONAL | — |
| DADOSRECEBIDOS | CLOB | Armazena os dados recebidos da requisição | OPERACIONAL | — |
| DADOSTRANSFORMADOS | CLOB | Armazena os dados transformados | OPERACIONAL | — |
| DADOSDEPENDENTES | CLOB | Armazena os dados dependentes | OPERACIONAL | — |
| IDEXTERNO | VARCHAR2(100) | Armazena os id externo das integrações | OPERACIONAL | — |
| TENTATIVAS | NUMBER(5,0) | Quantidade de tentativas de execução | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(40) | Tipo documento da integração | OPERACIONAL | — |
| OBSERVACAO | CLOB | Armazena os dados de observação tanto para sucesso, quanto para falha | OPERACIONAL | — |
| IDREQUISICAO | VARCHAR2(100) | Id requisição referente ao lote | OPERACIONAL | — |
| DATASINCRONISMO | DATE | Armazenada a data de sincronismo | OPERACIONAL | — |
| IDPROCESSOWINTHOR | NUMBER(1,1) | Armazena o id do processo winthor | OPERACIONAL | — |
| IDDADOSRECEBIDO | NUMBER(20,0) | Chave extrangeira que faz referência a tabela de dados recebidos | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAODADOSRECEBIDOS](../financeiro/PCINTEGRACAODADOSRECEBIDOS.md) |
| STATUS | VARCHAR2(2) | Armazena o status da integração. Ex: 1 - recebido, 2- sucesso e 3 - erro | OPERACIONAL | — |
| IDINTERNO | VARCHAR2(100) | Armazena o id interno do winthor | OPERACIONAL | — |
| DTULTALTER | DATE | Armazena a data de última alteração | OPERACIONAL | — |
| PAYLOADCONFIRMACAO | CLOB | Armazena o payload de confirmação | OPERACIONAL | — |
| IDREQUISICAOENVIO | VARCHAR2(100) | Armazena o ID de requisição para envio (referente ao lote) | OPERACIONAL | — |
| IDROTASERVICOENVIO | NUMBER(10,0) | Id rota serviço para envio | OPERACIONAL | — |
| VARIAVEIS | CLOB | Coluna destinada ao armazenamento das variáveis utilizadas na execução do fluxo; | OPERACIONAL | — |
| REPROCESSAR | VARCHAR2(1) | Indica se o registro está sendo reprocessado ou não; | OPERACIONAL | — |
| IDFLUXO | NUMBER(10,0) | Coluna para referenciar o fluxo | OPERACIONAL | — |
| CODEMPRESAFILIAL | VARCHAR2(255) | Código da empresa filial do registro. | OPERACIONAL | — |
| IDCARGAINICIAL | NUMBER(10,0) | Id da carga inicial | OPERACIONAL | — |
| HASHDADOS | VARCHAR2(50) | Hash em md5 dos dadosTransformados | OPERACIONAL | — |
| ATIVOITEM | VARCHAR2(1) | Status do item da integração | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
