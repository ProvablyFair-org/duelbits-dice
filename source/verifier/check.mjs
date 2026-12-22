/**
 * Duelbits Dice | independent, read-only reproduction for Node 18+.
 *
 * Run from any directory. Only data in this package is used.
 * Calculations verify the figures given the stated inputs. They cannot
 * authenticate a player's history or establish how a server settled a bet.
 */
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';

const read = path => readFileSync(new URL('../../' + path, import.meta.url), 'utf8');

// These CSVs have a fixed, unquoted schema. Compare whole rows, including
// precision and order of columns, so an omitted or extra column fails.
function rows(path, header, count) {
  const lines = read(path).replace(/\n$/, '').split('\n');
  assert.equal(lines.shift(), header, path + ' header');
  assert.equal(lines.length, count, path + ' row count');
  return lines;
}

// An exact set comparison for tables whose rows may be in any order.
function checkSet(actual, expected, label) {
  const remaining = new Set(expected.map(values => values.join(',')));
  assert.equal(remaining.size, expected.length, label + ' duplicate reference row');
  actual.forEach((line, i) => {
    assert(remaining.delete(line), label + ' line ' + (i + 2) + ' differs or repeats');
  });
  assert.equal(remaining.size, 0, label + ' missing rows');
}

function diceTicket(serverSeed, clientSeed, nonce) {
  const text = [serverSeed, clientSeed, nonce].join(':');
  const digest = createHash('sha256').update(text, 'utf8').digest();
  return digest.readUInt32BE(0) % N;
}

function checkExample() {
  const { server_seed, client_seed, examples } = JSON.parse(read('raw/public-example.json'));
  // Pin the operator's public example before processing any inputs.
  assert.deepEqual({ server_seed, client_seed, examples }, {
    server_seed: '04093dcb0d2790612ecd6d9837e2e3c6144f30f16bf560357ecc14ac0f0236e3',
    client_seed: 'my client seed',
    examples: [
      { nonce: 1, ticket: 9288 }, { nonce: 4918, ticket: 9999 },
      { nonce: 9669, ticket: 0 }, { nonce: 25574, ticket: 9998 },
    ],
  }, 'raw/public-example.json must match the published example');
  for (const { nonce, ticket } of examples) {
    assert.equal(diceTicket(server_seed, client_seed, nonce), ticket, 'Public example nonce ' + nonce);
  }
  console.log('PASS  Four public sample rolls, including 0.00 and 99.99');
}

function checkPlayerReplay() {
  // JSON parser errors and assertion diffs can echo player inputs.
  const text = read('raw/player-replay.json');
  let replay;
  try {
    replay = JSON.parse(text);
  } catch {
    throw new Error('Invalid JSON in raw/player-replay.json');
  }
  const fields = ['server_seed', 'server_seed_hash', 'client_seed', 'nonces'];
  assert(replay !== null && typeof replay === 'object' && !Array.isArray(replay) &&
    Object.keys(replay).length === fields.length && fields.every(key => Object.hasOwn(replay, key)),
    'Unexpected or missing player replay fields');
  const { server_seed, server_seed_hash, client_seed, nonces } = replay;
  const isHex = value => typeof value === 'string' && /^[0-9a-f]{64}$/.test(value);
  assert(isHex(server_seed) && isHex(server_seed_hash), 'Invalid server seed or hash format');
  assert(typeof client_seed === 'string' && client_seed.length > 0, 'Invalid client seed');
  const positions = 98479;
  assert(Array.isArray(nonces) && nonces.length === 8 && nonces.every((nonce, i) =>
    Number.isInteger(nonce) && nonce >= 1 && nonce <= positions && (i === 0 || nonce > nonces[i - 1])),
    'Expected eight strictly increasing integer positions in the replay range');

  const hash = createHash('sha256').update(server_seed, 'utf8').digest('hex');
  assert(hash === server_seed_hash, 'Server seed does not match the supplied hash');
  const highest = new Set();
  for (let nonce = 1; nonce <= positions; nonce++) {
    if (diceTicket(server_seed, client_seed, nonce) === 9999) highest.add(nonce);
  }
  assert(highest.size === 15, 'Unexpected count of 99.99 rolls in player replay');
  assert(nonces.every(nonce => highest.has(nonce)), 'Selected positions did not all yield 99.99');
  console.log('PASS  Server seed matches the supplied hash. Of 98,479 replay positions, 15 yield 99.99, including all eight selected positions.');
}

const N = 10000;
const WORDS = 1n << 32n;
const CYCLES = WORDS / BigInt(N);
const EXTRA = Number(WORDS % BigInt(N));

// Count the 32-bit words mapping to tickets strictly below x. Each complete
// cycle contributes x words. The final partial cycle covers [0, EXTRA).
function below(x) {
  assert(Number.isInteger(x) && x >= 0 && x <= N);
  return CYCLES * BigInt(x) + BigInt(Math.min(x, EXTRA));
}

// Disjoint half-open intervals in integer hundredths. No ticket enumeration.
function count(intervals) {
  let winners = 0, weight = 0n, last = 0;
  for (const [start, end] of intervals) {
    assert(last <= start && start <= end, 'Invalid or overlapping intervals');
    winners += end - start;
    weight += below(end) - below(start);
    last = end;
  }
  return { winners, weight };
}

// Gross price = 100 / (1.01 * quoted percentage), where 1 ticket = 0.01%.
// The RTP numerator and denominator are reduced before any rounding.
function rtp(weight, priced) {
  const num = weight * 1000000n;
  const den = WORDS * 101n * BigInt(priced);
  let a = num, b = den;
  while (b) [a, b] = [b, a % b];
  return [num / a, den / a];
}

function fixed(num, den, places) {
  // All reported quantities are nonnegative. Round half up exactly once.
  assert(num >= 0n && den > 0n);
  const scale = 10n ** BigInt(places);
  const units = (2n * num * scale + den) / (2n * den);
  return String(units / scale) + '.' + String(units % scale).padStart(places, '0');
}

function checkTargets() {
  const data = rows('analysis/targets.csv',
    'mode,target,priced,winners,weight,rtp_num,rtp_den,rtp_pct,house_edge_pct,loss_per_1000', 19600);
  let i = 0;
  for (const [mode, first, last] of [['Over', 200, 9999], ['Under', 1, 9800]]) {
    const over = mode === 'Over';
    for (let t = first; t <= last; t++) {
      const priced = over ? N - t : t;
      const { winners, weight } = count([over ? [t + 1, N] : [0, t]]);
      assert.equal(winners, priced - (over ? 1 : 0));
      const [n, d] = rtp(weight, priced);
      const expected = [
        mode, t, priced, winners, weight, n, d,
        fixed(100n * n, d, 6), fixed(100n * (d - n), d, 6), fixed(1000n * (d - n), d, 2),
      ];
      assert.equal(data[i], expected.join(','), 'analysis/targets.csv line ' + (i + 2));
      i++;
    }
  }
  assert.equal(i, data.length);
  console.log('PASS  19,600 target rows, including exact return fractions and rounded losses');
}

function checkRanges() {
  // Mask bits 0 through 3 include, respectively, lo1, hi1, lo2, hi2.
  // Every mask is a scenario. Its presence in this table is not evidence
  // that the operator paid any particular boundary.
  const ranges = [
    ['Between', 2000, 6950, -1, -1, [2000]], ['Between', 4000, 6000, -1, -1, [6000]],
    ['Outside', 4000, 6000, -1, -1, [6000]], ['DoubleBetween', 2000, 4000, 6000, 8000, [6000, 8000]],
    ['Between', 4999, 5001, -1, -1, []], ['Outside', 1, 9999, -1, -1, []],
    ['DoubleBetween', 2000, 2002, 6000, 6002, []],
  ];
  const expected = [], observations = [];
  for (const [mode, a, b, c, d, losses] of ranges) {
    const outside = mode === 'Outside', double = mode === 'DoubleBetween';
    const priced = outside ? N - (b - a) : (b - a) + (d - c);
    for (const loss of losses) {
      observations.push([mode, a, b, c, d, priced, loss, 'observed_limit']);
    }
    if (!losses.length) observations.push([mode, a, b, c, d, priced, '', 'accepted_setting']);
    const compatibleCounts = [];
    for (let mask = 0; mask < (double ? 16 : 4); mask++) {
      const [lo1, hi1, lo2, hi2] = [0, 1, 2, 3].map(bit => (mask >> bit) & 1);
      const intervals = outside
        ? [[0, a + lo1], [b + 1 - hi1, N]]
        : [[a + 1 - lo1, b + hi1]];
      if (double) intervals.push([c + 1 - lo2, d + hi2]);
      const { winners, weight } = count(intervals);
      assert.equal(winners, priced - (double ? 2 : 1) + lo1 + hi1 + lo2 + hi2);
      const [num, den] = rtp(weight, priced);
      const matches = losses.every(loss => intervals.every(([lo, hi]) => loss < lo || loss >= hi));
      if (matches) compatibleCounts.push(winners);
      expected.push([mode, a, b, c, d, mask, priced, winners, weight, fixed(100n * num, den, 6), +matches]);
    }
    if (double && losses.length) assert.deepEqual(compatibleCounts, [3998, 3999, 3999, 4000]);
  }
  const tests = rows('raw/observations.csv',
    'mode,lo1,hi1,lo2,hi2,quoted_tickets,observed_loss,kind', 8);
  checkSet(tests, observations, 'raw/observations.csv');
  const data = rows('analysis/ranges.csv',
    'mode,lo1,hi1,lo2,hi2,mask,priced,winners,weight,rtp_pct,matches_observed_losses', 52);
  checkSet(data, expected, 'analysis/ranges.csv');
  // Constructed February 2022 examples only. No historical settlement assumed.
  // Adjacent endpoints leave no interior, while one paid end per interval
  // restores the number of winners reflected in the price.
  for (const pairs of [[[5000, 5001]], [[2000, 2001], [6000, 6001]]]) {
    const strict = pairs.map(([lo, hi]) => [lo + 1, hi]);
    assert.equal(count(strict).winners, 0);
    assert.equal(count(pairs).winners, pairs.length);
  }
  console.log('PASS  Five observed range limit losses, three accepted settings, 52 range scenarios and two historical examples');
}

function checkAccount() {
  const data = rows('raw/account-summary.csv',
    'mode,target,bets,staked_cents,wins,paid_cents,rolls_9999,ties', 4);
  checkSet(data, [
    ['Under', 'all', 49581, 25047450, 17, 31538772, 6, 6],
    ['Over', 9989, 2285, 1142500, 1, 450045, 0, 0],
    ['Over', 9998, 4587, 1624400, 1, 2475247, 1, 0],
    ['Over', 9999, 36029, 15875953, 0, 0, 8, 8],
  ], 'raw/account-summary.csv');
  let bets = 0n, stake = 0n, wins = 0n, paid = 0n, highest = 0n;
  let overBets = 0n, overWins = 0n, extra = 0n;
  const groups = new Map();
  for (const line of data) {
    const [mode, target, n, staked, won, amount, top, ties] = line.split(',');
    bets += BigInt(n);
    stake += BigInt(staked);
    wins += BigInt(won);
    paid += BigInt(amount);
    highest += BigInt(top);
    if (mode === 'Over') {
      const t = Number(target);
      groups.set(t, { bets: BigInt(n), stake: BigInt(staked), ties: BigInt(ties) });
      // Recover the unique strict target from the priced winner count.
      const priced = N - t;
      const proposed = (N - 1) - priced;
      const before = count([[t + 1, N]]);
      const after = count([[proposed + 1, N]]);
      assert.equal(after.winners, priced);
      assert.equal(after.winners - before.winners, 1);
      assert.equal(after.weight - before.weight, count([[t, t + 1]]).weight);
      overBets += BigInt(n);
      overWins += BigInt(won);
      extra += BigInt(ties);
    }
  }
  assert.deepEqual([bets, stake, wins, paid, highest], [92482n, 43690303n, 19n, 34464064n, 15n]);
  assert.equal(stake - paid, 9226239n);
  assert.deepEqual([overBets, overWins, extra], [42901n, 2n, 8n]);
  console.log('PASS  Published account summary, 92,482 bets and $92,262.39 net loss');
  return groups;
}

function checkPayments(extra) {
  const stakes = rows('raw/stakes.csv', 'stake_cents,count', 5);
  checkSet(stakes, [[432, 3], [783, 1], [700, 1], [200, 2], [315, 1]], 'raw/stakes.csv');
  const payments = rows('analysis/payments.csv', 'stake_cents,count,per_bet_cents,total_cents', 5);
  let bets = 0n, stake = 0n, gross = 0n;
  stakes.forEach((line, i) => {
    const [cents, quantity] = line.split(',').map(BigInt);
    // Original one-ticket price, dropping fractional cents on each bet.
    const perBet = cents * 1000000n / 101n;
    const subtotal = perBet * quantity;
    assert.equal(payments[i], [cents, quantity, perBet, subtotal].join(','),
      'analysis/payments.csv line ' + (i + 2));
    bets += quantity;
    stake += cents * quantity;
    gross += subtotal;
  });
  assert.equal(bets, extra);
  assert.deepEqual([bets, stake, gross], [8n, 3494n, 34594056n]);
  const summary = JSON.parse(read('analysis/summary.json'));
  assert.deepEqual(summary.proposal, {
    count: Number(bets), staked_cents: Number(stake), gross_cents: Number(gross),
  });
  console.log('PASS  Eight stakes totalling $34.94 and proposed gross payment of $345,940.56');
  return gross;
}

function checkConditional(groups, eightRolls) {
  const input = rows('raw/conditional.csv', 'mode,target,possible_gross_cents', 2);
  checkSet(input, [['Over', 9998, 8041582059], ['Over', 9989, 1028352825]], 'raw/conditional.csv');
  const output = rows('analysis/conditional.csv',
    'mode,target,bets,staked_cents,ties,possible_gross_cents,weight,words,conditional_floor_cents', 2);
  const floors = new Map();
  let lowerBets = 0n;
  input.forEach((line, i) => {
    const [mode, target, possible] = line.split(',');
    const t = Number(target), gross = BigInt(possible);
    const { bets, stake, ties } = groups.get(t);
    assert.equal(ties, 0n);
    // Check the aggregate against the unrounded price. Each individual
    // gross return loses less than one cent to truncation if no cap binds.
    const denominator = 101n * BigInt(N - t);
    const difference = stake * 1000000n - gross * denominator;
    assert(difference >= 0n && difference < bets * denominator);
    // Only the target itself is absent from the quoted winner count.
    const { weight } = count([[t, t + 1]]);
    const floor = (gross * weight + WORDS / 2n) / WORDS;
    assert.equal(output[i], [mode, t, bets, stake, ties, gross, weight, WORDS, floor].join(','),
      'analysis/conditional.csv line ' + (i + 2));
    lowerBets += bets;
    floors.set(t, floor);
  });
  const additional = floors.get(9998) + floors.get(9989);
  const stakeFloor = groups.get(9999).stake;
  const total = (eightRolls > stakeFloor ? eightRolls : stakeFloor) + additional;
  assert.deepEqual([lowerBets, floors.get(9998), floors.get(9989), additional, total],
    [6872n, 804157n, 102835n, 906992n, 35501048n]);
  const summary = JSON.parse(read('analysis/summary.json'));
  assert.deepEqual(summary.conditional, {
    assumption: 'If ties lost on Over 99.98 and 99.89, with no binding caps or prior credits.',
    bets: Number(lowerBets), over_99_98_cents: Number(floors.get(9998)),
    over_99_89_cents: Number(floors.get(9989)), additional_cents: Number(additional),
    total_cents: Number(total),
  });
  console.log('PASS  Conditional floors of $8,041.57 and $1,028.35, adding $9,069.92 for a conditional total of $355,010.48');
}

checkExample();
checkPlayerReplay();
checkTargets();
checkRanges();
const groups = checkAccount();
const eightRolls = checkPayments(groups.get(9999).ties);
checkConditional(groups, eightRolls);
console.log('These checks verify calculations for the supplied inputs. Authenticating wagers and settlements requires original records.');
