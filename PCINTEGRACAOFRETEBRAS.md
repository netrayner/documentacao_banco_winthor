# 📊 Tabela: PCINTEGRACAOFRETEBRAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido | OPERACIONAL | — |
| NUMCAR | NUMBER(10,0) | Número do carregamento | OPERACIONAL | — |
| IDFRETEBRAS | VARCHAR2(30) | Identicador do frete retornado pela Fretebras | OPERACIONAL | — |
| FILIAL | VARCHAR2(2) | Filial do carregamento/pedido | OPERACIONAL | — |
| SITUACAO | VARCHAR2(30) | Status do anúncio do frete | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação  do anúncio do frete | OPERACIONAL | — |
| DTVENCIMENTO | DATE | Data do vencimento  do anúncio do frete | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data da exclusão do anúncio do frete | OPERACIONAL | — |
| IDUSUARIO | NUMBER(10,0) | Identicador do usuário do WTA | OPERACIONAL | — |
| IDMOTORISTA | NUMBER(10,0) | Identificador do motorista concretizado | OPERACIONAL | — |
| IDVEICULO | NUMBER(12,0) | Idenficador do veículo concretizado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
