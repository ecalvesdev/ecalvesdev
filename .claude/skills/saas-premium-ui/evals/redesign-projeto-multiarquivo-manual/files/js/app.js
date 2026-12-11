/* Feira em Casa — app.js
   Monta as listas a partir de js/dados.js, cuida da busca e dos filtros da loja,
   da sacola (salva no navegador), do "Repetir pedido" e do menu do celular.
   Cada página diz quem é em <body data-pagina="...">. */
(function () {
  'use strict';

  var D = window.FEIRA;
  var moeda = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' });
  var CHAVE_SACOLA = 'feira-em-casa:sacola';
  var sacolaEmMemoria = null;

  function brl(valor) { return moeda.format(valor); }
  function $(seletor, raiz) { return (raiz || document).querySelector(seletor); }
  function $$(seletor, raiz) { return Array.prototype.slice.call((raiz || document).querySelectorAll(seletor)); }
  function produto(id) { return D.produtos.find(function (p) { return p.id === id; }); }
  function categoria(id) { return D.categorias.find(function (c) { return c.id === id; }); }
  function semAcento(texto) { return texto.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
  function iniciais(nome) {
    return nome.split(/\s+/).filter(function (p) { return p.length > 2 || /^[A-ZÁÉÍÓÚ]/.test(p); })
      .slice(0, 2).map(function (p) { return p[0]; }).join('').toUpperCase();
  }
  function escapar(texto) {
    return String(texto).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  /* ---------- Sacola ---------- */

  function lerSacola() {
    try {
      var salvo = localStorage.getItem(CHAVE_SACOLA);
      if (salvo) return JSON.parse(salvo);
      if (salvo === null && sacolaEmMemoria === null) return Object.assign({}, D.usuario.sacolaInicial);
    } catch (e) { /* navegador sem localStorage: segue em memória */ }
    if (sacolaEmMemoria === null) sacolaEmMemoria = Object.assign({}, D.usuario.sacolaInicial);
    return sacolaEmMemoria;
  }

  function salvarSacola(sacola) {
    sacolaEmMemoria = sacola;
    try { localStorage.setItem(CHAVE_SACOLA, JSON.stringify(sacola)); } catch (e) { /* ignora */ }
    atualizarSacola();
  }

  function adicionar(id, qtd) {
    var sacola = lerSacola();
    sacola[id] = (sacola[id] || 0) + (qtd || 1);
    salvarSacola(sacola);
  }

  function resumoSacola() {
    var sacola = lerSacola();
    var itens = 0;
    var total = 0;
    Object.keys(sacola).forEach(function (id) {
      var p = produto(id);
      if (!p) return;
      itens += sacola[id];
      total += sacola[id] * p.preco;
    });
    return { itens: itens, total: total };
  }

  function atualizarSacola() {
    var r = resumoSacola();
    $$('[data-sacola-qtd]').forEach(function (el) { el.textContent = r.itens; });
    $$('[data-sacola-total]').forEach(function (el) { el.textContent = brl(r.total); });
    $$('.btn-adicionar').forEach(function (btn) {
      var qtd = lerSacola()[btn.dataset.id] || 0;
      btn.textContent = qtd ? 'Na sacola (' + qtd + ')' : 'Adicionar';
      btn.classList.toggle('na-sacola', qtd > 0);
    });
    renderGaveta();
  }

  function montarGaveta() {
    var fundo = document.createElement('div');
    fundo.className = 'gaveta-fundo';
    fundo.setAttribute('data-fechar-sacola', '');
    var gaveta = document.createElement('aside');
    gaveta.className = 'gaveta';
    gaveta.id = 'sacola';
    gaveta.setAttribute('aria-label', 'Sua sacola');
    gaveta.innerHTML =
      '<div class="gaveta-topo"><h2>Sua sacola</h2>' +
      '<button class="btn-icone" type="button" data-fechar-sacola aria-label="Fechar sacola">' +
      '<svg class="icone" viewBox="0 0 24 24" aria-hidden="true"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg></button></div>' +
      '<ul class="lista-itens gaveta-itens" id="gaveta-itens"></ul>' +
      '<div class="gaveta-rodape" id="gaveta-rodape"></div>';
    document.body.appendChild(fundo);
    document.body.appendChild(gaveta);
  }

  function renderGaveta() {
    var lista = $('#gaveta-itens');
    var rodape = $('#gaveta-rodape');
    if (!lista || !rodape) return;
    var sacola = lerSacola();
    var ids = Object.keys(sacola).filter(function (id) { return produto(id) && sacola[id] > 0; });
    if (!ids.length) {
      lista.innerHTML = '<li class="gaveta-vazia">Sua sacola está vazia. Que tal começar pelas ofertas da semana?</li>';
      rodape.innerHTML = '<a class="btn btn-bloco" href="loja.html">Ir para a loja</a>';
      return;
    }
    lista.innerHTML = ids.map(function (id) {
      var p = produto(id);
      return '<li class="item-linha">' + thumb(p, 'thumb-pequena') +
        '<span class="item-nome">' + escapar(p.nome) + '<small>' + sacola[id] + ' × ' + escapar(p.unidade) + '</small></span>' +
        '<span class="item-preco">' + brl(sacola[id] * p.preco) + '</span>' +
        '<button class="link-remover" type="button" data-remover="' + id + '">Remover</button></li>';
    }).join('');
    var r = resumoSacola();
    var frete = r.total >= D.loja.freteGratisAPartirDe ? 0 : D.loja.taxaEntrega;
    var falta = D.loja.freteGratisAPartirDe - r.total;
    rodape.innerHTML =
      '<div class="gaveta-linha"><span>Produtos</span><span>' + brl(r.total) + '</span></div>' +
      '<div class="gaveta-linha"><span>Entrega</span><span>' + (frete ? brl(frete) : 'Grátis') + '</span></div>' +
      (falta > 0 ? '<p class="gaveta-dica">Faltam ' + brl(falta) + ' para a entrega grátis.</p>' : '') +
      '<div class="gaveta-linha gaveta-total"><span>Total</span><span>' + brl(r.total + frete) + '</span></div>' +
      '<button class="btn btn-bloco" type="button" data-finalizar>Finalizar pedido</button>' +
      '<button class="btn btn-contorno btn-bloco" type="button" data-esvaziar>Esvaziar sacola</button>';
  }

  function abrirSacola() { document.body.classList.add('sacola-aberta'); }
  function fecharSacola() { document.body.classList.remove('sacola-aberta'); }

  /* ---------- Avisos ---------- */

  var timerAviso;
  function avisar(texto) {
    var aviso = $('.toast');
    if (!aviso) {
      aviso = document.createElement('div');
      aviso.className = 'toast';
      aviso.setAttribute('role', 'status');
      document.body.appendChild(aviso);
    }
    aviso.textContent = texto;
    aviso.classList.add('visivel');
    clearTimeout(timerAviso);
    timerAviso = setTimeout(function () { aviso.classList.remove('visivel'); }, 2800);
  }

  /* ---------- Menu do celular ---------- */

  function abrirMenu() {
    document.body.classList.add('menu-aberto');
    $$('[data-abrir-menu]').forEach(function (b) { b.setAttribute('aria-expanded', 'true'); });
  }
  function fecharMenu() {
    document.body.classList.remove('menu-aberto');
    $$('[data-abrir-menu]').forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
  }

  /* ---------- Peças de interface ---------- */

  function thumb(p, extra) {
    return '<span class="thumb ' + (extra || '') + '" style="background:' + p.cor + '" aria-hidden="true">' + iniciais(p.nome) + '</span>';
  }

  function cardProduto(p) {
    var desconto = p.precoAntigo ? Math.round((1 - p.preco / p.precoAntigo) * 100) : 0;
    return '<article class="produto-card">' +
      '<div class="produto-topo">' + thumb(p) +
      '<div class="produto-selos">' +
      (desconto ? '<span class="badge badge-laranja">-' + desconto + '%</span>' : '') +
      (p.organico ? '<span class="badge badge-verde">Orgânico</span>' : '') +
      '</div></div>' +
      '<h3 class="produto-nome">' + escapar(p.nome) + '</h3>' +
      '<p class="produto-info">' + escapar(p.produtor) + '</p>' +
      '<div class="produto-preco">' +
      (p.precoAntigo ? '<span class="preco-antigo">' + brl(p.precoAntigo) + '</span>' : '') +
      '<strong>' + brl(p.preco) + '</strong><span class="produto-unidade">/ ' + escapar(p.unidade) + '</span></div>' +
      '<button class="btn btn-pequeno btn-adicionar" type="button" data-id="' + p.id + '">Adicionar</button>' +
      '</article>';
  }

  function totalItens(itens) { return itens.reduce(function (s, i) { return s + i.qtd; }, 0); }
  function totalPedido(itens) {
    var subtotal = itens.reduce(function (s, i) { var p = produto(i.id); return s + (p ? p.preco * i.qtd : 0); }, 0);
    var frete = subtotal >= D.loja.freteGratisAPartirDe ? 0 : D.loja.taxaEntrega;
    return subtotal + frete;
  }

  function linhaItem(i) {
    var p = produto(i.id);
    if (!p) return '';
    return '<li class="item-linha">' + thumb(p, 'thumb-pequena') +
      '<span class="item-nome">' + escapar(p.nome) + '<small>' + escapar(p.unidade) + '</small></span>' +
      '<span class="item-qtd">' + i.qtd + 'x</span>' +
      '<span class="item-preco">' + brl(p.preco * i.qtd) + '</span></li>';
  }

  function corStatus(status) {
    if (status === 'Entregue') return 'badge-verde';
    if (status === 'Cancelado') return 'badge-vermelho';
    return 'badge-azul';
  }

  /* ---------- Páginas ---------- */

  function paginaInicio() {
    var hora = new Date().getHours();
    var cumprimento = hora < 12 ? 'Bom dia' : hora < 18 ? 'Boa tarde' : 'Boa noite';
    var saudacao = $('#saudacao');
    if (saudacao) saudacao.textContent = cumprimento + ', ' + D.usuario.primeiroNome + '!';

    var ofertas = D.produtos.filter(function (p) { return p.precoAntigo; }).slice(0, 4);
    $('#lista-ofertas').innerHTML = ofertas.map(cardProduto).join('');

    $('#lista-categorias').innerHTML = D.categorias.map(function (c) {
      var qtd = D.produtos.filter(function (p) { return p.categoria === c.id; }).length;
      return '<a class="categoria-card" href="loja.html?categoria=' + c.id + '">' +
        '<span class="thumb" style="background:' + c.cor + '" aria-hidden="true">' + c.nome.slice(0, 2) + '</span>' +
        '<span class="categoria-nome">' + escapar(c.nome) + '</span>' +
        '<span class="categoria-qtd">' + qtd + ' produtos</span></a>';
    }).join('');
  }

  function paginaLoja() {
    var params = new URLSearchParams(location.search);
    var estado = { categoria: params.get('categoria') || 'todos', termo: '' };
    var busca = $('#busca');

    function aplicar() {
      var termo = semAcento(estado.termo.trim());
      var lista = D.produtos.filter(function (p) {
        var naCategoria = estado.categoria === 'todos' ||
          (estado.categoria === 'ofertas' ? !!p.precoAntigo : p.categoria === estado.categoria);
        var naBusca = !termo || semAcento(p.nome + ' ' + p.produtor).indexOf(termo) !== -1;
        return naCategoria && naBusca;
      });

      $$('#filtros .chip').forEach(function (chip) {
        var ativo = chip.dataset.categoria === estado.categoria;
        chip.classList.toggle('ativo', ativo);
        chip.setAttribute('aria-pressed', ativo ? 'true' : 'false');
      });

      var cat = categoria(estado.categoria);
      $('#titulo-lista').textContent = estado.categoria === 'ofertas' ? 'Ofertas da semana'
        : cat ? cat.nome : 'Todos os produtos';
      $('#contagem').textContent = lista.length + (lista.length === 1 ? ' produto' : ' produtos');
      $('#lista-produtos').innerHTML = lista.map(cardProduto).join('');
      $('#vazio').classList.toggle('oculto', lista.length > 0);
      atualizarSacola();
    }

    $$('#filtros .chip').forEach(function (chip) {
      chip.addEventListener('click', function () {
        estado.categoria = chip.dataset.categoria;
        var url = new URL(location.href);
        if (estado.categoria === 'todos') url.searchParams.delete('categoria');
        else url.searchParams.set('categoria', estado.categoria);
        try { history.replaceState(null, '', url); } catch (e) { /* file:// em alguns navegadores */ }
        aplicar();
      });
    });

    busca.addEventListener('input', function () { estado.termo = busca.value; aplicar(); });

    document.addEventListener('click', function (e) {
      if (e.target.closest('[data-limpar-busca]')) {
        busca.value = '';
        estado.termo = '';
        estado.categoria = 'todos';
        aplicar();
        busca.focus();
      }
    });

    aplicar();
  }

  function paginaPedidos() {
    var p = D.pedidoAtual;
    $('#status-atual').innerHTML = '<span class="badge ' + corStatus(p.status) + '">' + escapar(p.status) + '</span>';
    $('#pedido-atual').innerHTML =
      '<div class="pedido-resumo">' +
      '<div><h3>Pedido #' + p.numero + '</h3>' +
      '<p class="texto-suave">' + p.data + ', ' + p.hora + ' · ' + totalItens(p.itens) + ' itens · ' + brl(totalPedido(p.itens)) + '</p></div>' +
      '<div class="pedido-previsao"><span class="texto-suave">Previsão de chegada</span><strong>' + p.previsao + '</strong></div>' +
      '</div>' +
      '<ol class="etapas">' + p.etapas.map(function (etapa, i) {
        var classe = i < p.etapaAtual ? 'feita' : i === p.etapaAtual ? 'atual' : '';
        return '<li class="etapa ' + classe + '"' + (i === p.etapaAtual ? ' aria-current="step"' : '') + '>' +
          '<span class="etapa-marca"></span><strong>' + etapa.nome + '</strong>' +
          '<small>' + (etapa.hora || '—') + '</small></li>';
      }).join('') + '</ol>' +
      '<div class="pedido-info">' +
      '<p><strong>Entregador:</strong> ' + escapar(p.entregador) + '</p>' +
      '<p><strong>Endereço:</strong> ' + escapar(p.endereco) + '</p>' +
      '<p><strong>Pagamento:</strong> ' + escapar(p.pagamento) + '</p>' +
      '</div>' +
      '<h4 class="subtitulo">Itens do pedido</h4>' +
      '<ul class="lista-itens">' + p.itens.map(linhaItem).join('') + '</ul>';

    $('#pedidos-anteriores').innerHTML = D.pedidosAnteriores.map(function (ped) {
      var visiveis = ped.itens.slice(0, 4);
      var resto = ped.itens.length - visiveis.length;
      return '<article class="card-pedido">' +
        '<div class="card-pedido-topo"><h3>Pedido #' + ped.numero + '</h3>' +
        '<span class="badge ' + corStatus(ped.status) + '">' + ped.status + '</span></div>' +
        '<p class="texto-suave">' + ped.data + ' · ' + totalItens(ped.itens) + ' itens</p>' +
        '<div class="mini-thumbs">' + visiveis.map(function (i) { return thumb(produto(i.id), 'thumb-mini'); }).join('') +
        (resto > 0 ? '<span class="thumb thumb-mini thumb-mais">+' + resto + '</span>' : '') + '</div>' +
        '<div class="card-pedido-rodape"><strong>' + brl(totalPedido(ped.itens)) + '</strong>' +
        '<div class="card-pedido-acoes">' +
        '<button class="btn btn-contorno btn-pequeno" type="button" data-ver-itens="' + ped.numero + '" aria-expanded="false">Ver itens</button>' +
        '<button class="btn btn-pequeno btn-repetir" type="button" data-repetir="' + ped.numero + '">Repetir pedido</button>' +
        '</div></div>' +
        '<ul class="lista-itens lista-itens-compacta oculto" id="itens-' + ped.numero + '">' + ped.itens.map(linhaItem).join('') + '</ul>' +
        '</article>';
    }).join('');

    document.addEventListener('click', function (e) {
      var ver = e.target.closest('[data-ver-itens]');
      if (ver) {
        var lista = $('#itens-' + ver.dataset.verItens);
        var aberto = lista.classList.toggle('oculto') === false;
        ver.textContent = aberto ? 'Esconder itens' : 'Ver itens';
        ver.setAttribute('aria-expanded', aberto ? 'true' : 'false');
      }
      var repetir = e.target.closest('[data-repetir]');
      if (repetir) {
        var ped = D.pedidosAnteriores.find(function (x) { return x.numero === repetir.dataset.repetir; });
        ped.itens.forEach(function (i) { adicionar(i.id, i.qtd); });
        avisar('Os ' + totalItens(ped.itens) + ' itens do pedido #' + ped.numero + ' foram para a sacola.');
        repetir.textContent = 'Na sacola';
      }
    });
  }

  function paginaConta() {
    var u = D.usuario;
    $('#perfil').innerHTML =
      '<div class="perfil-topo"><span class="avatar avatar-grande">' + u.iniciais + '</span>' +
      '<div><h2>' + escapar(u.nome) + '</h2><p class="texto-suave">Cliente desde ' + u.clienteDesde + '</p></div></div>' +
      '<div class="perfil-numeros">' +
      '<div class="perfil-numero"><strong>' + u.pedidosFeitos + '</strong><span>pedidos</span></div>' +
      '<div class="perfil-numero"><strong>' + brl(u.economiaNoAno) + '</strong><span>economizados em ofertas</span></div>' +
      '<div class="perfil-numero"><strong>' + u.enderecos.length + '</strong><span>endereços</span></div>' +
      '</div>' +
      '<dl class="perfil-dados">' +
      '<div><dt>E-mail</dt><dd>' + escapar(u.email) + '</dd></div>' +
      '<div><dt>Celular</dt><dd>' + escapar(u.telefone) + '</dd></div>' +
      '</dl>' +
      '<button class="btn btn-contorno btn-pequeno" type="button" data-em-breve>Editar perfil</button>';

    function renderEnderecos() {
      $('#enderecos').innerHTML = u.enderecos.map(function (end) {
        return '<div class="endereco' + (end.principal ? ' endereco-principal' : '') + '">' +
          '<div><h3>' + escapar(end.apelido) + (end.principal ? ' <span class="badge badge-verde">Principal</span>' : '') + '</h3>' +
          '<p>' + escapar(end.linha) + '</p><p class="texto-suave">' + escapar(end.bairro) + ' · CEP ' + end.cep + '</p></div>' +
          (end.principal ? '' : '<button class="btn btn-contorno btn-pequeno" type="button" data-principal="' + end.id + '">Definir como principal</button>') +
          '</div>';
      }).join('');
    }
    renderEnderecos();

    $('#pagamentos').innerHTML = u.pagamentos.map(function (pg) {
      return '<label class="opcao-pagamento">' +
        '<input type="radio" name="pagamento" value="' + pg.id + '"' + (pg.id === u.pagamentoPreferido ? ' checked' : '') + '>' +
        '<span><strong>' + escapar(pg.nome) + '</strong><small>' + escapar(pg.detalhe) + '</small></span></label>';
    }).join('');

    $$('[data-aviso]').forEach(function (caixa) {
      caixa.checked = !!u.avisos[caixa.dataset.aviso];
      caixa.addEventListener('change', function () {
        u.avisos[caixa.dataset.aviso] = caixa.checked;
        avisar(caixa.checked ? 'Aviso ligado.' : 'Aviso desligado.');
      });
    });

    document.addEventListener('change', function (e) {
      if (e.target.name === 'pagamento') {
        u.pagamentoPreferido = e.target.value;
        var pg = u.pagamentos.find(function (x) { return x.id === e.target.value; });
        avisar('Forma de pagamento preferida: ' + pg.nome + '.');
      }
    });

    document.addEventListener('click', function (e) {
      var principal = e.target.closest('[data-principal]');
      if (principal) {
        u.enderecos.forEach(function (end) { end.principal = end.id === principal.dataset.principal; });
        renderEnderecos();
        avisar('Endereço principal atualizado.');
      }
      if (e.target.closest('#btn-sair')) {
        if (window.confirm('Quer mesmo sair da sua conta?')) {
          try { localStorage.removeItem(CHAVE_SACOLA); } catch (err) { /* ignora */ }
          location.href = 'index.html';
        }
      }
    });
  }

  /* ---------- Início ---------- */

  document.addEventListener('DOMContentLoaded', function () {
    montarGaveta();

    document.addEventListener('click', function (e) {
      var add = e.target.closest('.btn-adicionar');
      if (add) {
        adicionar(add.dataset.id, 1);
        avisar(produto(add.dataset.id).nome + ' foi para a sacola.');
      }
      if (e.target.closest('[data-abrir-sacola]')) abrirSacola();
      if (e.target.closest('[data-fechar-sacola]')) fecharSacola();
      if (e.target.closest('[data-abrir-menu]')) {
        if (document.body.classList.contains('menu-aberto')) fecharMenu(); else abrirMenu();
      }
      if (e.target.closest('[data-fechar-menu]')) fecharMenu();
      var remover = e.target.closest('[data-remover]');
      if (remover) {
        var sacola = lerSacola();
        delete sacola[remover.dataset.remover];
        salvarSacola(sacola);
      }
      if (e.target.closest('[data-esvaziar]')) { salvarSacola({}); }
      if (e.target.closest('[data-finalizar]')) {
        salvarSacola({});
        fecharSacola();
        avisar('Pedido enviado! Chega hoje ' + D.loja.janelaEntrega + '.');
      }
      if (e.target.closest('[data-em-breve]')) avisar('Essa parte ainda está sendo feita.');
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { fecharMenu(); fecharSacola(); }
    });

    var pagina = document.body.dataset.pagina;
    if (pagina === 'inicio') paginaInicio();
    if (pagina === 'loja') paginaLoja();
    if (pagina === 'pedidos') paginaPedidos();
    if (pagina === 'conta') paginaConta();

    atualizarSacola();
  });
})();
