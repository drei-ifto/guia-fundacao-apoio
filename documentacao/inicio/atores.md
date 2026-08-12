---
title: Quem faz o quê
secao: Antes de começar
resumo: O processo trava quando ninguém sabe de quem é a vez. Esta página fixa a responsabilidade de cada ator em cada etapa.
---

## Os cinco blocos de responsabilidade

O checklist deste guia é dividido em cinco blocos, e cada bloco tem um dono. Essa
divisão existe para que as pessoas trabalhem em paralelo, não em fila.

{% for b in site.data.documentos.blocos %}
### Bloco {{ b.id }} · {{ b.titulo }}

**Quem responde:** {{ b.quem }}

{{ b.resumo }}

São {{ b.itens | size }} documentos. [Ver a lista completa]({{ '/documentacao/referencia/checklist/' | relative_url }}#bloco-{{ b.id }}).
{% endfor %}

<div class="aviso aviso-ok">
<span class="rot">Trabalhe em paralelo</span>
<p>Os blocos A, B, C e D não são sequenciais entre si. O bloco D depende apenas de um
ofício à fundação de apoio, e é o que costuma demorar mais por depender de terceiro.
Dispare o ofício no primeiro dia, junto com o início do bloco A. Deixar o bloco D para
o fim é o principal motivo de atraso evitável neste processo.</p>
</div>

## Papéis definidos em norma

Alguns papéis não são escolha de gestão, e sim exigência normativa.

### Coordenador do projeto

Servidor do IFTO designado para promover a execução direta das atividades e o controle
técnico que atestem o cumprimento das etapas do plano de trabalho (Res. CONSUP/IFTO
nº 310/2024, art. 52). Compete a ele, entre outras obrigações do art. 53, ordenar as
despesas conforme o plano de trabalho, requerer alteração do plano e prorrogação em
tempo hábil, responder pela aplicação dos recursos, atestar notas fiscais e apresentar
relatório de atividades semestralmente ou quando solicitado.

### Fiscal do contrato

Servidor público ocupante de cargo efetivo ou em comissão, designado em instrumento
próprio e com qualificação para a função, existente de modo a garantir a segregação de
funções (art. 54). Cabe a ele acompanhar o cumprimento de metas e resultados
acadêmicos, assistir o coordenador quanto a falhas observadas, fiscalizar a composição
da equipe para evitar favorecimento de cônjuges e parentes até o terceiro grau,
fiscalizar a contratação suplementar de pessoal pela fundação de apoio e apresentar
relatório de análise técnica atestando a regular execução (art. 55).

<div class="aviso aviso-erro">
<span class="rot">Coordenador e fiscal não podem ser a mesma pessoa</span>
<p>A segregação de funções é o próprio motivo de existir a figura do fiscal. Designação
acumulada é apontamento certo em auditoria e compromete a validade da fiscalização.</p>
</div>

### Direção-Geral do campus

Autoridade que aprova o Estudo Preliminar e o Projeto Básico, autoriza a contratação
direta e designa coordenador e fiscal. É a unidade contratante quando o recurso foi
descentralizado ao campus.

### Diretoria de Relações Institucionais

Orienta a elaboração e a formalização dos instrumentos, apoia a modelagem da minuta e
acompanha a vigência até o encerramento, nos termos do Regimento Geral do IFTO,
art. 104, VI e VII.

### Procuradoria Federal junto ao IFTO

Analisa obrigatoriamente os instrumentos jurídicos, por força do art. 53, § 4º, da Lei
nº 14.133/2021, conforme determina o art. 7º da Resolução CONSUP/IFTO nº 310/2024.

### Conselho Superior

Ratifica os projetos aprovados nos órgãos colegiados, até a implementação do Conselho de
Ensino, Pesquisa e Extensão (art. 8º, § 1º).

## Quadro de responsabilidades

R indica quem executa, A indica quem aprova, C indica quem é consultado e I indica quem
é apenas informado.

<div class="tabela-rolavel" markdown="1">

| Etapa | Coordenador | Direção-Geral | Financeiro | Fundação | DREI | Reitoria e controles |
|---|---|---|---|---|---|---|
| 1. Origem do fomento | R | C | I | I | C | I |
| 2. Cadastro no SUAP | R | C | | | I | |
| 3. Abertura no SEI | R | A | C | I | C | |
| 4. Documentos | R | R e A | R | R | C | |
| 5. Controles | I | I | C | I | C | R e A |
| 6. Assinatura | I | R | R | C | C | A |
| 7. Execução | R | C | R | R | R | I |

</div>
