# 📊 Tabela: PCREGIAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMREGIAO | NUMBER(4,0) | Nº da região | CHAVE PRIMÁRIA (PK) | — |
| REGIAO | VARCHAR2(40) | Descrição ¿ Região | OPERACIONAL | — |
| PERFRETE | NUMBER(8,4) | % de frete | OPERACIONAL | — |
| UF | VARCHAR2(2) | UF | OPERACIONAL | — |
| VLFRETEKG | NUMBER(10,4) | Valor do frete/Kg ¿ %Frete Kg = Frete cadastrado em valor na rotina 519.A rotina 201 faz o seguinte cálculo:((Vl. FreteKg x Peso Bruto do produto)/Custo Real) x 100.Esse % será agregado ao PtabelaF, ao precificar pela Margem Futura ou utilizado a Sug. o Preço de Venda(SPV) | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial | OPERACIONAL | — |
| SEGMENTO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERFRETETERCEIROS | NUMBER(8,4) | % de frete de terceiros | OPERACIONAL | — |
| PERFRETEESPECIAL | NUMBER(8,4) | % de frete especial | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Situação ¿ Indica se a região está ativa ou inativa | OPERACIONAL | — |
| TAREPF | VARCHAR2(1) | TARE para pessoa física | OPERACIONAL | — |
| REGIAOZFM | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERFRETECONHEC | NUMBER(8,4) | % frete conhecimento | OPERACIONAL | — |
| VLMINFATBK | NUMBER(14,6) | Sem descrição | OPERACIONAL | — |
| VLMINFATCH | NUMBER(14,6) | Sem descrição | OPERACIONAL | — |
| EXPORTAFV | NUMBER(1,0) | Sem descrição | OPERACIONAL | — |
| NUMTABELA | VARCHAR2(20) | Sem descrição | OPERACIONAL | — |
| CODESTABELECIMENTO | VARCHAR2(3) | Sem descrição | OPERACIONAL | — |
| ATUALIZAF11 | VARCHAR2(1) | Atualiza preço função F11 ¿ Define se a região receberá os dados da replicação (função F11), utilizado na rotina 201. | OPERACIONAL | — |
| OBS | VARCHAR2(60) | Campo para informar observações importantes sobre a Região. | OPERACIONAL | — |
| VLFRETEKGPADRAO | NUMBER(10,4) | Valor de Frete Kg por Região, que será gravado na Tabela de Preço (PCTABPR.VLACRESFRETEKG). | OPERACIONAL | — |
| VLFRETEKGVENDA | NUMBER(10,4) | Valor de Venda Kg por Região. | OPERACIONAL | — |
| VLMINVENDA | NUMBER(18,6) | Valor mínimo de venda para cálculo da taxa de entrega | OPERACIONAL | — |
| VLTXENT | NUMBER(18,6) | Valor da taxa de entrega | OPERACIONAL | — |
| CODREPRESENTANTE | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| SYNCFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| USAECOMMERCE | VARCHAR2(1) | Define se os preços da região serão exportados para o E-Commerce. | OPERACIONAL | — |
| DTALTERC5 | TIMESTAMP(6) | Data de alteração | OPERACIONAL | — |
| DTALTERACAO | TIMESTAMP(6) | Data e hora de alteração preenchido caso algum registro seja alterado ou excluído na tabela | OPERACIONAL | — |
| DTCRIACAO | TIMESTAMP(6) | Data e hora de criação de registro na tabela. | OPERACIONAL | — |
| TIPOEMPRESA | VARCHAR2(4) | Indica o tipo da empresa. | OPERACIONAL | — |
| ORGAOPUB | VARCHAR2(1) | Tipo de Órgão Público | OPERACIONAL | — |
| CONTRIBUINTE | VARCHAR2(1) | Contribuinte | OPERACIONAL | — |
| CONSUMIDORFINAL | VARCHAR2(1) | Consumidor Final | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
