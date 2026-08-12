/* =========================================================
   Guia DREI/IFTO — comportamento das páginas
   Sem dependências externas. Funciona no GitHub Pages.
   ========================================================= */
(function () {
  "use strict";

  /* ---- menu lateral no celular ---- */
  var btn = document.getElementById("menu-btn");
  var lateral = document.getElementById("lateral");
  if (btn && lateral) {
    btn.addEventListener("click", function () {
      var aberto = lateral.classList.toggle("aberta");
      btn.setAttribute("aria-expanded", aberto ? "true" : "false");
    });
  }

  /* ---- grupos do menu: abre o que contém a página atual ---- */
  var grupos = document.querySelectorAll(".grupo-tit");
  grupos.forEach(function (g) {
    var sub = g.nextElementSibling;
    if (sub && sub.querySelector("a.ativo")) g.setAttribute("aria-expanded", "true");
    g.addEventListener("click", function () {
      var ab = g.getAttribute("aria-expanded") === "true";
      g.setAttribute("aria-expanded", ab ? "false" : "true");
    });
  });

  /* ---- busca no sumário ---- */
  var campo = document.getElementById("busca");
  var lista = document.getElementById("busca-res");
  if (campo && lista) {
    var paginas = [];
    document.querySelectorAll(".nav a").forEach(function (a) {
      paginas.push({ t: a.textContent.trim(), u: a.getAttribute("href") });
    });
    var normaliza = function (s) {
      return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    };
    var fechar = function () { lista.hidden = true; lista.innerHTML = ""; };
    campo.addEventListener("input", function () {
      var q = normaliza(campo.value.trim());
      if (q.length < 2) return fechar();
      var achou = paginas.filter(function (p) { return normaliza(p.t).indexOf(q) > -1; });
      if (!achou.length) {
        lista.innerHTML = '<li class="vazio">Nada encontrado no sumário.</li>';
      } else {
        lista.innerHTML = achou.slice(0, 10).map(function (p) {
          return '<li><a href="' + p.u + '">' + p.t + "</a></li>";
        }).join("");
      }
      lista.hidden = false;
    });
    campo.addEventListener("keydown", function (e) { if (e.key === "Escape") fechar(); });
    document.addEventListener("click", function (e) {
      if (!lista.contains(e.target) && e.target !== campo) fechar();
    });
  }

  /* ---- progresso do checklist ----
     A marcação é só de conferência em tela e não fica salva ao
     fechar a página. Para registro no processo, use o SEI.      */
  var cks = document.querySelectorAll(".ck");
  if (cks.length) {
    var barra = document.getElementById("prog-barra");
    var texto = document.getElementById("prog-txt");
    var limpar = document.getElementById("prog-limpar");
    var atualiza = function () {
      var m = 0;
      cks.forEach(function (c) { if (c.checked) m++; });
      if (barra) barra.style.width = (m / cks.length * 100) + "%";
      if (texto) texto.textContent = m + " de " + cks.length + " documentos reunidos";
    };
    cks.forEach(function (c) { c.addEventListener("change", atualiza); });
    if (limpar) limpar.addEventListener("click", function () {
      cks.forEach(function (c) { c.checked = false; });
      atualiza();
    });
    atualiza();
  }
})();
