# 📊 Tabela: PCCSTTRIBUTACAOIBSCBS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSITUACAOTRIBUTARIA | VARCHAR2(3) | Código do situação tributária | CHAVE PRIMÁRIA (PK) | — |
| DESSITUACAOTRIBUTARIA | VARCHAR2(100) | Descrição da situação Tributária | OPERACIONAL | — |
| TRIBUTACAOREGULAR | VARCHAR2(3) | Tributação Regular | OPERACIONAL | — |
| REDUCAOBCCST | VARCHAR2(3) | Redução de BC CST | OPERACIONAL | — |
| REDUCAODEALIQUOTA | VARCHAR2(3) | Redução de Alíquota | OPERACIONAL | — |
| TRANSFERENCIADECREDITO | VARCHAR2(3) | Transferência de Crédito | OPERACIONAL | — |
| DIFERIMENTO | VARCHAR2(3) | Diferimento | OPERACIONAL | — |
| MONOFASICA | VARCHAR2(3) | Monofásica | OPERACIONAL | — |
| CREDITOPRESUMIDOIBSZFM | VARCHAR2(3) | Crédito Presumido IBS Zona Franca de Manaus | OPERACIONAL | — |
| AJUSTEDECOMPETENCIA | VARCHAR2(3) | Ajuste de Competência | OPERACIONAL | — |
| CODCLASSIFICACAOTRIBUTARIA | VARCHAR2(6) | Código da Classificação Tributaria | CHAVE PRIMÁRIA (PK) | — |
| DESCLASSIFICACAOTRIBUTARIA | VARCHAR2(1500) | Descrição do Código da Classificação Tributaria | OPERACIONAL | — |
| PERCENTUALREDUCAOIBS | NUMBER(7,4) | Percentual Redução IBS | OPERACIONAL | — |
| PERCENTUALREDUCAOCBS | NUMBER(7,4) | Percentual Redução CBS | OPERACIONAL | — |
| REDUCAOBC | VARCHAR2(3) | Redução BC | OPERACIONAL | — |
| CREDITOPRESUMIDO | VARCHAR2(3) | Credito Presumido | OPERACIONAL | — |
| ESTORNODECREDITO | VARCHAR2(3) | Estorno de Credito | OPERACIONAL | — |
| TIPODEALIQUOTA | VARCHAR2(25) | Tipo de Alíquota | OPERACIONAL | — |
| NFE | VARCHAR2(3) | Nota fiscal eletrônica | OPERACIONAL | — |
| NFCE | VARCHAR2(3) | NF Cupom eletrônico | OPERACIONAL | — |
| CTE | VARCHAR2(3) | CT eletrônico | OPERACIONAL | — |
| CTEOS | VARCHAR2(3) | CTe Ordem Serviço | OPERACIONAL | — |
| BPE | VARCHAR2(3) | Documento BPe | OPERACIONAL | — |
| NF3E | VARCHAR2(3) | Documento NF3e | OPERACIONAL | — |
| NFCOM | VARCHAR2(3) | Documento NFCom | OPERACIONAL | — |
| NFSE | VARCHAR2(3) | Documento NFSE | OPERACIONAL | — |
| BPETM | VARCHAR2(3) | Documento BPeTM | OPERACIONAL | — |
| BPETA | VARCHAR2(3) | Documento BPeTA | OPERACIONAL | — |
| NFAG | VARCHAR2(3) | Documento NFAg | OPERACIONAL | — |
| NFSVIA | VARCHAR2(3) | Documento NFSVIA | OPERACIONAL | — |
| NFABI | VARCHAR2(3) | Documento NFABI | OPERACIONAL | — |
| NFGAS | VARCHAR2(3) | Documento NFGas | OPERACIONAL | — |
| DERE | VARCHAR2(3) | Documento DERE | OPERACIONAL | — |
| NUMERODOANEXO | VARCHAR2(5) | Numero do Anexo | OPERACIONAL | — |
| URLDALEGISLACAO | VARCHAR2(100) | Url da Legislação | OPERACIONAL | — |
| UF | VARCHAR2(2) | Unidade Federada | CHAVE PRIMÁRIA (PK) | — |
| TRIBUTACAOGIBSCBS | VARCHAR2(3) | Gera grupo IBS CBS | OPERACIONAL | — |
| TRIBMONONORMAL | VARCHAR2(3) | Tributação Monofásica Normal | OPERACIONAL | — |
| TRIBMONORETEN | VARCHAR2(3) | Tributação Monofásica sujeita a retenção | OPERACIONAL | — |
| TRIBMONORETANT | VARCHAR2(3) | Tributação Monofásica retida anteriormente | OPERACIONAL | — |
| TRIBMONODIF | VARCHAR2(3) | Tributação Monofásica de Combustível com diferimento | OPERACIONAL | — |
| EXIGETRIBUTACAO | VARCHAR2(3) | Sim Exige Tributação | OPERACIONAL | — |
| DIR | VARCHAR2(3) | Documento DIR | OPERACIONAL | — |
| DUIMP | VARCHAR2(3) | Documento DUIMP | OPERACIONAL | — |
| TIPORECEITABRUTASIMPLESNACIONA | VARCHAR2(300) | Tipo de Receita Bruta do Simples Nacional | OPERACIONAL | — |
| REGIMECONTRIBUICAOSOCIALBENSSE | VARCHAR2(2000) | Regime de Contribuição Social sobre Bens e Serviços | OPERACIONAL | — |
| IMPOSTOSOBREBENSSERVICOS | VARCHAR2(2000) | Imposto sobre Bens e Serviços | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
