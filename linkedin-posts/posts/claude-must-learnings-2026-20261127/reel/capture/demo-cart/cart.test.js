import { test } from 'node:test';
import assert from 'node:assert/strict';
import { total } from './cart.js';

test('total multiplies price by quantity', () => {
  const items = [{ price: 10, qty: 2 }, { price: 5, qty: 1 }];
  assert.equal(total(items), 25);
});

test('total applies the discount', () => {
  assert.equal(total([{ price: 20, qty: 1 }], 5), 15);
});
