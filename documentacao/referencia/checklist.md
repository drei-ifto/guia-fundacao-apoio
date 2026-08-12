---
title: Checklist completo
secao: Consulta rápida
resumo: Todos os documentos do processo, organizados pelos cinco blocos de responsabilidade. Use como conferência antes de encaminhar aos controles.
---

Este é o checklist de referência da contratação de fundação de apoio. Ele reúne **todos os
itens**, não apenas as pendências, para que cada setor saiba exatamente o que precisa
produzir. Itens marcados como críticos são os que reprovam o processo na análise jurídica.

<div class="aviso aviso-alerta">
<span class="rot">Qual checklist prevalece</span>
<p>Nos termos do art. 63 da Resolução CONSUP/IFTO nº 310/2024, os documentos necessários
para a solicitação de aprovação ao colegiado competente devem atender ao checklist adotado
e repassado pelo setor competente da Administração. Havendo checklist oficial para o mesmo
instrumento, aquele prevalece e este o complementa.</p>
</div>

<div class="progresso">
  <div class="progresso-txt"><span id="prog-txt">0 documentos</span><button id="prog-limpar" type="button">Limpar marcações</button></div>
  <div class="progresso-barra"><div id="prog-barra"></div></div>
</div>

A marcação abaixo serve apenas para conferência em tela e não fica salva ao fechar a
página. O registro formal do que foi juntado é o processo no SEI.

{% include checklist.html %}

## Resumo por bloco

<div class="tabela-rolavel" markdown="1">

| Bloco | Responsável | Itens | Itens críticos |
|---|---|---|---|
{% for b in site.data.documentos.blocos %}{% assign crit = 0 %}{% for i in b.itens %}{% if i.critico %}{% assign crit = crit | plus: 1 %}{% endif %}{% endfor %}| **{{ b.id }}** {{ b.titulo }} | {{ b.quem }} | {{ b.itens | size }} | {{ crit }} |
{% endfor %}

</div>
