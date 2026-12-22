# 📊 Tabela: PCINTEGRACAOROTASERVICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| IDEMPRESAAPI | NUMBER(10,0) | Chave extangeira pra a tabela da empresa API | CHAVE ESTRANGEIRA (FK) | [PCINTEGRACAODADOSEMPRESA](../outros/PCINTEGRACAODADOSEMPRESA.md) |
| SERVICO | VARCHAR2(40) | Armazena o nome da rota de envio ou de busca | OPERACIONAL | — |
| LAYOUTCOMUNICACAO | CLOB | Armazena o layout de comunicação, responsável pelo request e response com a api | OPERACIONAL | — |
| LAYOUTTRANSFORMACAO | CLOB | Armazena o layout de transformação, responsável por transformar os dados recebidos pelo layout de comunicação | OPERACIONAL | — |
| ARQUITETURA | VARCHAR2(20) | Arquitetura da rota | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Armazeza o status da rota | OPERACIONAL | — |
| TIPOPROCESSO | VARCHAR2(80) | Tipo de processo da rota | OPERACIONAL | — |
| AUTENTICADOR | VARCHAR2(1) | Armazena o valor S caso a rota seja uma autenticação | OPERACIONAL | — |
| DATASINCRONISMO | DATE | Data de sincronismo | OPERACIONAL | — |
| REFRESHTOKEN | VARCHAR2(1) | Armazena o valor S caso a rota seja para refresh token | OPERACIONAL | — |
| IDROTAIDEXTERNO | NUMBER(10,0) | Id da rota idexterno | OPERACIONAL | — |
| SOMENTEATUALIZARINTEGRACAOCORE | VARCHAR2(1) | Somente atualizar integração | OPERACIONAL | — |
| IDROTAPRECEDENTE | NUMBER(10,0) | Vincula a rota serviço precedente com a rota precedida | OPERACIONAL | — |
| GRAVARDADOSRECEBIDOS | VARCHAR2(1) | Indica se será gravado os dados recebidos | OPERACIONAL | — |
| PAGINAINICIAL | NUMBER(5,0) | Define a página inicial da busca quando o tipoprocesso for igual a BUSCAR. O padrão é 1; | OPERACIONAL | — |
| MANTERCAMPOSNULOS | VARCHAR2(1) | Define se manterá os campos null do json após a transformação Jolt | OPERACIONAL | — |
| TIPOARQUIVO | VARCHAR2(20) | Sim Tipo de arquivo da integração. Opções: JSON, CSV, TXT, NENHUM | OPERACIONAL | — |
| ZIPREQUIRED | VARCHAR2(1) | Sim Indica se o arquivo requer compactação (ZIP). Opções: S - Sim, N - Não | OPERACIONAL | — |
| QUANTCARGAINICIAL | VARCHAR2(1) | Sim Indica se a rota realiza a request da quantidade da carga inicial | OPERACIONAL | — |
| DISPONIVELURLROTAWTA | VARCHAR2(1) | Indica se a rota vai estar disponivel no endpoint de /resolverUrlsRotasWta | OPERACIONAL | — |
| VALIDARHASHDADOS | VARCHAR2(1) | Habilitado ira validar o hash (md5) dos dadosTransformados para não enviar repetidos | OPERACIONAL | — |
| CAMPOSIGNORARHASHDADOS | VARCHAR2(4000) | Campos do json para ignorar na validação do hash(md5) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
