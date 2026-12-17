# 📊 Tabela: PCFORMULA1031

> **Descrição (Oracle):** Tabela que contém as fórmulas dos relatórios da rotina 1031.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORMULA | NUMBER(4,0) | Código da fórmula | CHAVE PRIMÁRIA (PK) | — |
| UF | VARCHAR2(2) | UF da fórmula (padrão RN) | OPERACIONAL | — |
| TIPOFORMULA | VARCHAR2(1) | Tipo da fórmula (A - aquisições / S - saídas) | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Situação da fórmula (A - ativo / I - inativo) | OPERACIONAL | — |
| DESCFORMULA | VARCHAR2(100) | Descrição da fórmula | OPERACIONAL | — |
| PERCAPURACAO | NUMBER(12,4) | Percentual de apuração | OPERACIONAL | — |
| FAIXAALIQUOTA | NUMBER(1,0) | Faixa da aliquota do ICMS (0 - entre / 1 - menor que / 2 - menor ou igual a / 3 - maior que / 4 - maior ou igual a) | OPERACIONAL | — |
| PERCMINICMS | NUMBER(12,4) | Percentual mínimo de ICMS | OPERACIONAL | — |
| PERCMAXICMS | NUMBER(12,4) | Percentual máximo de ICMS | OPERACIONAL | — |
| CESTABASICALEG | VARCHAR2(1) | Valida cesta básica legislação | OPERACIONAL | — |
| DECRETOESPECIFICO | VARCHAR2(1) | Detentor de decreto especifico | OPERACIONAL | — |
| TIPOAQUISICAOSAIDA | VARCHAR2(1) | Tipo de aquisição / saída (I - interna / E - externa) | OPERACIONAL | — |
| TIPOFORNEC | VARCHAR2(20) | Tipo do fornecedor (somente aquisições). | OPERACIONAL | — |
| TIPOCLIENTE | VARCHAR2(1) | Tipo do cliente (somente saídas) | OPERACIONAL | — |
| TIPOVALIDANCM | VARCHAR2(1) | Tipo de validação do NCM (I - valida / N - exclui) | OPERACIONAL | — |
| LISTANCM | VARCHAR2(1000) | Lista / faixa de NCM | OPERACIONAL | — |
| TIPOVALIDACFOP | VARCHAR2(1) | Tipo de validação do CFOP (I - valida / N - exclui) | OPERACIONAL | — |
| LISTACFOP | VARCHAR2(1000) | Lista / faixa de CFOP | OPERACIONAL | — |
| TIPOVALIDACEST | VARCHAR2(1) | Tipo de validação do CEST (I - valida / N - exclui) | OPERACIONAL | — |
| LISTACEST | VARCHAR2(1000) | Lista / faixa de CEST | OPERACIONAL | — |
| FORMULAFORAUF | VARCHAR2(1) | Fórmula aceita validação para aquisição / saída fora do estado | OPERACIONAL | — |
| CODFUNCCADASTRO | NUMBER(8,0) | Matricula de quem cadastrou a fórmula | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro da fórmula | OPERACIONAL | — |
| CODFUNCULTALTER | NUMBER(8,0) | Matricula de quem realizou a última alteração na fórmula | OPERACIONAL | — |
| DTULTALTER | DATE | Data da última alteração na fórmula | OPERACIONAL | — |
| CODFUNCINATIVO | NUMBER(8,0) | Matricula de quem inativou a fórmula | OPERACIONAL | — |
| DTINATIVO | DATE | Data de inativação da fórmula | OPERACIONAL | — |
| ORGAOPUBLICO | VARCHAR2(1) | Valida órgão público (municipal, estadual e federal) | OPERACIONAL | — |
| PERCFUNDO | NUMBER(12,4) | Percentual de fundos | OPERACIONAL | — |
| CLIENTECPF | VARCHAR2(1) | Valida somente cliente com CPF | OPERACIONAL | — |
| CLIENTECONTRIBUINTE | VARCHAR2(1) | Valida somente cliente contribuinte | OPERACIONAL | — |
| CUPOMFISCAL | VARCHAR2(1) | Permitir vendas de cupom fiscal | OPERACIONAL | — |
| ENTRADATRANSF | VARCHAR2(1) | Permitir entradas de transferência | OPERACIONAL | — |
| PERCICMSEFETIVO | NUMBER(12,4) | Percentual do ICMS efetivo | OPERACIONAL | — |
| TIPOAJUSTE1097 | VARCHAR2(50) | Tipo de ajuste dos registros C197/D197, na opção "Ajustes Doc. Fiscais", da rotina 1097 | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial que a fórmula foi cadastrada | OPERACIONAL | — |
| TIPOCALCULO | VARCHAR2(2) | Tipo de Cálculo (CP - Crédito Presumido / RE - Recolhimento Efetivo) | OPERACIONAL | — |
| DEDUZDEVCLISAIDASTRIB | VARCHAR2(1) | Deduzir entrada de devoluções das saídas tributadas | OPERACIONAL | — |
| USABASECREDPRESVLFUNDO | VARCHAR2(1) | Usa valor Crédito Presumido no calculo da base de calculo do Vlr.Fundo | OPERACIONAL | — |
| CONSVALOROPERACAO | VARCHAR2(1) | Considerar valor da operação | OPERACIONAL | — |
| DESCONSCFOP | VARCHAR2(1) | Desconsiderar CFOP | OPERACIONAL | — |
| DESCONSNCM | VARCHAR2(1) | Desconsiderar NCM | OPERACIONAL | — |
| DESCONSCEST | VARCHAR2(1) | Desconsiderar código CEST | OPERACIONAL | — |
| MAIORVLICMSOUCREDPRES | VARCHAR2(1) | Comparar o valor do ICMS com o valor do Crédito Presumido | OPERACIONAL | — |
| DESCONSNFCOMPLEMENTAR | VARCHAR2(1) | Desconsiderar NF Complementar | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
