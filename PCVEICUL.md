# 📊 Tabela: PCVEICUL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODVEICULO | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| PLACA | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| MARCA | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| QTPALETE | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| VOLUME | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| PESOCARGAKG | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| PESOCARGAKG2 | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPOVEICULO | VARCHAR2(1) | Tipo veiculo | OPERACIONAL | — |
| PROPRIO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| VALORKMRODADO | NUMBER(10,4) | Sem descrição | OPERACIONAL | — |
| ALTURA | NUMBER(10,3) | Sem descrição | OPERACIONAL | — |
| LARGURA | NUMBER(10,3) | Sem descrição | OPERACIONAL | — |
| COMPRIMENTO | NUMBER(10,3) | Sem descrição | OPERACIONAL | — |
| VLDIARIA | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(50) | Sem descrição | OPERACIONAL | — |
| CODFUNCALTSIT | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| RASTREADO | VARCHAR2(1) | Campo (S ou N), para indicar se a rota possui rastreamento, caso esteja marcada (S), na montagem de carga ou faturamento | OPERACIONAL | — |
| CODLOCALIZACAO | NUMBER(8,0) | Indica a localização do veículo, que poderá ser alterado no cadastro, no registro de saída ou entrada de veículos. | OPERACIONAL | — |
| MEDIAKM | NUMBER(12,2) | Valor médio de quilômetros rodados pelo veículo. | OPERACIONAL | — |
| KMINICIAL | NUMBER(12,2) | Quilometragem do veículo no momento da sua compra. Usado para ter noção da quantidade de quilômetros já rodados. | OPERACIONAL | — |
| KMATUAL | NUMBER(12,2) | Quilometragem atual do veículo. | OPERACIONAL | — |
| QTEIXOS | NUMBER(2,0) | Quantidade de eixos existentes no veículo. | OPERACIONAL | — |
| QTRODAS | NUMBER(2,0) | Quantidade de rodas do veículo. | OPERACIONAL | — |
| QTTANQUES | NUMBER(2,0) | Quantidade de tanques de combustível no veículo. | OPERACIONAL | — |
| QTLITROS | NUMBER(6,2) | Capacidade de litros do tanque de combustível do veículo. | OPERACIONAL | — |
| ULTVIAGEM | NUMBER(6,0) | Número do Carregamento da última viagem feita pelo veículo. | OPERACIONAL | — |
| CHASSI | VARCHAR2(25) | Código do Chassi do veículo. | OPERACIONAL | — |
| COR | VARCHAR2(20) | Descrição da Cor do veículo. | OPERACIONAL | — |
| OBS2 | VARCHAR2(120) | Espaço para informar observações diversas sobre o veículo. | OPERACIONAL | — |
| CODROTAPRINC | NUMBER(4,0) | Indica o código da rota principal. | OPERACIONAL | — |
| PRIORIDADE | NUMBER(2,0) | Indica prioridade de utilização. | OPERACIONAL | — |
| NOMEPROPRIETARIO | VARCHAR2(150) | Indica nome/razão social do proprietário. | OPERACIONAL | — |
| ANTT | VARCHAR2(20) | Agência nacional de transporte terrestres. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Cód. da transportadora vinculada ao veículo. | OPERACIONAL | — |
| VLFIXO | NUMBER(12,2) | Vl. fixo de entrega. | OPERACIONAL | — |
| VLPED | NUMBER(12,2) | Vl. de entrega por pedido. | OPERACIONAL | — |
| VALORKG | NUMBER(18,6) | Valor pago por kilo de produto. | OPERACIONAL | — |
| CODIGORNTRC | VARCHAR2(30) | Registro Nacional de Transp. | OPERACIONAL | — |
| UFPLACAVEICULO | VARCHAR2(2) | UF da placa do veículo. | OPERACIONAL | — |
| CIDADEPLACAVEICULO | VARCHAR2(30) | Cidade da placa do veículo. | OPERACIONAL | — |
| CGCCPFPROPRIETARIO | VARCHAR2(15) | Indica o número do CNPJ/CPF do proprietário. | OPERACIONAL | — |
| TIPOVEICULO2 | VARCHAR2(2) | Tipo veiculo | OPERACIONAL | — |
| TIPOVEICUEDI | NUMBER(3,0) | Tipo de veiculo (EDI Fiscal) | OPERACIONAL | — |
| RENAVAM | VARCHAR2(11) | Renavam do veiculo | OPERACIONAL | — |
| TIPORODADO | VARCHAR2(2) | Tipo de rodado | OPERACIONAL | — |
| TIPOCARROCERIA | VARCHAR2(2) | Tipo da carroceria | OPERACIONAL | — |
| IEPROPRIETARIO | VARCHAR2(14) | Inscrição Estadual do proprietario | OPERACIONAL | — |
| UFPROPRIETARIO | VARCHAR2(2) | UF do proprietario | OPERACIONAL | — |
| TIPOPROPRIETARIO | NUMBER(1,0) | Tipo do proprietario | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW | Identifica a integração com My Frota. | OPERACIONAL | — |
| CODTIPOVEICULO | NUMBER(3,0) | Código do tipo de veiculo para Custo de Transporte | OPERACIONAL | — |
| COMBUSTIVEL | VARCHAR2(10) | Qual o combustivel do veículo: Gasolina, Diesel ou Álcool | OPERACIONAL | — |
| COMBUSTIVELATIVO | VARCHAR2(1) | Informa se o combústivel é Ativo ("S") ou Inativo ("N") | OPERACIONAL | — |
| CONSUMOPADRAO | NUMBER(6,3) | Consumo estimado para o veículo | OPERACIONAL | — |
| CONTROLEACUMULADO | NUMBER(10,1) | Informa o controle de combustivel | OPERACIONAL | — |
| CONTROLEDECONSUMO | VARCHAR2(1) | Se utiliza controle de consumo ou não | OPERACIONAL | — |
| DATAINICIOCONTROLE | DATE | Data de inicio do controle de consumo | OPERACIONAL | — |
| CONTROLEUSOINICIAL | NUMBER(10,1) | Valor de inicio do consumo | OPERACIONAL | — |
| HODOMETROINICIAL | NUMBER(10,1) | Kilometragem inicial | OPERACIONAL | — |
| TIPODECONSUMO | VARCHAR2(30) | Tipo de consumo do veículo | OPERACIONAL | — |
| RETERFRETEAUTON | VARCHAR2(1) | Flag para determinar se haverá retenção de imposto autônomo no serviço de frete | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(20) | Indica o código do veículo na SofitView | OPERACIONAL | — |
| DTULTALTERSOFITVIEW | DATE | Indica a data que o veículo foi integrado com a SofitView | OPERACIONAL | — |
| DTEXCLUSAOSOFITVIEW | DATE | Indica a data que o veículo foi inativado na SofitView | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
