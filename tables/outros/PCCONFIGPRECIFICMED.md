# 📊 Tabela: PCCONFIGPRECIFICMED

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código | CHAVE PRIMÁRIA (PK) | — |
| APRESENTARDESC2DESCREPASSE | VARCHAR2(1) | Apresentar desconto repasse | OPERACIONAL | — |
| DTFINATUVLVENDAMESMED | DATE | Data final de ultima venda mês | OPERACIONAL | — |
| DTINIATUVLVENDAMESMED | VARCHAR2(1) | Data inicial de ultima venda mês | OPERACIONAL | — |
| IMPEDIRPRECOACIMAFABRICA | VARCHAR2(1) | IMPEDIRPRECOACIMAFABRICA | OPERACIONAL | — |
| LISTAPROMOCOESPRECOMEDIOVENDA | VARCHAR2(250) | Lista de promoções | OPERACIONAL | — |
| MARGEMPELABASERCA | VARCHAR2(1) | Margem | OPERACIONAL | — |
| MODOGRAVACAORASCUNHO | VARCHAR2(1) | Modo rascunho | OPERACIONAL | — |
| NUMCASASDECDESCONTO | NUMBER(6,0) | Numero de casas desconto | OPERACIONAL | — |
| OPCAOPADRAOTIPOPOLITICA | VARCHAR2(1) | Tipo politica | OPERACIONAL | — |
| OPCAOPRECOMINIMOVENDA | VARCHAR2(1) | Opção preço mínimo de vendas | OPERACIONAL | — |
| OPCAOSTCUSTOULTENT | VARCHAR2(1) | Opção de St custo da ultima entrada | OPERACIONAL | — |
| PERCFINALCORRENTABILIDADE | NUMBER(5,2) | Percentual final contabilidade | OPERACIONAL | — |
| PERCINICIALCORRENTABILIDADE | NUMBER(5,2) | Percentual inicial contabilidade | OPERACIONAL | — |
| PERCIRRF | NUMBER(5,2) | Percentual IRRF | OPERACIONAL | — |
| PRAZOMEDIO | NUMBER(3,0) | Prazo médio | OPERACIONAL | — |
| PRECOFABRICAINICIAL | VARCHAR2(1) | Preço fábrica inicial | OPERACIONAL | — |
| QTDEDIASVENCIMENTOPROXIMO | NUMBER(9,0) | Quantidade dias próximo vecto | OPERACIONAL | — |
| REGRATUALIZARPRECOPELAMARGEM | VARCHAR2(1) | Utiliza preço pela margem | OPERACIONAL | — |
| TIPOCOMISSAO | VARCHAR2(2) | Tipo de comissão | OPERACIONAL | — |
| TIPORENTABILIDADE | VARCHAR2(1) | Tipo de rentabilidade | OPERACIONAL | — |
| USARPROMOUNICAFAIXAQTDE | VARCHAR2(1) | Usar promoção única | OPERACIONAL | — |
| USARUTILIZAPRECOFABRICA | VARCHAR2(1) | Utiliza preço fábrica | OPERACIONAL | — |
| MANTERCOMISSAOPROMOCAO | VARCHAR2(1) | Define se irá Manter Comissões da Promoção | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
