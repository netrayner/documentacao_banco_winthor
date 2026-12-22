# 📊 Tabela: PCUSUARI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODUSUR | NUMBER(4,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(40) | Nome | OPERACIONAL | — |
| SENHA | VARCHAR2(10) | Senha | OPERACIONAL | — |
| TIPOVEND | VARCHAR2(2) | Tipo de venda | OPERACIONAL | — |
| PERCENT | NUMBER(4,2) | %Comissão VV | OPERACIONAL | — |
| PERCENT2 | NUMBER(6,2) | % Comissão VP | OPERACIONAL | — |
| ENDERECO | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| CIDADE | VARCHAR2(15) | Cidade | OPERACIONAL | — |
| ESTADO | VARCHAR2(2) | Estado | OPERACIONAL | — |
| CEP | VARCHAR2(9) | CEP | OPERACIONAL | — |
| TELEFONE1 | VARCHAR2(13) | Telefone 1 | OPERACIONAL | — |
| TELEFONE2 | VARCHAR2(13) | Telefone 2 | OPERACIONAL | — |
| CPF | VARCHAR2(20) | CPF | OPERACIONAL | — |
| CI | VARCHAR2(20) | CI | OPERACIONAL | — |
| FAX | VARCHAR2(13) | Fax | OPERACIONAL | — |
| BIP | VARCHAR2(20) | Bairro | OPERACIONAL | — |
| MENS1 | VARCHAR2(60) | Mensagem 1 | OPERACIONAL | — |
| MENS2 | VARCHAR2(60) | Mensagem 2 | OPERACIONAL | — |
| MENS3 | VARCHAR2(60) | Mensagem 3 | OPERACIONAL | — |
| MENS4 | VARCHAR2(60) | Mensagem 4 | OPERACIONAL | — |
| BLOQUEIO | VARCHAR2(1) | Bloqueio | OPERACIONAL | — |
| DTINICIO | DATE | Data de início | OPERACIONAL | — |
| DTTERMINO | DATE | Data de fim | OPERACIONAL | — |
| MOTIVO | VARCHAR2(40) | Motivo | OPERACIONAL | — |
| DTNASC | DATE | Data de nascimento | OPERACIONAL | — |
| FIRMA | VARCHAR2(40) | Firma | OPERACIONAL | — |
| CGC | VARCHAR2(20) | CNPJ | OPERACIONAL | — |
| BAIRRO | VARCHAR2(25) | Bairro do cadastro de usuário | OPERACIONAL | — |
| CODSUPERVISOR | NUMBER(4,0) | Supervisor | OPERACIONAL | — |
| CONJUGE | VARCHAR2(40) | Cônjuge | OPERACIONAL | — |
| DTNASCONJUGE | DATE | Data de nasc. do cônjuge | OPERACIONAL | — |
| TIPOFIRMA | VARCHAR2(1) | Tipo de firma | OPERACIONAL | — |
| NUMDEP | NUMBER(2,0) | Numdep | OPERACIONAL | — |
| DTULTVENDA | DATE | Dtultvenda | OPERACIONAL | — |
| DTENTREGADOC | DATE | Data de Entrega | OPERACIONAL | — |
| CODCOMOCLIENTE | NUMBER(6,0) | Codcomocliente | OPERACIONAL | — |
| CCORRENTE | VARCHAR2(1) | Ccorrente | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | E-Mail | OPERACIONAL | — |
| DTINFORMATIZA | DATE | Data de Informat. | OPERACIONAL | — |
| NUMSERIEEQUIP | NUMBER(10,0) | Num.Série Equip. | OPERACIONAL | — |
| PROXNUMPED | NUMBER(14,2) | Próximo Num. Pedido — Numeração de pedidos usada pelo sistema. Não pode se repetir. Dois RCA´s não podem ter mesmo número de pedido. A numeração do pedido é iniciada pelo código do RCA. Formato: RRRRNNNNNN - RRRR é o código do RCA, NNNNNN - é a numeração do pedido. | OPERACIONAL | — |
| ULTNUMPED | NUMBER(10,0) | Ultnumped | OPERACIONAL | — |
| NUMBANCO | NUMBER(3,0) | Banco | OPERACIONAL | — |
| NUMAGENCIA | NUMBER(4,0) | Agência | OPERACIONAL | — |
| NUMDVAGENCIA | VARCHAR2(1) | Dv agência | OPERACIONAL | — |
| NUMCCORRENTE | NUMBER(12,0) | Conta corrente | OPERACIONAL | — |
| NUMDVCCORRENTE | VARCHAR2(2) | Dv conta corrente | OPERACIONAL | — |
| DTULTALTERACAO | DATE | Dtultalteracao | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Dtexclusao | OPERACIONAL | — |
| VENDEDORQK | VARCHAR2(1) | Vendedorqk | OPERACIONAL | — |
| CODEQUIPE | NUMBER(4,0) | Código Equipe | OPERACIONAL | — |
| PERMETA | NUMBER(10,2) | Permeta | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial | OPERACIONAL | — |
| OBS1 | VARCHAR2(80) | Observação 1 | OPERACIONAL | — |
| OBS2 | VARCHAR2(80) | Observação 2 | OPERACIONAL | — |
| PROXNUMPEDFORCA | NUMBER(10,0) | Prox.Num.Ped.Forca Venda — Esta numeração marca a seqüência de pedidos do próprio RCA. Geralmente esta numeração controla a numeração de pedidos no palm do RCA. Esta numeração indica se certo pedido do Palm já foi incluído no WinThor. | OPERACIONAL | — |
| BLOQCOMIS | VARCHAR2(1) | Bloqueia Comissão? | OPERACIONAL | — |
| OBSBLOQ | VARCHAR2(30) | Obsbloq | OPERACIONAL | — |
| VLCORRENTE | NUMBER(10,2) | Valor corrente | OPERACIONAL | — |
| VLLIMCRED | NUMBER(10,2) | Valor limite de crédito | OPERACIONAL | — |
| NUMCONSELHO | VARCHAR2(20) | Numconselho | OPERACIONAL | — |
| INSS | NUMBER(12,0) | Inss | OPERACIONAL | — |
| VLVENDAPREV | NUMBER(12,2) | Vlvendaprev | OPERACIONAL | — |
| CODDISTRIB | VARCHAR2(4) | Coddistrib | OPERACIONAL | — |
| DTLIMENTREGADOC | DATE | Data Limite de Entrega | OPERACIONAL | — |
| MASKPREPOSTO | VARCHAR2(9) | Descricao coluna MASKPREPOSTO | OPERACIONAL | — |
| EXPORTADADOS | VARCHAR2(1) | Exportadados | OPERACIONAL | — |
| NUMSERIEEQUIP2 | VARCHAR2(15) | Num.Série Equip. 2 | OPERACIONAL | — |
| DTULTPAGCONSELHO | DATE | Últ. Pag. Conselho | OPERACIONAL | — |
| INSCMUNICIPAL | VARCHAR2(15) | Inscmunicipal | OPERACIONAL | — |
| PRACA1 | VARCHAR2(80) | Praças 1 | OPERACIONAL | — |
| PRACA2 | VARCHAR2(80) | Praças 2 | OPERACIONAL | — |
| ENDERECO2 | VARCHAR2(40) | Endereço | OPERACIONAL | — |
| PERDESCMAX | NUMBER(5,2) | Perdescmax | OPERACIONAL | — |
| EMAIL2 | VARCHAR2(100) | E-Mail2 | OPERACIONAL | — |
| BLOQVENDATLMK | VARCHAR2(1) | Bloqvendatlmk | OPERACIONAL | — |
| AREAATUACAO | VARCHAR2(1) | Área de Atuação | OPERACIONAL | — |
| VLVENDAMINPED | NUMBER(12,2) | Valor venda mín. por pedido | OPERACIONAL | — |
| PERCMETADEPTO | NUMBER(10,2) | Percmetadepto | OPERACIONAL | — |
| TIPOCOMISSAO | VARCHAR2(1) | Tipo de comissão | OPERACIONAL | — |
| USADEBCREDRCA | VARCHAR2(1) | Usa Déb. Crédito RCA? (esp. FV) | OPERACIONAL | — |
| PERCACRESCIMOVENDA | NUMBER(5,2) | Percacrescimovenda | OPERACIONAL | — |
| NUMBANCOPOUP | NUMBER(3,0) | Banco Poup. | OPERACIONAL | — |
| NUMCCORRENTEPOUP | NUMBER(12,0) | C.Cor.Poupança | OPERACIONAL | — |
| NUMAGENCIAPOUP | NUMBER(4,0) | Agência Poup. | OPERACIONAL | — |
| NUMDVCCORRENTEPOUP | VARCHAR2(2) | Dv conta corrente poupança | OPERACIONAL | — |
| NUMDVAGENCIAPOUP | VARCHAR2(1) | Dv agência poupança | OPERACIONAL | — |
| HORAINICONEXAOPALM | NUMBER(2,0) | Horainiconexaopalm | OPERACIONAL | — |
| MINUTOINICONEXAOPALM | NUMBER(2,0) | Minutoiniconexaopalm | OPERACIONAL | — |
| HORAFIMCONEXAOPALM | NUMBER(2,0) | Horafimconexaopalm | OPERACIONAL | — |
| MINUTOFIMCONEXAOPALM | NUMBER(2,0) | Minutofimconexaopalm | OPERACIONAL | — |
| PROXCODCLIPALM | NUMBER(6,0) | Próx. Cód. Cli. Palm — Numeração de clientes cadastrados pelo Palm do RCA. Em alguns forças de vendas este número poderá se repetir em outros RCA´s. Formato: RRRNNN - RRR é o código do RCA, NNN é a numeração do cliente no palm do RCA | OPERACIONAL | — |
| QTITENSPEDPREV | NUMBER(14,2) | Qtitenspedprev | OPERACIONAL | — |
| QTPEDPREV | NUMBER(14,2) | Qtpedprev | OPERACIONAL | — |
| TELPROVEDOR | VARCHAR2(15) | Telefone Provedor | OPERACIONAL | — |
| SENHAPOP | VARCHAR2(10) | Senha POP | OPERACIONAL | — |
| USURPOP | VARCHAR2(40) | Usuário POP | OPERACIONAL | — |
| SERVSMTP | VARCHAR2(30) | Servidor SMTP | OPERACIONAL | — |
| SERVPOP | VARCHAR2(30) | Servidor POP | OPERACIONAL | — |
| USURDIALUP | VARCHAR2(40) | Usuário Dialup | OPERACIONAL | — |
| SENHADIALUP | VARCHAR2(12) | Senha Dialup | OPERACIONAL | — |
| PERCACRESFV | NUMBER(8,2) | % Acréscimo Venda | OPERACIONAL | — |
| ROTAMASTERFOODS | VARCHAR2(20) | Rotamasterfoods | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Próximo Num. Ped. ECF — Numeração de pedidos usada pelo sistema. Não pode se repetir. Dois RCA´s não podem ter mesmo número de pedido. A numeração do pedido é iniciada pelo código do RCA. Formato: RRRRNNNNNN - RRRR - é o código do RCA, NNNNNN - é a numeração do pedido. | OPERACIONAL | — |
| USURLOGIN | VARCHAR2(40) | Usuário Login | OPERACIONAL | — |
| SENHALOGIN | VARCHAR2(10) | Senha Login | OPERACIONAL | — |
| USURDIRFV | VARCHAR2(50) | Diretório do Vendedor | OPERACIONAL | — |
| DIRRECEPCAOFTP | VARCHAR2(50) | Diretório de Recepção | OPERACIONAL | — |
| DIRENVIOFTP | VARCHAR2(50) | Diretório de Envio | OPERACIONAL | — |
| SERVFTP | VARCHAR2(50) | Servidor | OPERACIONAL | — |
| USURFTP | VARCHAR2(40) | Usuário | OPERACIONAL | — |
| SENHAFTP | VARCHAR2(10) | Senha | OPERACIONAL | — |
| PERMETAMETRO | NUMBER(10,2) | Permetametro | OPERACIONAL | — |
| PROXNUMPEDWEB | NUMBER(10,0) | Prox. Num. Ped. Web — Esta numeração marca a seqüência de pedidos do próprio RCA.Geralmente esta numeração controla a numeração de pedidos no palm do RCA.No WinThor, esta numeração serve para indicar se certopedido do palm já foi incluído no WinThor. | OPERACIONAL | — |
| CODOPERACAO | VARCHAR2(3) | Codoperacao | OPERACIONAL | — |
| TIPOPESSOA | VARCHAR2(1) | Indica o tipo do RCA: Pessoa Física ou Pessoa Jurídica. | OPERACIONAL | — |
| PERMITEADIANTCOMISSAO | VARCHAR2(1) | Indica se o RCA poderá receber adiantamento de comissão, através da rotina 1266. | OPERACIONAL | — |
| INDICECPFECHCOMISSAO | VARCHAR2(1) | Indica o valor do índice para este RCA no lançamento de Contas a Pagar | OPERACIONAL | — |
| PERMAXVENDA | NUMBER(18,6) | . | OPERACIONAL | — |
| INDICERATEIOCOMISSAO | NUMBER(5,2) | Indice de rateio de comissão. | OPERACIONAL | — |
| USARRCAOPERADOR | VARCHAR2(1) | Usar RCA do operador da venda. | OPERACIONAL | — |
| PERCOMMETA | NUMBER(8,4) | Indica o percentual de comissão por meta. | OPERACIONAL | — |
| NUMCLIPOS | NUMBER(20,8) | Indice a meta de clientes para positivação. | OPERACIONAL | — |
| VLMAXTROCA | NUMBER(6,2) | Indica o valor máximo para troca. | OPERACIONAL | — |
| COMISSAOFIXA | NUMBER(10,2) | Indica o valor da comissão fixa para o RCA. | OPERACIONAL | — |
| CODMONITOR | NUMBER(8,0) | Indica o código do monitor de venda. | OPERACIONAL | — |
| CODPRACAPRINCIPAL | NUMBER(4,0) | Indica o código da praça principal. | OPERACIONAL | — |
| USACOBRANCACARTAO | VARCHAR2(1) | Usa cobrança cartão. | OPERACIONAL | — |
| EXPORTARECF | VARCHAR2(1) | Exportar RCA Auto Serviço. | OPERACIONAL | — |
| NUMCCORRENTEALFA | VARCHAR2(12) | Numero conta corrente alfa numérico. | OPERACIONAL | — |
| VALIDARACRESCDESCPRECOFIXO | VARCHAR2(1) | Validar acréscimo desconto preço fixo. | OPERACIONAL | — |
| CPFAUX | VARCHAR2(20) | Campo auxiliar para armazenar o cpf sem formatação. | OPERACIONAL | — |
| NUMNOTABLOCO1 | VARCHAR2(10) | Sem descrição | OPERACIONAL | — |
| CODCIDADE | NUMBER(6,0) | Código da cidade | OPERACIONAL | — |
| CODBAIRRO | NUMBER(6,0) | código do bairro | OPERACIONAL | — |
| CODCONTACSRF | NUMBER(10,0) | Código da conta SRF | OPERACIONAL | — |
| PERCINSS | NUMBER(5,2) | Percentual de Inss. | OPERACIONAL | — |
| PERCCSRF | NUMBER(5,2) | Percentual de CRSF. | OPERACIONAL | — |
| PERCPISNFSERVICO | NUMBER(6,2) | Percentual de PIS. | OPERACIONAL | — |
| PERCCOFINSNFSERVICO | NUMBER(6,2) | Percentual de COFINS. | OPERACIONAL | — |
| PERCISS | NUMBER(4,2) | Percentual de ISS. | OPERACIONAL | — |
| PERCIRRF | NUMBER(4,2) | Percentual de IRRF. | OPERACIONAL | — |
| CODCONTAIRRF | NUMBER(10,0) | Código da conta IRRF. | OPERACIONAL | — |
| CODCONTAISS | NUMBER(10,0) | Código da conta ISS. | OPERACIONAL | — |
| CODCONTAINSS | NUMBER(10,0) | Código da conta INSS. | OPERACIONAL | — |
| CODCONTAPIS | NUMBER(10,0) | Código da conta PIS. | OPERACIONAL | — |
| CODCONTACOFINS | NUMBER(10,0) | Código da conta COFINS. | OPERACIONAL | — |
| EXPORTARPARAFORCAVENDAS | VARCHAR2(1) | Exportar para força de vendas | OPERACIONAL | — |
| DIRETORIOASSINATURA | VARCHAR2(200) | Diretório da Assinatura digitalizada do RCA | OPERACIONAL | — |
| MODELOPALM | VARCHAR2(30) | Armazena o Modelo do Palm em poder do RCA | OPERACIONAL | — |
| OBSFORCAVENDAS1 | VARCHAR2(80) | Observações referente ao Palm em poder do RCA | OPERACIONAL | — |
| OBSFORCAVENDAS2 | VARCHAR2(80) | Observações referente ao Palm em poder do RCA | OPERACIONAL | — |
| OBSFORCAVENDAS3 | VARCHAR2(80) | Observações referente ao Palm em poder do RCA | OPERACIONAL | — |
| OBSFORCAVENDAS4 | VARCHAR2(80) | Observações referente ao Palm em poder do RCA | OPERACIONAL | — |
| CODIGOCENTROCUSTO | VARCHAR2(40) | Código do centro de custo | OPERACIONAL | — |
| VISUALIZARPRODDEPTOSEC | VARCHAR2(1) | Visualizar produtos do departamento/secão | OPERACIONAL | — |
| CODCONTAB | VARCHAR2(12) | Conta Contábil | OPERACIONAL | — |
| SIMPLESNACIONAL | VARCHAR2(1) | Optante pelo regime de impostos simples nacional | OPERACIONAL | — |
| COMISSAOSERVICOPRESTADO | NUMBER(12,2) | Comissão RCA serviço prestado. | OPERACIONAL | — |
| FATORCOMISLIQ | NUMBER(18,6) | Fator para acréscimo do valor da comissão por liquidez da rot.1266. | OPERACIONAL | — |
| NUMDEPENDENTES | NUMBER(3,0) | Número de dependentes. | OPERACIONAL | — |
| EXPORTARCOMISSAOFOLHARM | VARCHAR2(1) | Exporta comissão do RCA para folha. | OPERACIONAL | — |
| CODROTA | NUMBER(4,0) | Código da rota do RCA. | OPERACIONAL | — |
| LATITUDE | VARCHAR2(20) | Latitude RCA | OPERACIONAL | — |
| LONGITUDE | VARCHAR2(20) | Longitude RCA | OPERACIONAL | — |
| NUMSELOINICIAL | VARCHAR2(20) | Nro do selo inicial | OPERACIONAL | — |
| NUMSELOFINAL | VARCHAR2(20) | Nro do selo final | OPERACIONAL | — |
| NUMFORMINICIAL | NUMBER(10,0) | Nro do formulário da nf inicial | OPERACIONAL | — |
| NUMFORMFINAL | NUMBER(10,0) | Nro do formulário da nf final | OPERACIONAL | — |
| UTILIZASELOSEFAZ | VARCHAR2(1) | Utiliza controle de formulário sefaz | OPERACIONAL | — |
| SERIENF | VARCHAR2(3) | Série da Nota Fiscal | OPERACIONAL | — |
| USACONTROLEFORMSELOSEFAZ | VARCHAR2(1) | Utiliza o selo da sefaz | OPERACIONAL | — |
| PROXNUMFORM | NUMBER(10,0) | Próximo número do formulário | OPERACIONAL | — |
| PROXNUMSELO | NUMBER(10,0) | Próximo número do selo | OPERACIONAL | — |
| CODCONTASRF | NUMBER(10,0) | Código da conta SRF. | OPERACIONAL | — |
| NUMAIDF | VARCHAR2(30) | Número AIDF | OPERACIONAL | — |
| CPFTITULARCC | VARCHAR2(20) | CPF/CNPJ do titular da conta corrente | OPERACIONAL | — |
| CPFTITULARCP | VARCHAR2(20) | CPF/CNPJ do titular da conta poupança | OPERACIONAL | — |
| CONTRIBINDIVIDUALINSS | VARCHAR2(1) | Flag para dizer se o RCA eh contruibuinte individual do INSS | OPERACIONAL | — |
| NIT | VARCHAR2(20) | Número de Inscrição do Trabalhador | OPERACIONAL | — |
| PARTCLUBEITT | VARCHAR2(1) | Campo que informa se o RCA participa ou não do Clube ITT Colgate (Integração) | OPERACIONAL | — |
| DTFIMVIGCLUBEITT | DATE | Campo que informa a data final da vigência do RCA no Clube ITT Colgate (Integração) | OPERACIONAL | — |
| CHAPA_RM | VARCHAR2(16) | Chapa de identificação da RM | OPERACIONAL | — |
| CALCULARDSR | VARCHAR2(1) | Calcular Descanso Semanal Remunerado nas rotinas 1248, 1249 e 1266 | OPERACIONAL | — |
| TIPOCONTAPAGAMENTO | NUMBER(1,0) | Identifica qual conta será utilziada para pgamento "1 - Conta Corrente" e "2 - Conta Poupança" | OPERACIONAL | — |
| PERMITEPRODSEMDISTRIBUICAO | VARCHAR2(1) | Definine se será permitida a venda de produtos que não possuam distribuição vinculada para o RCA | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| CODUSURPG | VARCHAR2(6) | Código P&G | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Representantes/Vendedores ativos:** filtre `U.DTEXCLUSAO IS NULL AND U.BLOQUEIO = 'N'`.
- **Relacionamento com praça principal:** `LEFT JOIN PCPRACA R ON R.CODPRACA = U.CODPRACAPRINCIPAL`.
- **Vínculo com vendas e títulos:** `CODUSUR` referencia pedidos (`PCPEDC.CODUSUR`), notas (`PCNFSAID.CODUSUR`), devoluções (`PCNFENT.CODUSURDEVOL`) e contas a receber (`PCPREST.CODUSUR`).

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
