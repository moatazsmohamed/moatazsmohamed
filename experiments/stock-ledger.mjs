// An isolated, single-SKU ledger exercise; no database or product code.
export function appendMovement(ledger, movement) {
  if (!Array.isArray(ledger) || !movement || typeof movement.id !== 'string' || !movement.id ||
      !Number.isSafeInteger(movement.delta) || movement.delta === 0) throw new TypeError('invalid movement');
  if (ledger.some(row => row.id === movement.id)) throw new Error('duplicate movement');
  const next = balance(ledger) + movement.delta;
  if (!Number.isSafeInteger(next) || next < 0) throw new RangeError('invalid resulting balance');
  return Object.freeze([...ledger.map(row => Object.freeze({...row})),Object.freeze({id:movement.id,delta:movement.delta})]);
}
export function balance(ledger) {
  return ledger.reduce((sum,row)=>{
    if(!Number.isSafeInteger(row.delta) || !Number.isSafeInteger(sum+row.delta) || sum+row.delta<0) throw new RangeError('invalid ledger');
    return sum+row.delta;
  },0);
}
