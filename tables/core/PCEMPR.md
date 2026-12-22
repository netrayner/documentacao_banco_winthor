# 📊 Tabela: PCEMPR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MATRICULA | NUMBER(8,0) | Matrícula | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(40) | Nome | OPERACIONAL | — |
| DT_EXCLUSAO | DATE | Data de Exclusão | OPERACIONAL | — |
| NOME_GUERRA | VARCHAR2(15) | Nome_guerra | OPERACIONAL | — |
| ADMISSAO | DATE | Data de admissão | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| BAIRRO | VARCHAR2(25) | Bairro do cadastro de usuário | OPERACIONAL | — |
| CIDADE | VARCHAR2(20) | Cidade | OPERACIONAL | — |
| ESTADO | VARCHAR2(2) | Estado | OPERACIONAL | — |
| FONE | VARCHAR2(13) | Fone | OPERACIONAL | — |
| CODSETOR | NUMBER(6,0) | Cód. do setor | OPERACIONAL | — |
| USUARIOBD | VARCHAR2(15) | Usuário (login) | OPERACIONAL | — |
| SENHABD | VARCHAR2(32) | Senhabd | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação | OPERACIONAL | — |
| CPF | VARCHAR2(20) | CPF | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(1) | Tipo de venda | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Cód. da filial | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Cód. do usuário | OPERACIONAL | — |
| CELULAR | VARCHAR2(13) | Celular | OPERACIONAL | — |
| NUMBANCO | NUMBER(3,0) | Numbanco | OPERACIONAL | — |
| NUMAGENCIA | NUMBER(4,0) | Numagencia | OPERACIONAL | — |
| NUMCCORRENTE | VARCHAR2(15) | Numccorrente | OPERACIONAL | — |
| NUMCENTRALPA | NUMBER(4,0) | Numcentralpa | OPERACIONAL | — |
| NUMCENTRALTEL | VARCHAR2(20) | Numcentraltel | OPERACIONAL | — |
| PERMITEALTJUROSBX | VARCHAR2(1) | Permitealtjurosbx | OPERACIONAL | — |
| VLAUMENTOLIMCRED | NUMBER(14,2) | Vlaumentolimcred | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo | OPERACIONAL | — |
| RG | VARCHAR2(20) | Rg | OPERACIONAL | — |
| CTPS | VARCHAR2(20) | Ctps | OPERACIONAL | — |
| PIS | VARCHAR2(20) | Pis | OPERACIONAL | — |
| FUNCAO | VARCHAR2(30) | Funcao | OPERACIONAL | — |
| EMAIL | VARCHAR2(50) | Email | OPERACIONAL | — |
| FATORCOMISSAO | NUMBER(10,6) | Fator de comissão | OPERACIONAL | — |
| DTEXPIRASENHA | DATE | Dtexpirasenha | OPERACIONAL | — |
| VLCOMISSTON | NUMBER(14,2) | Vlcomisston | OPERACIONAL | — |
| VLCOMISSENT | NUMBER(14,2) | Vlcomissent | OPERACIONAL | — |
| VLLIMCREDCOMPRA | NUMBER(14,2) | Vllimcredcompra | OPERACIONAL | — |
| DTINICIOLIMCREDCOMPRA | DATE | Dtiniciolimcredcompra | OPERACIONAL | — |
| DTFIMLIMCREDCOMPRA | DATE | Dtfimlimcredcompra | OPERACIONAL | — |
| CODCONFERENTE | NUMBER(8,0) | Cód. do conferente | OPERACIONAL | — |
| CODFUNCAO | NUMBER(4,0) | Codfuncao | OPERACIONAL | — |
| SERIECTPS | VARCHAR2(15) | Seriectps | OPERACIONAL | — |
| GERACCCARD | VARCHAR2(1) | Geracccard | OPERACIONAL | — |
| MATRICULACCCARD | NUMBER(10,0) | Matricula cccard | OPERACIONAL | — |
| VLSALCARTEIRA | NUMBER(10,2) | Vlsalcarteira | OPERACIONAL | — |
| VLSALARIO | NUMBER(10,2) | Vlsalario | OPERACIONAL | — |
| RESCISAO | DATE | Rescisao | OPERACIONAL | — |
| NUMFILHOS | NUMBER(2,0) | Numfilhos | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(40) | Complemento | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(100) | Observacao | OPERACIONAL | — |
| PERCVT | NUMBER(5,2) | Percvt | OPERACIONAL | — |
| VLPLANOSAUDE | NUMBER(10,2) | Vlplanosaude | OPERACIONAL | — |
| VLSALFAMILIA | NUMBER(10,2) | Vlsalfamilia | OPERACIONAL | — |
| PERCINSS | NUMBER(5,2) | Percinss | OPERACIONAL | — |
| VLPENSAOALIMENTICIA | NUMBER(10,2) | Vlpensaoalimenticia | OPERACIONAL | — |
| VLADICIONAL | NUMBER(10,2) | Vladicional | OPERACIONAL | — |
| VLVALES | NUMBER(10,2) | Vlvales | OPERACIONAL | — |
| VLMAXLIBPEDIDO | NUMBER(16,3) | Vlmaxlibpedido | OPERACIONAL | — |
| CNH | VARCHAR2(15) | Cnh | OPERACIONAL | — |
| UFCNH | VARCHAR2(2) | Ufcnh | OPERACIONAL | — |
| TIPOENVIO | VARCHAR2(1) | Tipoenvio | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Codfornec | OPERACIONAL | — |
| PERCOMMOT | NUMBER(5,2) | Percommot | OPERACIONAL | — |
| VLFRETEENTREGA | NUMBER(10,4) | Vlfreteentrega | OPERACIONAL | — |
| CODVEICULO | NUMBER(4,0) | Veículo | OPERACIONAL | — |
| PERMITEALTDESCBX | VARCHAR2(1) | Permitealtdescbx | OPERACIONAL | — |
| REFERENCIAPESSOAL | VARCHAR2(100) | Referenciapessoal | OPERACIONAL | — |
| DDDTEL | NUMBER(3,0) | DDD | OPERACIONAL | — |
| NOMEPAI | VARCHAR2(60) | Nomepai | OPERACIONAL | — |
| NOMEMAE | VARCHAR2(60) | Nomemae | OPERACIONAL | — |
| CATEGORIACNH | VARCHAR2(3) | Categoria CNH | OPERACIONAL | — |
| TIPOMOTORISTA | VARCHAR2(1) | Tipomotorista | OPERACIONAL | — |
| SEXO | VARCHAR2(1) | Sexo | OPERACIONAL | — |
| DTNASC | DATE | Data de nascimento | OPERACIONAL | — |
| DTVALIDADECNH | DATE | Data de validade da CNH | OPERACIONAL | — |
| ORGAOEMISSORRG | VARCHAR2(20) | Orgaoemissorrg | OPERACIONAL | — |
| NACIONALIDADE | VARCHAR2(40) | Nacionalidade | OPERACIONAL | — |
| ESTADOCIVIL | VARCHAR2(25) | Estado civil | OPERACIONAL | — |
| PROFISSAO | VARCHAR2(30) | Profissao | OPERACIONAL | — |
| USUARIOLOGADO | VARCHAR2(1) | Usuariologado | OPERACIONAL | — |
| NUMDVAGENCIA | VARCHAR2(2) | Numdvagencia | OPERACIONAL | — |
| NUMCONEXOES | NUMBER(4,0) | Numconexoes | OPERACIONAL | — |
| NUMCONEXOESATUAL | NUMBER(4,0) | Numconexoesatual | OPERACIONAL | — |
| GRUPOEMAIL | VARCHAR2(10) | Grupo email | OPERACIONAL | — |
| NOMEEMAIL | VARCHAR2(40) | Nomeemail | OPERACIONAL | — |
| PERCMINJUROSMORA | NUMBER(8,4) | Percminjurosmora | OPERACIONAL | — |
| PERCMAXJUROSMORA | NUMBER(8,4) | Percmaxjurosmora | OPERACIONAL | — |
| CODIDIOMA | VARCHAR2(6) | Codidioma | OPERACIONAL | — |
| PERCEXCLIMCRED | NUMBER(8,4) | Percexclimcred | OPERACIONAL | — |
| ENVIAFV | VARCHAR2(1) | Enviafv | OPERACIONAL | — |
| PERCREDUZCOMISRCA | NUMBER(6,2) | Percreduzcomisrca | OPERACIONAL | — |
| VLSALDOLIMALTCREDITO | NUMBER(14,2) | Vlsaldolimaltcredito | OPERACIONAL | — |
| DTINICIO | DATE | Dtinicio | OPERACIONAL | — |
| TIPOATENDE | VARCHAR2(1) | Tipoatende | OPERACIONAL | — |
| IPRF | VARCHAR2(14) | IPRF | OPERACIONAL | — |
| GRUPOOS | NUMBER(15,0) | Grupo OS | OPERACIONAL | — |
| CODBARRA | VARCHAR2(20) | Cód. de barras | OPERACIONAL | — |
| OBSINATIVO | VARCHAR2(100) | Obsinativo | OPERACIONAL | — |
| NUMDIASPAGTORETROATIVO | NUMBER(4,0) | Número de Dias Máximo permitido ao usuário para pagamento retroativo de título através da rotina 1207. | OPERACIONAL | — |
| VENDAASSISTIDA | VARCHAR2(1) | Indica que o usuário é de venda assistida (a rotina 316 irá pedir Usuário e senha ao iniciar o Pedido). | OPERACIONAL | — |
| NUMCAIXABALCAO | NUMBER(8,0) | Número do Caixa Balcão. Usado na rotina 528 e 1432. | OPERACIONAL | — |
| CODIGOPERFIL | NUMBER(20,0) | Código do Perfil para WMS. | OPERACIONAL | — |
| MAXTEMPOSECAOOCIOSA | NUMBER(6,0) | Tempo máximo para o menu ficar aberto com usuário ocioso. | OPERACIONAL | — |
| USARATEIOCOMISSAOOPERADOR | VARCHAR2(1) | Incica se usa rateio de comissão com operador. | OPERACIONAL | — |
| OBS | VARCHAR2(60) | Observação do motorista. | OPERACIONAL | — |
| PERMITEPERSONCAD | VARCHAR2(1) | Informa se o usuário tem permissão para personalizar os cadastros. | OPERACIONAL | — |
| NUMIDENTIFICADORECF | VARCHAR2(13) | Indica a numeração do funcionário para impressão de Cód. Barra | OPERACIONAL | — |
| TIPOAGENTECOB | VARCHAR2(1) | Definir o tipo de agente de cobrança entre interno e externo. | OPERACIONAL | — |
| DIASCOB | NUMBER(6,0) | Indica o número de dias de atraso título p/ cobrança externa. | OPERACIONAL | — |
| LIMITEDESCONTO561 | NUMBER(5,2) | Indica o limite de desconto. | OPERACIONAL | — |
| NUMINSS | VARCHAR2(12) | Indica o número do INSS do motorista. | OPERACIONAL | — |
| USABIOMETRIAMENU | VARCHAR2(1) | Indica se utiliza controle biometria login. | OPERACIONAL | — |
| PERCDESC | NUMBER(10,4) | Indica o percentual máximo a ser aplicado. | OPERACIONAL | — |
| NUMDVCONTA | VARCHAR2(2) | Indica o digito verificador da conta corrente. | OPERACIONAL | — |
| AREAATUACAO | VARCHAR2(40) | Indica a área de atuação do funciónario. | OPERACIONAL | — |
| NUMDIASMAXPRORROG | NUMBER(4,0) | Numero máximo de dias para Prorrogação por usuário. Cadastrado na 528 e verificado na 1231. | OPERACIONAL | — |
| TIPOCOMISSAO | VARCHAR2(1) | Indica o tipo de comissão ([P]-Percentual, [V]-Valor). | OPERACIONAL | — |
| COMISSAOFIXA | NUMBER(10,2) | Indica o valor de comissão fixa. | OPERACIONAL | — |
| USAAVISOAUTOMENU | VARCHAR2(1) | Atualiza aviso automaticamente no menu. | OPERACIONAL | — |
| RESPLIBCADASTRO | VARCHAR2(1) | RESPONSÁVEL OU NÃO PELA LIBERAÇÃO DO CADASTRAMENTO DE CONTATO/ SÓCIO DO CLIENTE | OPERACIONAL | — |
| PERCMAXDESCTITULO | NUMBER(10,4) | Percentual máximo de desconto de título | OPERACIONAL | — |
| USATABELACLIENTE | VARCHAR2(1) | Utilizar Tabela de Preço por Cliente | OPERACIONAL | — |
| VLMAXLIMCREDCLI | NUMBER(14,2) | Valor Máximo de Limite de Crédito do Cliente | OPERACIONAL | — |
| ORGAOEMISSORCNH | VARCHAR2(20) | Campo referente ao Orgão emissor da CNH | OPERACIONAL | — |
| QTDEPENDENTES | NUMBER(4,0) | Quantidade de dependentes do funcionário | OPERACIONAL | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do centro de custo | OPERACIONAL | — |
| CONCEDERABATIMENTO | VARCHAR2(1) | Armazena se o funcionário tem permissão para conceder ou não abatimento nas vendas | OPERACIONAL | — |
| USUARIOLOGADORF | VARCHAR2(1) | Informa se esta logado no RF | OPERACIONAL | — |
| CODPERFIL | NUMBER(6,0) | Código do Perfil | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW(16) | Identifica a integração com My Frota. | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Código da cidade. | OPERACIONAL | — |
| VLLIMMAXPEDCOMPRA | NUMBER(14,2) | Limite Máximo Liberação Pedido Compra | OPERACIONAL | — |
| DTDEMISSAO | DATE | Data de demissão. | OPERACIONAL | — |
| CHAPA_RM | VARCHAR2(16) | Número chapa integração RM. | OPERACIONAL | — |
| RAMAL | NUMBER(6,0) | Ramal do Operador | OPERACIONAL | — |
| AUTOCHEQUEBLOQVENDA | VARCHAR2(1) | Autorizar cheque bloqueado venda | OPERACIONAL | — |
| SENHAHASH | VARCHAR2(32) | Senha de acesso ao Winthor, utilizando nova forma de criptografia | OPERACIONAL | — |
| MOTIVOINATIVACAO | VARCHAR2(2000) | Motivo Inativação | OPERACIONAL | — |
| VLRLIMAPROVARSOLICITACAO | NUMBER(14,2) | Vl. lim. de aprovação de solicitação | OPERACIONAL | — |
| FIID | VARCHAR2(50) | Identificação da usuário no FLUIG Identity | OPERACIONAL | — |
| AREAATUACAO_COMPRA | VARCHAR2(1) | Aréa de atuação do funcionario: compras | OPERACIONAL | — |
| AREAATUACAO_VENDAS | VARCHAR2(1) | Aréa de atuação do funcionario: vendas | OPERACIONAL | — |
| AREAATUACAO_FINANCEIRO | VARCHAR2(1) | Aréa de atuação do funcionario: financeiro | OPERACIONAL | — |
| AREAATUACAO_LOGISTICA | VARCHAR2(1) | Aréa de atuação do funcionario: logistica | OPERACIONAL | — |
| AREAATUACAO_EXPEDICAO | VARCHAR2(1) | Aréa de atuação do funcionario: expedição | OPERACIONAL | — |
| AREAATUACAO_RH | VARCHAR2(1) | Aréa de atuação do funcionario: RH | OPERACIONAL | — |
| AREAATUACAO_FISCAL | VARCHAR2(1) | Aréa de atuação do funcionario: fiscal | OPERACIONAL | — |
| AREAATUACAO_CONTABIL | VARCHAR2(1) | Aréa de atuação do funcionario: contabil | OPERACIONAL | — |
| AREAATUACAO_OUTROS | VARCHAR2(1) | Aréa de atuação do funcionario: outros | OPERACIONAL | — |
| TIPOCARGO | VARCHAR2(100) | Cargo atual | OPERACIONAL | — |
| CEP | VARCHAR2(8) | CEP | OPERACIONAL | — |
| LIM_REDUCAOCREDITO | NUMBER(12,6) | % limite de redução de crédito de cliente por determinado funcionário | OPERACIONAL | — |
| LIM_AUMENTOCREDITO | NUMBER(12,6) | % limite de aumento de crédito de cliente por determinado funcionário | OPERACIONAL | — |
| PERIODO_ALTERACAOCREDITO | NUMBER(3,0) | Período mínimo entre alterações de crédito de certo cliente por determinado funcionário | OPERACIONAL | — |
| PERDESCMAXITEM | NUMBER(6,2) | Percentual maximo de desconto por item | OPERACIONAL | — |
| PERDESCMAXRODAPE | NUMBER(6,2) | Percentual maximo de desconto rodape | OPERACIONAL | — |
| DIGITALPOLEGAR | BLOB | Digital dedo polegar | OPERACIONAL | — |
| DIGITALINDICADOR | BLOB | Digital dedo indicado | OPERACIONAL | — |
| DIGITALMEDIO | BLOB | Digital dedo medio | OPERACIONAL | — |
| DIGITALANELAR | BLOB | Digital dedo anelar | OPERACIONAL | — |
| DIGITALMINIMO | BLOB | Digital dedo minimo | OPERACIONAL | — |
| DEDOPRIORITARIO | VARCHAR2(1) | Digital prioritaria | OPERACIONAL | — |
| SITUACAO_CCW | VARCHAR2(1) | Situação de acesso a central controle do Wintor | OPERACIONAL | — |
| USERMYAUDIT | VARCHAR2(200) | Usuário de acesso ao myAudit | OPERACIONAL | — |
| SENHAMYAUDIT | VARCHAR2(100) | Senha de acesso ao myAudit | OPERACIONAL | — |
| USERMYBI | VARCHAR2(200) | Usuário de acesso ao myBI | OPERACIONAL | — |
| SENHAMYBI | VARCHAR2(100) | Senha de acesso ao myBI | OPERACIONAL | — |
| USERGOGEO | VARCHAR2(200) | Usuário de acesso ao GoGeo | OPERACIONAL | — |
| SENHAGOGEO | VARCHAR2(100) | Senha de acesso ao GoGeo2 | OPERACIONAL | — |
| EMITIRPEDIDO | VARCHAR2(1) | O usuário podera emitir pedido | OPERACIONAL | — |
| EMITIRORCAMENTO | VARCHAR2(1) | O usuário podera emitir orcamento | OPERACIONAL | — |
| PERSONALEMBRETE | DATE | Controla a data de lembrete para preenchimento dos dados de persona no WTA. | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(10) | Indica o código do funcionário na SofitView | OPERACIONAL | — |
| DTULTALTERSOFITVIEW | TIMESTAMP(6) | Indica a data que o funcionário foi integrado com a SofitView | OPERACIONAL | — |
| DTEXCLUSAOSOFITVIEW | TIMESTAMP(6) | Indica a data que o funcionário foi inativado na SofitView | OPERACIONAL | — |
| VOIPMUNDOIPTOKEN | VARCHAR2(100) | IP token de conexão ao Voip mundo | OPERACIONAL | — |
| VOIPMUNDOIPKEY | VARCHAR2(100) | IP key de conexão ao Voip mundo | OPERACIONAL | — |
| TELEFONERAMAL | VARCHAR2(15) | Número do telefone/ramal do operador para recebimento de ligações externas e/ou internas, utilizado também no projeto VOIP | OPERACIONAL | — |
| VOIPMUNDOIDCHAMADA | VARCHAR2(20) | ID utilizado para realizar a chamada e identificador na conexão com o VoipMundo | OPERACIONAL | — |
| HASHSENHAWINTHOR | VARCHAR2(250) | Campo para armezenar hash da senha referente ao usuário do winthor | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração | OPERACIONAL | — |
| ACESSOWEBCOMPRAS | VARCHAR2(1) | verifica se tem acesso ao WebCompras | OPERACIONAL | — |
| ACESSOWEBVERBAS | VARCHAR2(1) | verifica se tem acesso ao WebVerbas | OPERACIONAL | — |
| LIMITEFUNDONEGATIVO | NUMBER(18,6) | Campo para informar o limite para o fundo multifilial negativo | OPERACIONAL | — |
| CODIBGE | NUMBER(10,0) | Código de IBGE | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| CODFILIALINTEGRACAO | NUMBER(3,0) | Código da Filial de Integração | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data Alteracao | OPERACIONAL | — |
| ALTERARSENHAPROXIMOLOGIN | VARCHAR2(1) | Define se o usuário necessita trocar a senha no próximo login no menu do Winthor | OPERACIONAL | — |
| CODPERFILACESSO | NUMBER(6,0) | Código do Perfil de acesso | OPERACIONAL | — |
| CODTIPOCHAVEPIX | VARCHAR2(2) | Código do tipo da chave PIX | OPERACIONAL | — |
| CHAVEPIX | VARCHAR2(100) | Chave do PIX | OPERACIONAL | — |
| ANOTACOES | VARCHAR2(4000) | Anotações relacionadas ao funcionário | OPERACIONAL | — |
| SOBRENOME | VARCHAR2(40) | Sobrenome do usuário, necessário devido à utilização do Totvs Identity | OPERACIONAL | — |
| HABILITARLOGINIDENTITY | VARCHAR2(1) | Habilita para o usuário o login via Totvs Identity | OPERACIONAL | — |
| CLIENT_ID | VARCHAR2(64) | Código de credencial do usuário | OPERACIONAL | — |
| CLIENT_ID_DATA_CRIADO | DATE | Data de criação da credencial | OPERACIONAL | — |
| CLIENT_ID_USUARIO_CRIACAO | NUMBER(8,0) | Usuário de criação da credencial | OPERACIONAL | — |
| AGENTID | VARCHAR2(36) | Identificador do Agente | OPERACIONAL | — |
| USUARIOAGENTELYNN | VARCHAR2(1) | Identifica o usuário do agente Lynn | OPERACIONAL | — |
| TENANTID | VARCHAR2(36) | Identificador do tenant | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Colaboradores ativos:** filtre `E.SITUACAO = 'A'`, `E.DTDEMISSAO IS NULL` e `E.CODIGOPERFIL <> 6`.
- **Domínio de `SITUACAO`:** `'A'` = Ativo, `'D'` = Demitido, `'F'` = Férias / Afastado.
- **Vínculo em operações WMS e Transporte:** `MATRICULA` é referenciada por `PCMOVENDPEND.CODFUNCOS` / `CODFUNCCONF` e `PCCARREG.CODMOTORISTA` / `CODFUNCAJUD`.

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
