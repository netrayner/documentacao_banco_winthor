# 📊 Tabela: PCCLIENTFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IMPORTADO | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CGCENT | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| CLIENTE | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| FANTASIA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| IEENT | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| IMENT | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| RG | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| ORGAORG | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| CODCLIPALM | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| CODATV1 | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| ENDERENT | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| NUMEROENT | VARCHAR2(6) | Sem descrição | OPERACIONAL | — |
| COMPLEMENTOENT | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| BAIRROENT | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TELENT | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| MUNICENT | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| ESTENT | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CEPENT | VARCHAR2(9) | Sem descrição | OPERACIONAL | — |
| PAISENT | VARCHAR2(18) | Sem descrição | OPERACIONAL | — |
| PONTOREFER | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| ENDERCOB | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| COMPLEMENTOCOB | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| NUMEROCOB | VARCHAR2(6) | Sem descrição | OPERACIONAL | — |
| BAIRROCOB | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| TELCOB | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| MUNICCOB | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| ESTCOB | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CEPCOB | VARCHAR2(9) | Sem descrição | OPERACIONAL | — |
| ENDERCOM | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| NUMEROCOM | VARCHAR2(6) | Sem descrição | OPERACIONAL | — |
| COMPLEMENTOCOM | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| BAIRROCOM | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| MUNICCOM | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| ESTCOM | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CEPCOM | VARCHAR2(9) | Sem descrição | OPERACIONAL | — |
| TELCOM | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| FAXCOM | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| CODUSUR1 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODUSUR2 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| FAXCLI | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| CODPRACA | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| PREDIOPROPRIO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| OBS2 | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| OBS3 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| OBS4 | VARCHAR2(60) | Sem descrição | OPERACIONAL | — |
| OBSCREDITO | VARCHAR2(30) | Sem descrição | OPERACIONAL | — |
| TELENT1 | VARCHAR2(13) | Sem descrição | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| CAIXAPOSTAL | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |
| OBSENTREGA1 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBSENTREGA2 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBSENTREGA3 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| OBSENTREGA4 | VARCHAR2(75) | Sem descrição | OPERACIONAL | — |
| NUMBANCO1 | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| NUMAGENCIA1 | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMCCORRENTE1 | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| NUMBANCO2 | NUMBER(3,0) | Sem descrição | OPERACIONAL | — |
| NUMAGENCIA2 | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| NUMCCORRENTE2 | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| QTCHECKOUT | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| SITE | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| OBSGERENCIAL1 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| OBSGERENCIAL2 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| OBSGERENCIAL3 | VARCHAR2(80) | Sem descrição | OPERACIONAL | — |
| LATITUDE | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| LONGITUDE | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| DATACOLETA | DATE | Sem descrição | OPERACIONAL | — |
| OBSERVACAO_PC | VARCHAR2(4000) | Sem descrição | OPERACIONAL | — |
| DTINCLUSAO | DATE | Grava Data e Hora da Última Importação. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente que será usado em conjunto com o campo cnpj para identificar o cliente no caso de ter no cadastro mais de um cliente com mesmo cnpj | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de Alteração no registro | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | CÓdigo de cobranca | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | CÓdigo do plano de pagamento | OPERACIONAL | — |
| EMAILNFE | VARCHAR2(100) | Email NFE | OPERACIONAL | — |
| CODCIDADEIBGE | NUMBER(10,0) | Codigo cidade ibge | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | codigo filial NF | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | consumidor final | OPERACIONAL | — |
| CONTRIBUINTE | VARCHAR2(1) | Contribuinte | OPERACIONAL | — |
| CLIENTPROTESTO | VARCHAR2(1) | cliente protsto | OPERACIONAL | — |
| ENVIONFEMAILCOM | VARCHAR2(1) | envia nf por email | OPERACIONAL | — |
| DIASEMANA | VARCHAR2(10) | Dia da semana para roteirização | OPERACIONAL | — |
| NUMSEMANA | NUMBER(4,0) | Número da semana para roteirização | OPERACIONAL | — |
| SEQUENCIA | NUMBER(4,0) | Sequência para roteirização | OPERACIONAL | — |
| PERIODICIDADE | VARCHAR2(10) | Periodicidade para roteirização | OPERACIONAL | — |
| SIMPLESNACIONAL | VARCHAR2(1) | Indica se cliente aderiu ao simples nacional | OPERACIONAL | — |
| CODPAIS | NUMBER(6,0) | Código do País | OPERACIONAL | — |
| DTNASC | DATE | Indica a data de nascimento do pré-cadastro | OPERACIONAL | — |
| MOTIVOREJEICAO | VARCHAR2(4000) | Indica o motivo da rejeição do pré-cadastro | OPERACIONAL | — |
| FRETEDESPACHO | VARCHAR2(1) | Define o tipo de frete do cliente | OPERACIONAL | — |
| TELCELENT | VARCHAR2(13) | Telefone do cliente no força de vendas | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão do registro | OPERACIONAL | — |
| CODUSUARIOEXC | NUMBER(8,0) | Código do usuário que excluiu | OPERACIONAL | — |
| MOTIVOEXCLUSAO | VARCHAR2(200) | Motivo da exclusão do registro | OPERACIONAL | — |
| PARTICIPAFUNCEP | VARCHAR2(1) | Defini se o cliente participa do FUNCEP | OPERACIONAL | — |
| CALCULAST | VARCHAR2(1) | Indica se o cliente irá calcular ST | OPERACIONAL | — |
| CLIENTEFONTEST | VARCHAR2(1) | Indica se o cliente é optante pelo cálculo do ST fonte na importação de registros da integradora. | OPERACIONAL | — |
| OBS5 | VARCHAR2(60) | Observação 5 | OPERACIONAL | — |
| CGCENTREGA | VARCHAR2(18) | CPF/CNPJ Entrega | OPERACIONAL | — |
| CODCIDADEIBGECOM | NUMBER(10,0) | Código IBGE da Cidade de Entrega | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
