/* Feira em Casa — dados de exemplo (vêm do sistema da loja quando tiver back-end).
   Preços de 26/10/2026. A cor de cada produto é usada no quadrado com as iniciais
   enquanto não temos fotos próprias. */
window.FEIRA = {
  loja: {
    nome: 'Feira em Casa',
    bairroBase: 'Vila Mariana',
    bairrosAtendidos: ['Vila Mariana', 'Aclimação', 'Paraíso', 'Saúde', 'Vila Clementino'],
    horarioCorte: '11h',
    janelaEntrega: 'entre 14h e 19h',
    whatsapp: '(11) 94567-1234',
    freteGratisAPartirDe: 120,
    taxaEntrega: 7.9
  },

  categorias: [
    { id: 'frutas', nome: 'Frutas', cor: '#F2C94C' },
    { id: 'verduras', nome: 'Verduras', cor: '#8BC34A' },
    { id: 'legumes', nome: 'Legumes', cor: '#E04F3C' },
    { id: 'temperos', nome: 'Temperos e ervas', cor: '#5FA04E' },
    { id: 'mercearia', nome: 'Ovos e mercearia', cor: '#E9C46A' }
  ],

  produtos: [
    { id: 'banana-prata', nome: 'Banana prata', categoria: 'frutas', unidade: 'kg', preco: 5.99, precoAntigo: 7.49, produtor: 'Sítio Santa Luzia, Registro', organico: false, cor: '#F2C94C' },
    { id: 'maca-gala', nome: 'Maçã gala', categoria: 'frutas', unidade: 'kg', preco: 9.9, precoAntigo: null, produtor: 'Cooperativa de Fraiburgo (SC)', organico: false, cor: '#D9534F' },
    { id: 'mamao-formosa', nome: 'Mamão formosa', categoria: 'frutas', unidade: 'unidade (cerca de 1,5 kg)', preco: 8.5, precoAntigo: 10.9, produtor: 'Fazenda Boa Vista, Linhares (ES)', organico: false, cor: '#F0A04B' },
    { id: 'laranja-pera', nome: 'Laranja pera', categoria: 'frutas', unidade: 'kg', preco: 4.49, precoAntigo: null, produtor: 'Sítio São José, Bebedouro', organico: false, cor: '#F5A623' },
    { id: 'morango', nome: 'Morango', categoria: 'frutas', unidade: 'bandeja 250 g', preco: 7.9, precoAntigo: 9.9, produtor: 'Sítio Nakamura, Atibaia', organico: false, cor: '#E2574C' },
    { id: 'abacate', nome: 'Abacate manteiga', categoria: 'frutas', unidade: 'kg', preco: 8.9, precoAntigo: null, produtor: 'Sítio Santa Luzia, Registro', organico: false, cor: '#7BA05B' },
    { id: 'uva-niagara', nome: 'Uva niágara', categoria: 'frutas', unidade: 'bandeja 500 g', preco: 11.9, precoAntigo: null, produtor: 'Vinícola Brandino, Jundiaí', organico: false, cor: '#8E6C8A' },
    { id: 'limao-taiti', nome: 'Limão taiti', categoria: 'frutas', unidade: 'kg', preco: 5.49, precoAntigo: null, produtor: 'Sítio São José, Bebedouro', organico: false, cor: '#9CCC65' },

    { id: 'alface-crespa', nome: 'Alface crespa', categoria: 'verduras', unidade: 'pé', preco: 3.5, precoAntigo: null, produtor: 'Horta Kenji, Mogi das Cruzes', organico: true, cor: '#8BC34A' },
    { id: 'couve-manteiga', nome: 'Couve manteiga', categoria: 'verduras', unidade: 'maço', preco: 4, precoAntigo: null, produtor: 'Horta Kenji, Mogi das Cruzes', organico: false, cor: '#4E8F3A' },
    { id: 'rucula', nome: 'Rúcula', categoria: 'verduras', unidade: 'maço', preco: 4.5, precoAntigo: 5.5, produtor: 'Sítio Recanto Verde, Ibiúna', organico: true, cor: '#5C9E3F' },
    { id: 'agriao', nome: 'Agrião', categoria: 'verduras', unidade: 'maço', preco: 4.9, precoAntigo: null, produtor: 'Sítio Recanto Verde, Ibiúna', organico: true, cor: '#6DAA4C' },
    { id: 'espinafre', nome: 'Espinafre', categoria: 'verduras', unidade: 'maço', preco: 6.5, precoAntigo: null, produtor: 'Horta Kenji, Mogi das Cruzes', organico: false, cor: '#3F7D3A' },

    { id: 'tomate-italiano', nome: 'Tomate italiano', categoria: 'legumes', unidade: 'kg', preco: 7.99, precoAntigo: 9.49, produtor: 'Sítio Três Irmãos, Mogi das Cruzes', organico: false, cor: '#E04F3C' },
    { id: 'cebola', nome: 'Cebola', categoria: 'legumes', unidade: 'kg', preco: 4.29, precoAntigo: null, produtor: 'Ceagesp (seleção da casa)', organico: false, cor: '#C9A66B' },
    { id: 'batata-asterix', nome: 'Batata asterix', categoria: 'legumes', unidade: 'kg', preco: 5.49, precoAntigo: null, produtor: 'Fazenda Rio Claro, Vargem Grande do Sul', organico: false, cor: '#B5835A' },
    { id: 'cenoura', nome: 'Cenoura', categoria: 'legumes', unidade: 'kg', preco: 4.99, precoAntigo: null, produtor: 'Sítio Três Irmãos, Mogi das Cruzes', organico: false, cor: '#EE8A3C' },
    { id: 'abobrinha', nome: 'Abobrinha italiana', categoria: 'legumes', unidade: 'kg', preco: 6.9, precoAntigo: null, produtor: 'Sítio Recanto Verde, Ibiúna', organico: false, cor: '#7FA650' },
    { id: 'brocolis', nome: 'Brócolis ninja', categoria: 'legumes', unidade: 'unidade', preco: 8.9, precoAntigo: null, produtor: 'Sítio Recanto Verde, Ibiúna', organico: true, cor: '#2F6B3A' },
    { id: 'mandioca', nome: 'Mandioca descascada', categoria: 'legumes', unidade: 'pacote 1 kg', preco: 7.5, precoAntigo: null, produtor: 'Sítio Boa Esperança, Piedade', organico: false, cor: '#E6D3A3' },

    { id: 'cheiro-verde', nome: 'Cheiro-verde', categoria: 'temperos', unidade: 'maço', preco: 2.99, precoAntigo: null, produtor: 'Horta Kenji, Mogi das Cruzes', organico: false, cor: '#5FA04E' },
    { id: 'manjericao', nome: 'Manjericão', categoria: 'temperos', unidade: 'maço', preco: 3.9, precoAntigo: null, produtor: 'Sítio Recanto Verde, Ibiúna', organico: true, cor: '#4A8C47' },
    { id: 'alho', nome: 'Alho roxo', categoria: 'temperos', unidade: 'pacote 200 g', preco: 6.9, precoAntigo: null, produtor: 'Ceagesp (seleção da casa)', organico: false, cor: '#D8C7B0' },
    { id: 'gengibre', nome: 'Gengibre', categoria: 'temperos', unidade: 'pacote 200 g', preco: 4.5, precoAntigo: null, produtor: 'Sítio Boa Esperança, Piedade', organico: false, cor: '#C8A15A' },

    { id: 'ovos-caipira', nome: 'Ovos caipiras', categoria: 'mercearia', unidade: 'dúzia', preco: 16.9, precoAntigo: 19.9, produtor: 'Granja Ito, Bastos', organico: false, cor: '#E9C46A' },
    { id: 'mel', nome: 'Mel silvestre', categoria: 'mercearia', unidade: 'pote 500 g', preco: 29.9, precoAntigo: null, produtor: 'Apiário Serra Azul, Cunha', organico: false, cor: '#D99A2B' },
    { id: 'queijo-minas', nome: 'Queijo minas frescal', categoria: 'mercearia', unidade: 'peça 500 g', preco: 24.9, precoAntigo: null, produtor: 'Laticínio Santa Clara, Cunha', organico: false, cor: '#F1E3B8' }
  ],

  pedidoAtual: {
    numero: '10482',
    data: 'Hoje, 26 de outubro',
    hora: '9h14',
    previsao: '11h30 – 12h',
    status: 'Saiu para entrega',
    etapaAtual: 2,
    etapas: [
      { nome: 'Pedido recebido', hora: '9h14' },
      { nome: 'Separando', hora: '9h40' },
      { nome: 'Saiu para entrega', hora: '10h55' },
      { nome: 'Entregue', hora: null }
    ],
    entregador: 'Marcos (moto)',
    endereco: 'Rua Joaquim Távora, 1240, ap. 52 — Vila Mariana',
    pagamento: 'Pix na entrega',
    itens: [
      { id: 'banana-prata', qtd: 2 },
      { id: 'tomate-italiano', qtd: 1 },
      { id: 'alface-crespa', qtd: 2 },
      { id: 'cebola', qtd: 1 },
      { id: 'morango', qtd: 2 },
      { id: 'ovos-caipira', qtd: 1 },
      { id: 'cheiro-verde', qtd: 1 },
      { id: 'brocolis', qtd: 1 },
      { id: 'queijo-minas', qtd: 1 }
    ]
  },

  pedidosAnteriores: [
    {
      numero: '10391', data: '19 de outubro', status: 'Entregue',
      itens: [
        { id: 'banana-prata', qtd: 2 }, { id: 'maca-gala', qtd: 1 }, { id: 'alface-crespa', qtd: 2 },
        { id: 'tomate-italiano', qtd: 2 }, { id: 'cenoura', qtd: 1 }, { id: 'ovos-caipira', qtd: 1 },
        { id: 'cheiro-verde', qtd: 1 }, { id: 'mel', qtd: 1 }
      ]
    },
    {
      numero: '10307', data: '12 de outubro', status: 'Entregue',
      itens: [
        { id: 'mamao-formosa', qtd: 1 }, { id: 'laranja-pera', qtd: 3 }, { id: 'rucula', qtd: 2 },
        { id: 'batata-asterix', qtd: 2 }, { id: 'cebola', qtd: 1 }, { id: 'alho', qtd: 1 }
      ]
    },
    {
      numero: '10255', data: '5 de outubro', status: 'Cancelado',
      itens: [
        { id: 'uva-niagara', qtd: 2 }, { id: 'queijo-minas', qtd: 1 }, { id: 'manjericao', qtd: 1 }
      ]
    },
    {
      numero: '10198', data: '28 de setembro', status: 'Entregue',
      itens: [
        { id: 'banana-prata', qtd: 1 }, { id: 'abacate', qtd: 1 }, { id: 'couve-manteiga', qtd: 2 },
        { id: 'abobrinha', qtd: 1 }, { id: 'mandioca', qtd: 1 }, { id: 'gengibre', qtd: 1 },
        { id: 'ovos-caipira', qtd: 1 }
      ]
    }
  ],

  usuario: {
    nome: 'Renata Albuquerque',
    primeiroNome: 'Renata',
    iniciais: 'RA',
    email: 'renata.albuquerque@email.com.br',
    telefone: '(11) 98472-3361',
    clienteDesde: 'março de 2024',
    pedidosFeitos: 37,
    economiaNoAno: 214.6,
    enderecos: [
      { id: 'casa', apelido: 'Casa', linha: 'Rua Joaquim Távora, 1240, ap. 52', bairro: 'Vila Mariana', cep: '04015-011', principal: true },
      { id: 'trabalho', apelido: 'Trabalho', linha: 'Rua Domingos de Morais, 2781, 4º andar', bairro: 'Vila Mariana', cep: '04035-001', principal: false },
      { id: 'mae', apelido: 'Casa da minha mãe', linha: 'Rua Loefgren, 860', bairro: 'Vila Clementino', cep: '04040-001', principal: false }
    ],
    pagamentos: [
      { id: 'pix', nome: 'Pix na entrega', detalhe: 'O entregador leva o QR Code' },
      { id: 'cartao', nome: 'Cartão de crédito', detalhe: 'Visa final 4821 · vence 08/28' },
      { id: 'dinheiro', nome: 'Dinheiro', detalhe: 'Avise se precisa de troco' }
    ],
    pagamentoPreferido: 'pix',
    avisos: { saiuParaEntrega: true, ofertasDaSemana: true, whatsapp: false },
    sacolaInicial: { 'banana-prata': 1, 'alface-crespa': 2, 'tomate-italiano': 1 }
  }
};
