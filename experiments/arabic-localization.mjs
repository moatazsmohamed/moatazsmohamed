// Isolated example: standard Intl, not a replacement for arabic-intl.
export function formatInvoice(cents, date) {
  if (!Number.isSafeInteger(cents) || cents < 0) throw new RangeError('non-negative safe integer required');
  if (!(date instanceof Date) || !Number.isFinite(date.getTime())) throw new TypeError('valid Date required');
  const money = new Intl.NumberFormat('ar-EG', {style:'currency', currency:'EGP', numberingSystem:'arab'});
  const day = new Intl.DateTimeFormat('ar-EG', {dateStyle:'medium', timeZone:'Africa/Cairo', calendar:'gregory'});
  return {amount:money.format(cents/100), date:day.format(date)};
}
