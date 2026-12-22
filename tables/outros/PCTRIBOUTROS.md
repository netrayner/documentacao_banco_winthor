# 📊 Tabela: PCTRIBOUTROS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIALNF | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| UFDESTINO | VARCHAR2(2) | UF | CHAVE PRIMÁRIA (PK) | — |
| ALIQICMOUTRASDESP | NUMBER(4,2) | Aliquota de outras despesas (saída) | OPERACIONAL | — |
| CODFISCALOUTRASDESP | NUMBER(4,0) | CFOP de outras despesas (saída) | OPERACIONAL | — |
| PERCICMFRETE | NUMBER(4,2) | Aliquota de frete (saída) | OPERACIONAL | — |
| CODFISCALFRETE | NUMBER(6,0) | CFOP de frete (saída) | OPERACIONAL | — |
| ALIQICMOUTRASDESPPF | NUMBER(4,2) | Aliquota de outras despesas pessoa física (saída) | OPERACIONAL | — |
| CODFISCALOUTRASDESPPF | NUMBER(4,0) | CFOP de outras despesas pessoa física (saída) | OPERACIONAL | — |
| CODFISCALDEVOUTRASDESP | NUMBER(8,0) | CFOP de devolução de outras despesas (saída) | OPERACIONAL | — |
| CODFISCALDEVOUTRASDESPPF | NUMBER(8,0) | CFOP de devolução de outras despesas pessoa física (saída) | OPERACIONAL | — |
| PERCICMFRETEPF | NUMBER(4,2) | Aliquota de frete pessoa física (saída) | OPERACIONAL | — |
| PERBASEREDOUTRASDESP | NUMBER(8,4) | % de redução de base de ICMS despesa acessória | OPERACIONAL | — |
| CODFISCALOUTRASDESPENT | NUMBER(4,0) | Indicar a CFOP a ser utilizado para tributação do valor de outras despesas informado na entrada de mercadoria. | OPERACIONAL | — |
| ALIQICMOUTRASDESPENT | NUMBER(4,2) | Indicar a alíquota a ser utilizado para tributação do valor de outras despesas informado na entrada de mercadoria. | OPERACIONAL | — |
| CODFISCALFRETEENT | NUMBER(4,0) | Indicar CFOP a ser utilizado para tributação do valor de frete CIF informado na entrada de mercadoria | OPERACIONAL | — |
| ALIQICMFRETEENT | NUMBER(4,2) | Indicar a alíquota a ser utilizado para tributação do valor do valor de frete CIF informado na entrada de mercadoria. | OPERACIONAL | — |
| CODFISCALFRETEPF | NUMBER(6,0) | Indica o CFOP frete PF. | OPERACIONAL | — |
| CODFISCALFRETERNTFUT | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| ALIQICMFRETEENTFUT | NUMBER(4,2) | Aliquota ICMS Frete Entrega Futura. | OPERACIONAL | — |
| ALIQICMFRETEPFENTFUT | NUMBER(4,2) | Aliquota ICMS Frete Pessao Física Entrega Futura. | OPERACIONAL | — |
| CODFISCALFRETEDEVCLI | NUMBER(4,0) | CFOP Frete Devolução de Cliente. | OPERACIONAL | — |
| ALIQICMFRETEDEVCLI | NUMBER(4,2) | Aliquota ICMS Frete Devolução de Cliente. | OPERACIONAL | — |
| CODFISCALFRETEDEVFORNEC | NUMBER(4,0) | CFOP Frete Devolução de Fornecedor. | OPERACIONAL | — |
| ALIQICMFRETEDEVFORNEC | NUMBER(4,2) | Aliquota ICMS Frete Devolução de Fornecedor. | OPERACIONAL | — |
| CODFISCALFRETEENTFUTPF | NUMBER(4,0) | Indica o CFOP frete entrega futura PF. | OPERACIONAL | — |
| CODFISCALFRETEENTFUT | NUMBER(4,0) | CFOP Frete Entrega Futura. | OPERACIONAL | — |
| PERBASEREDOUTRASDESPPF | NUMBER(8,4) | Percentual de redução da base de ICMS de outras despt. para PF. | OPERACIONAL | — |
| PERCISS | NUMBER(4,2) | Percentual de ISS saída. | OPERACIONAL | — |
| PERCPIS | NUMBER(4,2) | Percentual de Pis. | OPERACIONAL | — |
| PERCCOFINS | NUMBER(4,2) | Percentual de cofins. | OPERACIONAL | — |
| CSTPISCOFINS | NUMBER(3,0) | Código de ST do Pis/Cofins. | OPERACIONAL | — |
| SITTRIBUT | VARCHAR2(3) | Código da situação tributária para as operações de saida de frete (conhecimento de transporte) | OPERACIONAL | — |
| CODFISCALSAIDASERV | NUMBER(4,0) | Indica o CFOP a ser utilizado para saída da nota fiscal de serviço (frete) | OPERACIONAL | — |
| CODFISCALSAIDASERVPF | NUMBER(4,0) | Indica o CFOP a ser utilizado para saída da nota fiscal de serviço (frete) para pessoa física | OPERACIONAL | — |
| CODFISCALENTSERV | NUMBER(4,0) | Indica o CFOP a ser utilizado para entrada da nota fiscal de serviço (frete) | OPERACIONAL | — |
| CODFISCALENTSERVPF | NUMBER(4,0) | Indica o CFOP a ser utilizado para entrada da nota fiscal de serviço (frete) para pessoa física | OPERACIONAL | — |
| ZERARICMSCONTRIBUINTE | VARCHAR2(1) | Zerar o ICMS para o cliente de outro estado que, contribuinte com inscrição estadual | OPERACIONAL | — |
| PERREDUCBASEICMSFRETE | NUMBER(8,2) | Percentual de reducao da base de icms de frete | OPERACIONAL | — |
| CODSITTRIBUT | VARCHAR2(3) | Código da situação tributaria | OPERACIONAL | — |
| PERCSERVPREST | NUMBER(4,2) | Perc. Repres. Incidentes form. Vlr serv. Prest. | OPERACIONAL | — |
| ALIQICMSPARTILHA | NUMBER(4,2) | ALICOTA DE ICMS DE PARTILHA | OPERACIONAL | — |
| PERCREDBASEICMSPARTILHA | NUMBER(4,2) | Percentual de redução de ICMS de partilha | OPERACIONAL | — |
| PERACRESCIMOFUNCEP | NUMBER(5,2) | PERCENTUAL DE FUNDO ESTADUAL DE AUXILIO À POBREZA | OPERACIONAL | — |
| SITTRIBUTENT | VARCHAR2(3) | Indica o codigo do CST para conhecimento de frente de entrada | OPERACIONAL | — |
| CODSITTRIBUTENT | VARCHAR2(3) | Indica o codigo do CST para conhecimento de frente de entrada com redução da base de calculo | OPERACIONAL | — |
| CODFISCALFRETEAUTONEST | NUMBER(4,0) | Indica o código de CFOP estadual utilizado no processo de frete autônomo estadual | OPERACIONAL | — |
| CODFISCALFRETEAUTONINT | NUMBER(4,0) | Indica o código de CFOP estadual utilizado no processo de frete autônomo interestadual | OPERACIONAL | — |
| PERBASEREDFRETEAUTON | NUMBER(8,4) | indica o percentual de redução da base no processo de frete autônomo | OPERACIONAL | — |
| ALIQICMSFRETEAUTON | NUMBER(4,2) | Indica a aliquota de retenção de ICMS no processo de frete autônomo | OPERACIONAL | — |
| CODFISCALSAIDADEVTRANSFFISICA | NUMBER(4,0) | Indica o codigo fiscal pessoa Fisica que será utilizado no conhecimento de frete gerado pela rotina 1423. | OPERACIONAL | — |
| CODFISCALSAIDADEVTRANSF | NUMBER(4,0) | Indica o codigo fiscal pessoa Juridica que será utilizado no conhecimento de frete gerado pela rotina 1423 . | OPERACIONAL | — |
| SITTRIBUTISENTOICMS | VARCHAR2(3) | Código situação tributária para operações de saída de frete com isenção de ICMS | OPERACIONAL | — |
| SITTRIBUTENTISENTOICMS | VARCHAR2(3) | Código situação tributária para operações de entrada de frete com isenção de ICMS | OPERACIONAL | — |
| CODFISCALTRANSPFORAUF | NUMBER(4,0) | INDICA O CÓDIGO DE CFOP TRANSPORTE FORA UF PESSOA FÍSICA | OPERACIONAL | — |
| CODFISCALTRANSPDENTROUF | NUMBER(4,0) | INDICA O CÓDIGO DE CFOP TRANSPORTE DENTRO UF PESSOA FÍSICA | OPERACIONAL | — |
| CODFISCALTRANSPFORAUF_PJ | NUMBER(4,0) | INDICA O CÓDIGO DE CFOP TRANSPORTE FORA UF PESSO JURIDICA | OPERACIONAL | — |
| CODFISCALTRANSPDENTROUF_PJ | NUMBER(4,0) | INDICA O CÓDIGO DE CFOP TRANSPORTE DENTRO UF PESSOA JURIDICA | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
