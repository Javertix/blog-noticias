// Datos de demo aleatorios para las grabaciones: nombres y cosas corrientes, nada real.
// Sin tildes ni eñes: el teclado de Maestro solo escribe ASCII.
function baraja(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
function uno(a) { return a[Math.floor(Math.random() * a.length)]; }
var NOMBRES = ['Lucia', 'Marcos', 'Ana', 'Pablo', 'Irene', 'Sergio', 'Laura', 'Dani', 'Marta', 'Alex', 'Nuria', 'Carmen',
  'Ruben', 'Sara', 'Hugo', 'Elena', 'Mario', 'Paula', 'Diego', 'Clara', 'Ivan', 'Alba', 'Adrian', 'Rocio', 'Victor',
  'Bea', 'Raul', 'Celia', 'Jorge', 'Silvia', 'Alberto', 'Eva', 'Oscar', 'Julia', 'Fran', 'Lorena', 'Toni', 'Cris'];
var n = baraja(NOMBRES);
output.yo = n[0];
output.gente = n.slice(1, 5 + Math.floor(Math.random() * 3)).join(', ');
output.gente3 = n.slice(1, 4).join(', ');
output.sorteo = uno(['Amigo invisible de la ofi', 'Amigo invisible familia', 'Navidad con los primos', 'Amigo invisible del gym',
  'Cena de Navidad', 'Amigo invisible del piso', 'Los de la uni', 'Reyes en el pueblo', 'Amigo invisible de clase']);
output.lista = uno(['Piso compartido', 'Casa', 'Compra del finde', 'Casa de la playa', 'Barbacoa del sabado', 'Familia', 'Cena de amigos']);
output.compra = uno(['leche, pan, 2 kg patatas', 'huevos, tomates, aceite', 'cafe, 6 yogures, platanos', 'arroz, pollo, 1 kg cebollas',
  'detergente, papel de cocina, lejia', 'pasta, tomate frito, queso rallado']);
output.grupo = uno(['Viaje a Asturias', 'Finde en Valencia', 'Piso Malasana', 'Escapada rural', 'Cumple de Laura', 'Viaje a Lisboa', 'Casa rural']);
output.gasto = uno(['Cena', 'Gasolina', 'Supermercado', 'Alojamiento', 'Entradas', 'Desayuno', 'Peaje']);
output.importe = String(uno([24, 36, 48, 60, 75, 90, 120, 150]));
output.p1 = n[1]; output.p2 = n[2]; output.p3 = n[3];
output.gasto2 = uno(['Gasolina', 'Supermercado', 'Entradas', 'Peaje', 'Desayuno', 'Copas', 'Parking']);
output.importe2 = String(uno([12, 18, 22, 27, 33, 40]));
output.nomina = String(uno([1280, 1350, 1420, 1500, 1650, 1780]));
output.super = String(uno([42, 55, 63, 71, 86]));
output.gasolina = String(uno([38, 45, 52, 60]));
output.ocio = String(uno([18, 24, 31, 36, 45]));
output.ocioc = uno(['Cine', 'Cena con amigos', 'Concierto', 'Pizzas', 'Bolos']);
// Cesta: dos tandas de productos; item1/item2 = dos productos de la primera tanda (para marcarlos en el súper)
var TANDAS = [['leche', 'pan', '2 kg patatas'], ['huevos', 'tomates', 'aceite'], ['cafe', '6 yogures', 'platanos'],
  ['arroz', 'pollo', 'cebollas'], ['pasta', 'tomate frito', 'queso rallado'], ['manzanas', 'galletas', 'zumo'],
  ['detergente', 'papel de cocina', 'lejia'], ['agua', 'cerveza', 'patatas fritas']];
var t = baraja(TANDAS);
output.compra = t[0].join(', ');
output.compra2 = t[1].join(', ');
output.item1 = t[0][0].replace(/^[0-9]+ (kg )?/, '');
output.item2 = t[0][1].replace(/^[0-9]+ (kg )?/, '');
