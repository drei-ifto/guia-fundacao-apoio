---
title: Visão geral do fluxo
secao: Antes de começar
resumo: As sete etapas do processo, do fomento confirmado ao encerramento, com o produto e o prazo de cada uma.
---

{% include etapas.html atual=0 %}

## Onde o processo realmente trava

Antes de detalhar as etapas, vale saber onde o tempo é perdido na prática. Três pontos
concentram a maior parte dos atrasos, e os três são antecipáveis.

<div class="aviso aviso-alerta">
<span class="rot">Os três gargalos</span>
<p><strong>O bloco D, da fundação de apoio.</strong> É documentação de terceiro e o campus
não controla o tempo de resposta. Solicite por ofício no primeiro dia.</p>
<p><strong>O calendário do Conselho Superior.</strong> A ratificação depende de pauta. Se a
reunião do mês já passou, o projeto espera a seguinte. Consulte o calendário antes de
prometer prazo a qualquer financiador.</p>
<p><strong>A devolução pela Procuradoria por instrução incompleta.</strong> Um processo
devolvido volta para o fim da fila. Vale mais esperar dois dias para completar do que
encaminhar incompleto na esperança de ganhar tempo.</p>
</div>

## As sete etapas em detalhe

{% for e in site.data.etapas %}
### Etapa {{ e.numero }} · [{{ e.titulo }}]({{ e.url | relative_url }})

{{ e.resumo }}

<dl class="ficha">
<div><dt>Responsável</dt><dd>{{ e.responsavel }}</dd></div>
<div><dt>Produto</dt><dd>{{ e.produto }}</dd></div>
<div><dt>Prazo sugerido</dt><dd>{{ e.prazo }}</dd></div>
</dl>
{% endfor %}

## Como os dois sistemas se encaixam

O processo corre em dois sistemas ao mesmo tempo, com finalidades diferentes. Confundi-los
é fonte recorrente de retrabalho.

<div class="tabela-rolavel" markdown="1">

| | SUAP | SEI |
|---|---|---|
| Para que serve | Registro acadêmico e gerencial do projeto: equipe, metas, plano de aplicação, plano de desembolso | Processo administrativo formal: documentos assinados, despachos, pareceres, contrato |
| Quem usa | Coordenador e equipe, avaliadores, pró-reitorias | Campus, DREI, financeiro, Procuradoria, Reitoria |
| O que produz | Projeto cadastrado e enviado, com número no sistema | Processo autuado, com documentos numerados e assinados eletronicamente |
| Endereço | [{{ site.sistemas.suap }}]({{ site.sistemas.suap }}) | [{{ site.sistemas.sei }}]({{ site.sistemas.sei }}) |

</div>

O cadastro no SUAP não substitui a instrução no SEI, e o processo no SEI não dispensa o
registro no SUAP. O projeto precisa existir nos dois, e as informações precisam ser
idênticas nos dois. Divergência entre o valor do plano de aplicação no SUAP e o valor do
plano de trabalho no SEI é um dos apontamentos mais frequentes.
