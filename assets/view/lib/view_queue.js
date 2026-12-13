/* view_queue.js — the `queue` archetype: what waits for the reader, as bin/leads.py reads it (the server's reading,
   `view_engraved.py` `queue`), grouped by what each waits on — a decision, a case at a step, an obligation falling due, a
   failure, what is expected and not so, an open session — the most urgent first; each opens the sheet of the being it is about. Its order runs down
   the page (`axes: { block: ordinal }`). A classic script beside view_engraved.js, built only through safe.js. */
(function (root) {
  'use strict';
  var A = root.daftarArchetypes = root.daftarArchetypes || {};

  A.queue = function (el, data, t) {
    var h = t.h, w = t.w, leads = data.leads || [];
    if (!leads.length) { t.mount(el, h`<p class="eg-empty">${t.say('queue-empty')}</p>`); return; }
    // EACH LEAD SAID IN THE READER'S LANGUAGE, from what it is and what it is about (the widgets' sentences): a case by
    // its walk's own words for its step, a clause by its words and its day in the reader's calendar; bin/leads.py's
    // English `why` stays on the line as its title, for a lead of a kind no sentence names yet
    function said(x) {
      if (x.kind === 'case') return t.say('lead-case', {step: x.step_says || x.step});
      if (x.kind === 'obligation' && x.side === 'owed') {    // what another owes the reader, falling due
        return t.say(x.days != null && x.days < 0 ? 'lead-owed-past' : 'lead-owed', {what: x.what || t.say('lead-clause'),
          by: (x.owed_by_titles || []).join(t.say('sheet-tags-sep')) || t.say('flows-someone')});
      }
      if (x.kind === 'obligation') return t.say(x.days != null && x.days < 0 ? 'lead-due-past' : 'lead-due', {what: x.what || t.say('lead-clause')});
      if (x.kind === 'decision') return t.say('lead-decision', {cls: x['class'] || '—'});
      if (x.kind === 'health') return t.say('lead-health', {as: x.fails_as || ''});
      if (x.kind === 'session') return t.say('lead-session', {ahead: w.locale.inDigits(String(x.ahead || ''), w.locale.digitsOf({}))});
      return x.why;
    }
    // WHAT IS EXPECTED AND NOT SO (core 4.31): the expectation's own words, how many members it tells, and each of them —
    // the being it is said of, what is told, and the name a person's answer is of; past the first few, folded
    function member(m) {
      return h`<li class="eg-member" data-ref="${m.ref || ''}"><div class="eg-lead-about">${
        m.opens ? w.being.show(m.opens, m.title || m.opens, {action: 'open'}) : w.name.show(m.place || m.about || '')}</div>
        <div class="eg-lead-why">${w.text.show(m.what || '')}</div>${m.ref ? h`<code class="eg-ref" dir="ltr">${m.ref}</code>` : ''}</li>`;
    }
    function expected(x) {
      var ms = x.members || [], few = ms.slice(0, 5), rest = ms.slice(5);
      return h`<li class="eg-lead eg-expectation" data-kind="expectation" data-about="${x.about}">
        <div class="eg-lead-about">${w.name.show(x.about)} · ${t.say('lead-expectation', {n: w.number.count(x.count)})}</div>
        ${x.says ? h`<div class="eg-lead-why">${w.text.show(x.says)}</div>` : ''}
        <ol class="eg-leads eg-members">${few.map(member)}</ol>${rest.length ? h`<details class="eg-more eg-ended"><summary>${
          t.say('lead-expectation-more', {n: w.number.count(x.count - few.length)})}</summary><ol class="eg-leads eg-members">${rest.map(member)}</ol></details>` : ''}
        <div class="eg-lead-why">${t.say('lead-expectation-answer')}</div></li>`;
    }
    function one(x) {
      if (x.kind === 'expectation') return expected(x);
      var about = x.opens ? w.being.show(x.opens, x.title || x.opens, {action: 'open'}) : w.name.show(x.about);
      var day = x.day || x.due, when = day && w.moment.parse(String(day)) ? h` · ${w.moment.show(String(day), {style: 'long', relative: true})}`
        : x.since ? h` · ${w.moment.show(String(x.since), {style: 'long'})}` : '';
      return h`<li class="eg-lead eg-${x.kind}${x.overdue || (x.days != null && x.days < 0) ? ' eg-late' : ''}" data-kind="${x.kind}" data-about="${x.about}" title="${x.why || ''}">
        <div class="eg-lead-about">${about}${when}${x.overdue ? h` · <span class="eg-late-word">${t.say('queue-overdue')}</span>` : ''}</div>
        <div class="eg-lead-why">${w.text.show(said(x))}</div></li>`;
    }
    t.mount(el, h`${(data.groups || []).map(function (g) {
      return h`<section class="eg-group" data-group="${g}"><h4>${t.say('queue-' + g)}</h4><ol class="eg-leads">${
        leads.filter(function (x) { return x.kind === g; }).map(one)}</ol></section>`;
    })}`);
  };
})(typeof window !== 'undefined' ? window : this);
