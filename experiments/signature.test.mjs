import test from 'node:test';
import assert from 'node:assert/strict';
import {formatInvoice} from './arabic-localization.mjs';
import {appendMovement,balance} from './stock-ledger.mjs';
test('Arabic amounts use Arabic-Indic digits and a localized date',()=>{
  const x=formatInvoice(123450,new Date('2026-12-27T12:00:00Z'));
  assert.match(x.amount,/١/); assert.match(x.amount,/٢/); assert.ok(x.date.length>4);
});
test('invoice rejects unsafe and invalid values',()=>{
  assert.throws(()=>formatInvoice(-1,new Date()),RangeError);
  assert.throws(()=>formatInvoice(100,new Date('invalid')),TypeError);
});
test('movement history is immutable and reconciles',()=>{
  const first=appendMovement([],{id:'receive',delta:10});
  const second=appendMovement(first,{id:'out',delta:-3});
  const third=appendMovement(second,{id:'return',delta:1});
  assert.equal(balance(first),10); assert.equal(balance(third),8); assert.ok(Object.isFrozen(third));
  assert.ok(Object.isFrozen(third[0]));
});
test('negative stock, duplicate movement and invalid deltas reject',()=>{
  const x=appendMovement([],{id:'receive',delta:4});
  assert.throws(()=>appendMovement(x,{id:'too-much',delta:-5}),RangeError);
  assert.throws(()=>appendMovement(x,{id:'receive',delta:3}),/duplicate/);
  assert.throws(()=>appendMovement(x,{id:'bad',delta:0.5}),TypeError);
});
