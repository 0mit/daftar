// How a reader's language writes what a widget shows, and reads what a person types: its digits, its separators, its
// calendar, its direction and its words for today and its neighbours — each from the runtime's own CLDR data (Intl),
// never from a table kept here, so that no language, script, calendar or digit is privileged (manifesto: sibling).
// What CLDR does not hold — a widget's own sentences — is the one table here (`SAID`): English, the law's language,
// and every language a sentence has been written in; a sentence not yet written in the reader's language is said in
// English.
import { settings } from './settings.js';

const cache = new Map();
const once = (key, make) => { if (!cache.has(key)) cache.set(key, make()); return cache.get(key); };

// the reader's language: the option, the reader's own tag (with the keys they set), the garden's setting, the page's
// own, else the runtime's
export function langOf(o = {}) {
  if (o.lang) return o.lang;
  if (settings.locale) return settings.locale;
  if (settings.lang) return settings.lang;
  const page = typeof document !== 'undefined' && document.documentElement && document.documentElement.lang;
  return page || new Intl.DateTimeFormat().resolvedOptions().locale;
}

// A TAG WITH THE KEYS A FORMAT NEEDS (`ca`, `nu`, `hc`), the reader's other keys kept: composed by Intl.Locale, never
// by joining strings, so a tag that already carries a `-u-` extension is not given a second
export function tagWith(lang, k = {}) {
  const opt = {};
  if (k.ca) opt.calendar = k.ca;
  if (k.nu) opt.numberingSystem = k.nu;
  if (k.hc) opt.hourCycle = k.hc;
  try { return new Intl.Locale(lang, opt).toString(); } catch { return lang; }
}

// the numbering system a number is shown in: the option (`latn`, `arabext`, `arab`, `deva` …), else the language's own
export function digitsOf(o = {}) {
  if (o.digits) return o.digits;
  const lang = langOf(o);
  return once(`ns|${lang}`, () => new Intl.NumberFormat(lang).resolvedOptions().numberingSystem);
}

// the ten digits of a numbering system, 0 to 9, as CLDR writes them
export function glyphs(ns) {
  return once(`glyphs|${ns}`, () => {
    const nf = new Intl.NumberFormat(`en-u-nu-${ns}`, {useGrouping: false});
    return Array.from({length: 10}, (_, d) => nf.format(d));
  });
}

// ASCII digits written in a numbering system
export const inDigits = (s, ns) => ns === 'latn' ? String(s) : String(s).replace(/[0-9]/g, d => glyphs(ns)[d]);

// a language's grouping and decimal separators, in the numbering system shown
export function separators(o = {}) {
  const lang = langOf(o), ns = digitsOf(o);
  return once(`sep|${lang}|${ns}`, () => {
    const parts = new Intl.NumberFormat(tagWith(lang, {nu: ns})).formatToParts(1234567.5);
    return {group: (parts.find(p => p.type === 'group') || {}).value || ',',
            decimal: (parts.find(p => p.type === 'decimal') || {}).value || '.'};
  });
}

// every decimal digit of every numbering system the runtime knows, mapped to ASCII: what a person types is read in
// whatever digits they type it in
const DIGIT = once('digits', () => {
  const map = new Map();
  const systems = typeof Intl.supportedValuesOf === 'function' ? Intl.supportedValuesOf('numberingSystem') : ['latn'];
  for (const ns of systems) {
    let g;
    try { g = glyphs(ns); } catch { continue; }
    if (g.every(c => [...c].length === 1)) g.forEach((c, d) => { if (!map.has(c)) map.set(c, String(d)); });
  }
  return map;
});
export const toAscii = s => [...String(s ?? '')].map(c => DIGIT.get(c) ?? c).join('');

// the calendar a day is shown in: the option, the reader's own (their tag's `ca`), the garden's setting, else the
// language's own (CLDR)
export function calendarOf(o = {}) {
  if (o.calendar) return o.calendar;
  if (!o.lang && settings.locale) {
    try { const c = new Intl.Locale(settings.locale).calendar; if (c) return c; } catch { /* a tag the runtime does not read */ }
  }
  if (settings.calendar) return settings.calendar;
  const lang = langOf(o);
  return once(`cal|${lang}`, () => new Intl.DateTimeFormat(lang).resolvedOptions().calendar);
}

// a language's direction, from CLDR's layout of its script
export function dirOf(lang) {
  if (!lang) return 'auto';
  return once(`dir|${lang}`, () => {
    try {
      const L = new Intl.Locale(lang);
      const info = typeof L.getTextInfo === 'function' ? L.getTextInfo() : L.textInfo;
      if (info && info.direction) return info.direction;
    } catch { /* a tag the runtime does not read: its direction is the text's own */ }
    return 'auto';
  });
}

// yesterday, today, tomorrow in the reader's language (CLDR's relative day names), or null for another day
export function relativeDay(diff, o = {}) {
  if (![-1, 0, 1].includes(diff)) return null;
  const lang = langOf(o);
  return once(`rel|${lang}|${diff}`, () => new Intl.RelativeTimeFormat(lang, {numeric: 'auto'}).format(diff, 'day'));
}

// THE WIDGETS' OWN SENTENCES, by key, in each language one has been written in. A value in a sentence is passed in
// `vars` and written by its widget's caller (a count in the reader's digits).
export const SAID = {
  required: {en: 'This is required.', fa: 'این بخش لازم است.'},
  'too-long': {en: 'At most {n} characters.', fa: 'حداکثر {n} نویسه.'},
  'number-group': {en: 'The thousands separator is out of place.', fa: 'جداکنندهٔ هزارگان سر جایش نیست.'},
  'number-form': {en: 'Write the number in digits, with at most one decimal separator.',
                  fa: 'عدد را با رقم و حداکثر یک ممیز بنویسید.'},
  'number-places': {en: 'At most {n} decimal places.', fa: 'حداکثر {n} رقم اعشار.'},
  'number-positive': {en: 'It must be more than zero.', fa: 'باید بزرگ‌تر از صفر باشد.'},
  rounded: {en: 'Shown to this currency’s places, rounded; exactly {exact}', fa: 'تا رقم‌های این ارز، گرد شده؛ دقیقاً {exact}'},
  uneven: {en: 'It does not come out even in this currency’s places: who takes the remainder is a clause of the agreement, not rounding.',
           fa: 'به رقم‌های اعشار این ارز سرراست نمی‌شود؛ اینکه باقی‌مانده با کیست را بند توافق می‌گوید، نه گرد کردن'},
  'day-required': {en: 'Write the day.', fa: 'تاریخ را بنویسید.'},
  'day-form': {en: 'Write the day as {example}, or as the law writes it, {written}.',
               fa: 'تاریخ را به شکل {example} بنویسید، یا آن‌طور که قانون می‌نویسد، {written}.'},
  'day-written': {en: 'In this calendar a day is taken as the law writes it: {written}.',
                  fa: 'در این تقویم، تاریخ را آن‌طور که قانون می‌نویسد بنویسید: {written}.'},
  'day-none': {en: 'There is no such day in this calendar.', fa: 'چنین روزی در این تقویم نیست.'},
  'time-required': {en: 'Write the time.', fa: 'ساعت را بنویسید.'},
  'time-form': {en: 'Write the time as {example}.', fa: 'ساعت را به شکل {example} بنویسید.'},
  'phone-form': {en: 'Write the number in digits (for example +90 532 123 45 67).',
                 fa: 'شماره را با رقم بنویسید (مثلاً +90 532 123 45 67).'},
  'email-form': {en: 'This is not a mail address.', fa: 'نشانی ایمیل درست نیست.'},
  'choose-one': {en: 'Choose one.', fa: 'یکی را انتخاب کنید.'},
  'not-listed': {en: 'This is not one of the list.', fa: 'این گزینه در فهرست نیست.'},
  // a repetition (recurrence.js) and a form's value (form.js)
  'rec-each': {en: 'each {level}', fa: 'هر {level}'},
  'rec-on': {en: 'on {places}', fa: '{places}'},
  'rec-at': {en: 'at {places}', fa: 'در {places}'},
  'rec-and': {en: ' and ', fa: ' و '},
  'rec-sep': {en: ', ', fa: '، '},
  'rec-every-nth': {en: 'every {n}th', fa: 'هر {n} بار یک بار'},
  'rec-every-units': {en: 'every {n}', fa: 'هر {n}'},
  'rec-from': {en: 'from {day}', fa: 'از {day}'},
  'rec-to': {en: 'until {day}', fa: 'تا {day}'},
  'rec-times': {en: '{n} times', fa: '{n} بار'},
  'rec-lasts': {en: 'each lasting {length}', fa: 'هر بار {length}'},
  'rec-closures': {en: 'with {n} days called off', fa: 'با {n} روز لغوشده'},
  'rec-level-day': {en: 'day', fa: 'روز'},
  'rec-level-week': {en: 'week', fa: 'هفته'},
  'rec-level-month': {en: 'month', fa: 'ماه'},
  'rec-level-year': {en: 'year', fa: 'سال'},
  'rec-each-label': {en: 'each', fa: 'هر'},
  'rec-places-label': {en: 'on', fa: 'در'},
  'rec-from-label': {en: 'from', fa: 'از'},
  'rec-to-label': {en: 'until', fa: 'تا'},
  'rec-times-label': {en: 'times', fa: 'چند بار'},
  'rec-lasts-label': {en: 'each lasting', fa: 'هر بار به مدت'},
  'rec-level-required': {en: 'Choose how it repeats.', fa: 'بگویید چگونه تکرار می‌شود.'},
  'rec-no-system': {en: 'No calendar here counts by {level}.', fa: 'هیچ تقویمی در اینجا {level} را نمی‌شمارد.'},
  'rec-place-form': {en: 'A place in the cell is written as its calendar writes it ({ex}, or {lo} to {hi} for the days of a week).',
                     fa: 'جای هر بار همان‌طور نوشته می‌شود که تقویمش می‌نویسد ({ex}، یا {lo} تا {hi} برای روزهای هفته).'},
  'rec-times-form': {en: 'How many times: a whole number.', fa: 'چند بار: یک عدد درست.'},
  'rec-lasts-form': {en: 'How long each lasts: a number and its unit.', fa: 'مدت هر بار: یک عدد و یکایش.'},
  'form-more': {en: 'more', fa: 'بیشتر'},
  'form-one-of': {en: 'Say one of {keys}.', fa: 'یکی از {keys} را بگویید.'},
  'form-amount': {en: 'An amount is its number and its unit, together.', fa: 'مبلغ یعنی عدد و یکایش، با هم.'},
  'form-length': {en: 'A length of time is a whole number and its unit.', fa: 'مدت یعنی یک عدد درست و یکایش.'},
  // the archetypes engraved from readings (view_queue.js, view_timeline.js, view_flows.js, view_sheet.js)
  'queue-decision': {en: 'Decisions', fa: 'تصمیم‌ها'},
  'queue-case': {en: 'Cases at a step', fa: 'پرونده‌ها در یک گام'},
  'queue-obligation': {en: 'Falling due', fa: 'سررسیدها'},
  'queue-health': {en: 'Failing', fa: 'خرابی‌ها'},
  'queue-expectation': {en: 'Expected, and not so', fa: 'انتظار می‌رود و چنین نیست'},
  'queue-session': {en: 'Open sessions', fa: 'نشست‌های باز'},
  'queue-empty': {en: 'Nothing waits for you.', fa: 'چیزی در انتظار شما نیست.'},
  'queue-overdue': {en: 'past its usual time', fa: 'از زمان معمولش گذشته'},
  'lead-case': {en: 'waits at \u201c{step}\u201d', fa: 'در گام «{step}» منتظر است'},
  'lead-due': {en: '{what} — falls due', fa: '{what} — موعدش می‌رسد'},
  'lead-due-past': {en: '{what} — fell due', fa: '{what} — موعدش گذشته است'},
  'lead-clause': {en: 'a clause', fa: 'یک بند'},
  'lead-owed': {en: '{what} — {by} is to pay you', fa: '{what} — {by} باید به شما بپردازد'},
  'lead-owed-past': {en: '{what} — {by} was to pay you', fa: '{what} — موعد پرداخت {by} به شما گذشته است'},
  'lead-decision': {en: 'a decision only you may take (class {cls})', fa: 'تصمیمی که فقط با شماست (ردهٔ {cls})'},
  'lead-health': {en: 'failing: {as}', fa: 'خرابی: {as}'},
  'lead-expectation': {en: '{n} not as expected', fa: '{n} مورد خلاف انتظار'},
  'lead-expectation-more': {en: '{n} more', fa: '{n} مورد دیگر'},
  'lead-expectation-answer': {en: 'Told, and never refused. Your own word answers one by its name: it is met, it is repaired, or it stays as it is.',
    fa: 'فقط گفته می‌شود و چیزی را رد نمی‌کند. سخن خود شما هر مورد را با نامش پاسخ می‌دهد: برآورده شد، درست شد، یا همین‌گونه بماند.'},
  'lead-session': {en: 'an agent\u2019s session is open: {ahead} commit(s) not yet in the main copy', fa: 'نشست یک عامل باز مانده است: {ahead} ثبت هنوز در نسخهٔ اصلی نیست'},
  'timeline-week': {en: 'Week', fa: 'هفته'},
  'timeline-month': {en: 'Month', fa: 'ماه'},
  'timeline-list': {en: 'List', fa: 'فهرست'},
  'timeline-empty': {en: 'Nothing falls in this span.', fa: 'در این بازه چیزی نیست.'},
  'timeline-beyond': {en: 'beyond the span this page reads', fa: 'بیرون از بازه‌ای که این صفحه می‌خواند'},
  'timeline-nth': {en: '{i} of {n}', fa: '{i} از {n}'},
  'table-empty': {en: 'The reading holds nothing you may read.', fa: 'این خوانش چیزی ندارد که شما بتوانید بخوانید.'},
  // the archetype `course` (view_course.js): the one way a course is drawn
  'course-empty': {en: 'Nothing here is on its way anywhere.', fa: 'اینجا چیزی در راهی نیست.'},
  'course-steps': {en: 'Its steps', fa: 'گام‌هایش'},
  'course-not-begun': {en: 'not begun', fa: 'آغاز نشده'},
  'course-clause': {en: 'clause {what}', fa: 'بند {what}'},
  'course-need': {en: 'need {what}', fa: 'نیاز {what}'},
  'course-debt': {en: 'a debt, no day said', fa: 'بدهی، روزی گفته نشده'},
  'course-due': {en: 'falls due', fa: 'سررسید'},
  'course-who': {en: 'with {who}', fa: 'با {who}'},
  'course-needs': {en: '{met} of {all} needs met, {blocking} blocking', fa: '{met} از {all} نیاز برآورده، {blocking} بازدارنده'},
  'sheet-stands': {en: 'Where it stands', fa: 'کجا ایستاده است'},
  'chart-empty': {en: 'These books hold nothing yet.', fa: 'این دفتر هنوز چیزی ندارد.'},
  'chart-total': {en: 'Total', fa: 'جمع'},
  'chart-ledger': {en: 'Ledger', fa: 'دفتر معین'},
  'chart-day': {en: 'Day', fa: 'تاریخ'},
  'chart-what': {en: 'Of', fa: 'شرح'},
  'chart-opening': {en: 'Opening', fa: 'مانده اول دوره'},
  'chart-debit': {en: 'Debit', fa: 'بدهکار'},
  'chart-credit': {en: 'Credit', fa: 'بستانکار'},
  'chart-balance': {en: 'Balance', fa: 'مانده'},
  'chart-hidden': {en: 'a record you may not read', fa: 'سندی که شما نمی‌توانید بخوانید'},
  'chart-unbalanced': {en: 'The debits and credits do not agree: the books hold something not yet read whole.',
                       fa: 'جمع بدهکار و بستانکار برابر نیست: چیزی در دفتر هنوز کامل خوانده نشده است.'},
  'chart-period': {en: 'from {from} to {to}', fa: 'از {from} تا {to}'},
  'chart-through': {en: 'through {to}', fa: 'تا {to}'},
  'chart-person': {en: 'Person', fa: 'شخص'},
  'chart-disagree': {en: 'For {party}, the books read {books} and the agreements {agreements}: one of them lacks something.',
    fa: 'برای {party}، دفتر حساب {books} می‌خواند و توافق‌ها {agreements}: یکی از آن دو چیزی کم دارد.'},
  'chart-nobody': {en: 'no one named', fa: 'بدون شخص'},
  'chart-nobody-note': {en: 'Lines in this account that name no one: book each to the person it is with.',
    fa: 'ردیف‌هایی از این حساب که شخصی را نام نمی‌برند: هر کدام را به شخصی که با او است بنشانید.'},
  'why-share': {en: "{party}'s share", fa: 'سهم {party}'},
  'why-paid': {en: 'paid by {party}', fa: 'پرداخت {party}'},
  'why-owed': {en: 'owed back to {party}', fa: 'بدهی به {party}'},
  'why-settles': {en: 'settled with {party}', fa: 'تسویه با {party}'},
  'why-asked-owed': {en: 'due to {party}', fa: 'موعد پرداخت به {party}'},
  'why-asked-owing': {en: 'due from {party}', fa: 'موعد دریافت از {party}'},
  'account-owes-you': {en: '{party} owes you {amount}', fa: '{party} {amount} به شما بدهکار است'},
  'account-owes': {en: '{party} owes {entity} {amount}', fa: '{party} {amount} به {entity} بدهکار است'},
  'account-you-owe': {en: 'You owe {party} {amount}', fa: 'شما {amount} به {party} بدهکارید'},
  'account-entity-owes': {en: '{entity} owes {party} {amount}', fa: '{entity} {amount} به {party} بدهکار است'},
  'account-settled': {en: "{party}'s account is settled", fa: 'حساب {party} صاف است'},
  'account-lines': {en: 'Its lines', fa: 'ردیف‌ها'},
  'account-none': {en: 'Nothing in the books with them.', fa: 'در دفتر حسابی با این شخص نیست.'},
  'flows-empty': {en: 'Nobody owes anybody.', fa: 'کسی به کسی بدهکار نیست.'},
  'flows-partial': {en: 'Partial: something an agreement holds was not read, so this is not the whole of what is owed.',
                    fa: 'ناقص: چیزی از یک توافق خوانده نشد، پس این همهٔ بدهی‌ها نیست.'},
  'flows-someone': {en: 'someone', fa: 'کسی'},
  'flows-here': {en: 'this garden', fa: 'همین دفتر'},
  'flows-garden': {en: 'another garden', fa: 'دفتری دیگر'},
  'flows-garden-n': {en: 'another garden ({n})', fa: 'دفتری دیگر ({n})'},
  'flows-owes': {en: '{from} owes {to}', fa: '{from} به {to} بدهکار است'},
  'flows-went': {en: 'went from {from} to {to}', fa: 'از {from} به {to} رفت'},
  'sheet-edit': {en: 'Edit', fa: 'ویرایش'},
  'sheet-save': {en: 'Save', fa: 'ذخیره'},
  'sheet-cancel': {en: 'Cancel', fa: 'انصراف'},
  'sheet-close': {en: 'Close', fa: 'بستن'},
  'sheet-add': {en: 'Add', fa: 'افزودن'},
  'sheet-remove': {en: 'Remove', fa: 'حذف'},
  'sheet-held': {en: 'held off git, on this machine only', fa: 'بیرون از گیت، فقط روی همین دستگاه'},
  'sheet-kept-on': {en: 'kept on {host}, and shown only there', fa: 'روی {host} نگه داشته می‌شود و فقط همان‌جا دیده می‌شود'},
  'sheet-kept-off': {en: 'kept off git, on a machine this page does not name', fa: 'بیرون از گیت، روی دستگاهی که این صفحه نامش را نمی‌برد'},
  'sheet-default': {en: 'the law’s default: {says}', fa: 'پیش‌فرض قانون: {says}'},
  'sheet-said-by': {en: 'said by {who}, {at}', fa: 'گفتهٔ {who}، {at}'},
  'shares-from-agreement': {en: 'as the agreement shares it', fa: 'به سهم‌های توافق'},
  'shares-default': {en: 'whoever paid bears it, alone', fa: 'پرداخت‌کننده، به‌تنهایی'},
  'shares-part': {en: 'Their part', fa: 'سهم از کل'},
  'shares-owes': {en: '{from} owes {to} {amount}', fa: '{from} {amount} به {to} بدهکار است'},
  'known-say': {en: 'said by {by}', fa: 'گفتهٔ {by}'},
  'known-read': {en: 'read by {by}', fa: 'خواندهٔ {by}'},
  'known-derive': {en: 'derived by {by}', fa: 'برگرفتهٔ {by}'},
  'known-make': {en: 'made by {by}', fa: 'ساختهٔ {by}'},
  'sheet-saved': {en: 'Saved.', fa: 'ذخیره شد.'},
  'sheet-refused': {en: 'Refused — nothing was kept.', fa: 'رد شد — چیزی نگه داشته نشد.'},
  'sheet-new': {en: 'New', fa: 'تازه'},
  'sheet-new-kind': {en: 'New {kind}', fa: 'افزودن {kind}'},
  'sheet-unknown': {en: 'not yet known', fa: 'هنوز معلوم نیست'},
  'sheet-contact': {en: 'How to reach them', fa: 'نشانی و تماس'},
  // a run started from a sheet: its inputs, the plan it would apply, a person's ratification of it
  'act-start': {en: 'Start', fa: 'آغاز'},
  'act-reason': {en: 'Why', fa: 'چرا'},
  'act-plan': {en: 'What it would do — nothing is changed until it is ratified', fa: 'آنچه انجام می‌دهد — تا تأیید نشود چیزی تغییر نمی‌کند'},
  'act-ratify': {en: 'Ratify and run', fa: 'تأیید و اجرا'},
  'act-decline': {en: 'Decline', fa: 'رد'},
  'act-waits': {en: 'It waits at: {at}', fa: 'منتظر می‌ماند در: {at}'},
  'act-refused': {en: 'Refused — nothing was changed.', fa: 'پذیرفته نشد — چیزی تغییر نکرد.'},
  'act-file-unread': {en: 'The file could not be read — nothing was started.', fa: 'پرونده خوانده نشد — چیزی آغاز نشد.'},
  // the fields of a contact as bin/held.py `person` keeps them, and a record held off git made from a sheet
  'held-name': {en: 'Name', fa: 'نام'},
  'held-phone': {en: 'Phone', fa: 'تلفن'},
  'held-email': {en: 'E-mail', fa: 'ایمیل'},
  'sheet-held-new': {en: 'none yet: what is written here is held off git, on this machine only',
                     fa: 'هنوز چیزی نیست: آنچه اینجا نوشته شود بیرون از گیت و فقط روی همین دستگاه نگه داشته می‌شود'},
  'sheet-details': {en: 'Kept whole', fa: 'نگه‌داشته‌شده به همان شکل'},
  'sheet-details-kept': {en: 'What fits no verb yet, kept as it was written until a verb says it: read here, changed where it was written.',
                         fa: 'آنچه هنوز در هیچ فعلی نمی‌گنجد، همان‌طور که نوشته شده نگه داشته می‌شود تا فعلی آن را بگوید: اینجا خوانده می‌شود و همان‌جا که نوشته شده تغییر می‌کند.'},
  'sheet-tags-sep': {en: ', ', fa: '، '},
  'sheet-self': {en: 'this one', fa: 'همین'},
  'sheet-more': {en: 'more', fa: 'بیشتر'},
  'sheet-ended': {en: 'ended: {n}', fa: 'پایان‌یافته: {n}'},
  'sheet-ended-on': {en: 'until', fa: 'تا'},
  'sheet-still': {en: 'still holds', fa: 'هنوز برقرار است'},
  'sheet-step-needed': {en: 'Choose the step it moves to.', fa: 'مرحله‌ای را که به آن می‌رود برگزینید.'},
  'being-opaque': {en: 'a person whose name is kept off git', fa: 'فردی که نامش بیرون از گیت است'},
  'being-theone': {en: 'the One', fa: 'آفریدگار'},
  'prefs-title': {en: 'How you read', fa: 'شیوهٔ خواندن شما'},
  'prefs-open': {en: 'How you read', fa: 'شیوهٔ خواندن'},
  'prefs-lang': {en: 'Language', fa: 'زبان'},
  'prefs-ca': {en: 'Calendar', fa: 'تقویم'},
  'prefs-nu': {en: 'Digits', fa: 'رقم‌ها'},
  'prefs-hc': {en: 'Hours', fa: 'ساعت'},
  'prefs-fw': {en: 'First day of the week', fa: 'نخستین روز هفته'},
  'prefs-tz': {en: 'Time zone of moments', fa: 'منطقهٔ زمانیِ نمایش'},
  'prefs-date': {en: 'How a day is written', fa: 'شیوهٔ نوشتن روز'},
  'prefs-currency': {en: 'How a currency is named', fa: 'نام‌بردن از ارز'},
  'prefs-default': {en: 'your language\u2019s own ({x})', fa: 'پیش‌فرض زبان ({x})'},
  'prefs-garden-zone': {en: 'the garden\u2019s ({x})', fa: 'منطقهٔ دفتر ({x})'},
  'prefs-save': {en: 'Save', fa: 'ذخیره'},
  'prefs-cancel': {en: 'Cancel', fa: 'انصراف'},
  'prefs-saved': {en: 'Saved — only for you.', fa: 'ذخیره شد — فقط برای شما.'},
  'prefs-bad': {en: 'That is no language tag: {why}', fa: 'این برچسب زبان درست نیست: {why}'},
  'sheet-required': {en: 'required', fa: 'لازم'},
  'sheet-copy': {en: 'A copy of the page, read only: a being is changed where its garden is served.',
                 fa: 'نسخه‌ای فقط‌خواندنی از صفحه: هر چیز همان‌جا تغییر می‌کند که باغش خدمت‌دهی می‌شود.'},
  'sheet-none': {en: 'This page names no facts of a {kind}.', fa: 'این صفحه هیچ واقعیتی از یک {kind} را نام نمی‌برد.'},
  // a place (place.js)
  'place-near': {en: 'Near me', fa: 'نزدیک من', tr: 'Yakınımda'},
  'place-own': {en: 'in this garden', fa: 'در همین باغ', tr: 'bu bahçede'},
  'place-here': {en: 'on this machine', fa: 'روی همین دستگاه', tr: 'bu makinede'},
  'place-far': {en: 'from a place service', fa: 'از یک خدمت جای‌یابی', tr: 'bir yer hizmetinden'},
  'place-none': {en: 'No place found.', fa: 'جایی پیدا نشد.', tr: 'Yer bulunamadı.'},
  'place-sealed': {en: 'Looked up on this machine only: where a person will be is never sent.',
                   fa: 'فقط روی همین دستگاه جست‌وجو می‌شود: اینکه کسی کجا خواهد بود هرگز فرستاده نمی‌شود.',
                   tr: 'Yalnızca bu makinede aranır: birinin nerede olacağı asla gönderilmez.'},
  'place-bare': {en: 'A coordinate is never bare: choose a place, or write it with its system, as {example}.',
                 fa: 'مختصات هرگز بی‌دستگاه نیست: جایی را انتخاب کنید، یا آن را با دستگاهش بنویسید، مانند {example}.',
                 tr: 'Bir koordinat asla çıplak değildir: bir yer seçin ya da onu sistemiyle yazın, örneğin {example}.'},
  'place-pick': {en: 'Choose a place from the list, or write a position with its system.',
                 fa: 'جایی را از فهرست انتخاب کنید، یا موقعیتی را با دستگاهش بنویسید.',
                 tr: 'Listeden bir yer seçin ya da bir konumu sistemiyle yazın.'},
  'place-nowhere': {en: 'This place says no coordinate: choose another, or write its position.',
                    fa: 'این جا مختصاتی ندارد: جای دیگری را انتخاب کنید، یا موقعیتش را بنویسید.',
                    tr: 'Bu yerin koordinatı yok: başka birini seçin ya da konumunu yazın.'},
};
export function say(key, o = {}, vars = {}) {
  const row = SAID[key] || {};
  const lang = langOf(o), base = String(lang).split('-')[0];
  const s = row[lang] ?? row[base] ?? row.en ?? key;
  return s.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? String(vars[k]) : m));
}
