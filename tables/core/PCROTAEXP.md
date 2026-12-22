# 📊 Tabela: PCROTAEXP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTA | NUMBER(4,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Descrição | OPERACIONAL | — |
| PERCOMMOT | NUMBER(6,3) | Descricao coluna PERCOMMOT | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | Situação | OPERACIONAL | — |
| VLCOMVEICLEVE | NUMBER(10,2) | Vlcomveicleve | OPERACIONAL | — |
| VLCOMVEICMEDIO | NUMBER(10,2) | Vlcomveicmedio | OPERACIONAL | — |
| VLCOMVEICPESADO | NUMBER(10,2) | Vlcomveicpesado | OPERACIONAL | — |
| VLKMADICIONAL | NUMBER(10,2) | Km máxima adicional | OPERACIONAL | — |
| KMROTA | NUMBER(10,2) | Km | OPERACIONAL | — |
| KMEXCLUIDO | NUMBER(10,2) | Kmexcluido | OPERACIONAL | — |
| VLMINCARREG | NUMBER(10,2) | Valor mínimo de carregamento | OPERACIONAL | — |
| DTSITUACAO | DATE | Dtsituacao | OPERACIONAL | — |
| VLFRETETON | NUMBER(10,4) | Valor frete por tonelada | OPERACIONAL | — |
| VLFRETEENTREGA | NUMBER(10,4) | Valor frete por entrega | OPERACIONAL | — |
| PERCOMMOT2 | NUMBER(6,3) | Descricao coluna PERCOMMOT2 | OPERACIONAL | — |
| PERCOMMOT3 | NUMBER(6,3) | Descricao coluna PERCOMMOT3 | OPERACIONAL | — |
| DIASEG | VARCHAR2(1) | Descricao coluna DIASEG | OPERACIONAL | — |
| DIATER | VARCHAR2(1) | Descricao coluna DIATER | OPERACIONAL | — |
| DIAQUA | VARCHAR2(1) | Descricao coluna DIAQUA | OPERACIONAL | — |
| DIAQUI | VARCHAR2(1) | Descricao coluna DIAQUI | OPERACIONAL | — |
| DIASEX | VARCHAR2(1) | Descricao coluna DIASEX | OPERACIONAL | — |
| DIASAB | VARCHAR2(1) | Descricao coluna DIASAB | OPERACIONAL | — |
| DIADOM | VARCHAR2(1) | Descricao coluna DIADOM | OPERACIONAL | — |
| PRAZOPREVENT | NUMBER(5,1) | Prazo estipulado | OPERACIONAL | — |
| QTENTREGA | NUMBER(4,0) | Quantidade por entrega | OPERACIONAL | — |
| PERFRETEVALOR | NUMBER(5,2) | % Frete / Valor | OPERACIONAL | — |
| ALIQICMSFRETE | NUMBER(8,4) | Alíquota de ICMS por frete | OPERACIONAL | — |
| TIPOCOMISSAO | VARCHAR2(1) | Tipo de comissão | OPERACIONAL | — |
| VALORCOMMOT | NUMBER(10,2) | Valor da comissão | OPERACIONAL | — |
| SEQENTREGA | NUMBER(4,0) | Sequência de entrega | OPERACIONAL | — |
| VLDIARIA | NUMBER(10,4) | Valor da diária | OPERACIONAL | — |
| NUMDIARIA | NUMBER(5,1) | Descricao coluna NUMDIARIA | OPERACIONAL | — |
| RASTREADA | VARCHAR2(1) | Indica se a rota possui rastreamento, caso a carga possua pelo menos uma rota rastreada, será exibida mensagem de alerta caso o veículo selecionado não seja rastreado. | OPERACIONAL | — |
| CODROTAPRINCIPAL | NUMBER(4,0) | Indica o código da rotina principal. | OPERACIONAL | — |
| UTILIZAVLDESCARGAFIXO | VARCHAR2(1) | Define se utiliza valor fixo da descarga. | OPERACIONAL | — |
| VLDESCARGAFIXO | NUMBER(18,6) | Define so valor fixo para descarga. | OPERACIONAL | — |
| PERCDIARIA | NUMBER(5,2) | Indica o percentual comissão diária. | OPERACIONAL | — |
| TIPODIARIA | VARCHAR2(1) | Indica o tipo de comissão diária (P)percentual (V)valor. | OPERACIONAL | — |
| VLAJUDA | NUMBER(6,2) | Campo referente ao valor de ajuda de custo com motorista. | OPERACIONAL | — |
| PERCAJUDA | NUMBER(5,2) | Percentual de ajuda de custo. | OPERACIONAL | — |
| PERCMINCARREG | NUMBER(10,2) | Variação do valor minimo de carga | OPERACIONAL | — |
| DIASENTREGA | NUMBER(5,1) | Dias de entrega | OPERACIONAL | — |
| PROXNUMNFETV14 | NUMBER(9,0) | Próximo número de NF-e | OPERACIONAL | — |
| SERIENFETV14 | NUMBER(3,0) | Série NFe | OPERACIONAL | — |
| PROXNUMNFESCANTV14 | NUMBER(9,0) | Próximo número de NF-e | OPERACIONAL | — |
| SERIENFESCANTV14 | NUMBER(3,0) | Série NFe | OPERACIONAL | — |
| CODESTEIRA | NUMBER(6,0) | Relação com código tabela pcesteirawms | OPERACIONAL | — |
| IDSOFITVIEW | VARCHAR2(10) | Indica o código da rota na SofitView | OPERACIONAL | — |
| DTULTALTERSOFITVIEW | TIMESTAMP(6) | Indica a data que a rota foi integrado com a SofitView | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DESP_CAFEMANHA | NUMBER(6,2) | Despesa com café da manhã | OPERACIONAL | — |
| DESP_ALMOCO | NUMBER(6,2) | Despesa com almoço | OPERACIONAL | — |
| DESP_JANTAR | NUMBER(6,2) | Despesa com jantar | OPERACIONAL | — |
| DESP_PERNOITE | NUMBER(6,2) | Despesa com pernoite | OPERACIONAL | — |
| DESP_EXTRA | NUMBER(6,2) | \tOutras despesas | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
