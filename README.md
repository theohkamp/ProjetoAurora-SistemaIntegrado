# Colônia Aurora Siger

Parte 3 do projeto: FIAP - Aurora Siger, em Python para monitoramento energético, ambiental e operacional da Colônia Aurora Siger em Marte.

O projeto foi desenvolvido com arquitetura MVC simples. Ele foi feito em python e usa listas, dicionários, funções, classes simples, condicionais, laços de repetição, vetores, matrizes e uma regressão linear inicial.

## Objetivo do projeto

O objetivo é simular um sistema de tomada de decisão para uma base em Marte, controlando:

- geração de energia solar;
- geração de energia eólica;
- baterias;
- consumo energético;
- sensores;
- equipamentos;
- temperatura interna;
- temperatura externa;
- pressão;
- velocidade do vento;
- segurança operacional;
- priorização dos módulos;
- alertas automáticos;
- decisões de economia de energia.

## Descrição da colônia

A Colônia Aurora Siger depende de energia renovável para manter seus sistemas básicos funcionando. A geração solar é a fonte principal, com aproximadamente 80 kWh em condições moderadas. A geração eólica é menor devido à baixa densidade da atmosfera marciana, produzindo cerca de 5 kWh com ventos de 15 km/h, mas podendo chegar a 30 kWh em tempestades.

Para proteger as turbinas, as pás são travadas automaticamente quando os ventos passam de 160 km/h.

## Arquitetura MVC

A estrutura do projeto é:

```text
raiz/
|
├── main.py
├── model/
│   ├── colonia.py
│   ├── modulo.py
│   └── energia.py
├── controller/
│   └── controller.py
├── view/
│   └── view.py
└── README.md
```

### Model

Guarda os dados e as regras básicas de cálculo:

- `energia.py`: energia solar, eólica, bateria, consumo e regressão linear simples.
- `modulo.py`: representação dos módulos da colônia.
- `colonia.py`: estado geral da colônia, sensores, equipamentos, módulos e histórico.

### Controller

O arquivo `controller.py` aplica as regras de decisão:

- verifica sensores e equipamentos;
- analisa temperatura, pressão e vento;
- calcula o balanço energético;
- ativa modo economia;
- decide quais módulos podem ser desligados.

### View

O arquivo `view.py` contém a interface de terminal:

- menus;
- leitura de dados;
- relatórios;
- simulações;
- exibição de alertas.

## Funcionalidades

1. Monitoramento energético:
   - energia solar;
   - energia eólica;
   - bateria;
   - energia disponível;
   - consumo total.

2. Monitoramento ambiental:
   - temperatura interna;
   - temperatura externa;
   - pressão;
   - velocidade do vento.

3. Segurança operacional:
   - estado dos equipamentos;
   - integridade dos sensores;
   - alertas automáticos;
   - travamento das turbinas eólicas.

4. Decisão automática:
   - análise do saldo energético;
   - ativação do modo economia;
   - sugestão de armazenamento quando existe energia excedente;
   - priorização de módulos;
   - bloqueio de automações críticas quando sensores falham.

5. Simulações:
   - cenário normal;
   - baixa energia;
   - falha de equipamento e sensor;
   - anomalia ambiental;
   - vento extremo.

## Regras de decisão

As regras implementadas são:

- se `equipamento == 0`, gerar alerta de manutenção imediata;
- se `sensor != 1`, bloquear automações críticas;
- se a temperatura interna estiver fora de `18°C` a `24°C`, gerar alerta térmico;
- se a temperatura externa estiver fora de `-70°C` a `-20°C`, gerar alerta estrutural;
- se a pressão estiver abaixo de `350 kPa` ou acima de `400 kPa`, gerar alerta de instabilidade;
- se o vento passar de `160 km/h`, travar as turbinas automaticamente;
- se a energia disponível for menor que o consumo, ativar modo economia;
- se a energia disponível for maior que o consumo, sugerir armazenamento do excedente;
- sistemas essenciais nunca são desligados automaticamente;
- em baixa energia, desligar primeiro os módulos de menor prioridade.

## Módulos da colônia

| Módulo | Prioridade | Essencial |
| --- | ---: | --- |
| Habitação | 1 | Sim |
| Alimentação | 2 | Sim |
| Suporte Médico | 3 | Sim |
| Centro Logístico | 4 | Não |
| Laboratório | 5 | Não |

## Regressão linear simples

O sistema usa uma regressão linear simples para estimar a energia eólica a partir da velocidade do vento.

Pontos usados:

```text
0 km/h   -> 0 kWh
15 km/h  -> 5 kWh
50 km/h  -> 14 kWh
100 km/h -> 30 kWh
```

A previsão é limitada a 30 kWh, conforme o comportamento esperado em tempestades. Acima de 160 km/h, a turbina é travada e a produção eólica fica em 0 kWh.

## Como executar

No terminal, dentro da pasta raiz do projeto, execute:

```bash
python main.py
```

## Exemplo de uso

Ao iniciar o sistema, o menu principal será exibido:

```text
SISTEMA DE MONITORAMENTO - COLÔNIA AURORA SIGER
1 - Exibir relatório operacional
2 - Atualizar dados ambientais
3 - Atualizar energia solar e bateria
4 - Atualizar estado dos equipamentos
5 - Atualizar integridade dos sensores
6 - Simular cenários
7 - Religar todos os módulos
0 - Sair
```

Exemplo de baixa energia:

```text
MODO ECONOMIA: energia disponível menor que o consumo.
ECONOMIA: módulo Laboratório desligado por baixa energia.
ECONOMIA: módulo Centro Logístico desligado por baixa energia.
```

Exemplo de energia excedente:

```text
SUGESTÃO: armazenar 50.0 kWh de energia excedente nas baterias.
```

Exemplo de vento extremo:

```text
SEGURANÇA EÓLICA: pás travadas por vento acima de 160 km/h.
```

Exemplo de falha de sensores:

```text
AUTOMAÇÃO BLOQUEADA: Sensor Pressao sem integridade.
DECISÃO LIMITADA: sensores com falha impedem automações críticas.
```

## Observações acadêmicas

Este projeto evita intencionalmente arquiteturas avançadas. Não usa banco de dados, APIs, frameworks, serviços externos, repositórios ou camadas enterprise. A proposta é demonstrar raciocínio lógico, organização de código e aplicação dos conceitos estudados nos capítulos do trabalho.
