/* Client-side search over search-index.json (regenerate with tools/build-search-index.py). */
(function () {
  var input = document.getElementById('q');
  var status = document.getElementById('search-status');
  var list = document.getElementById('search-results');
  var pages = [];

  // Fold case and accents one UTF-16 unit at a time, so folded and original
  // strings keep identical lengths and match positions map straight back.
  function fold(s) {
    var out = '';
    for (var i = 0; i < s.length; i++) {
      out += s[i].normalize('NFD')[0].toLowerCase()[0];
    }
    return out;
  }

  function esc(s) {
    return s.replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  function count(hay, term) {
    var n = 0, i = hay.indexOf(term);
    while (i !== -1 && n < 20) { n++; i = hay.indexOf(term, i + term.length); }
    return n;
  }

  // Wrap every occurrence of any term in <mark>, escaping the rest.
  function highlight(orig, terms) {
    var f = fold(orig), ranges = [];
    terms.forEach(function (t) {
      var i = f.indexOf(t);
      while (i !== -1) { ranges.push([i, i + t.length]); i = f.indexOf(t, i + t.length); }
    });
    ranges.sort(function (a, b) { return a[0] - b[0]; });
    var html = '', pos = 0;
    ranges.forEach(function (r) {
      if (r[0] < pos) return;
      html += esc(orig.slice(pos, r[0])) + '<mark>' + esc(orig.slice(r[0], r[1])) + '</mark>';
      pos = r[1];
    });
    return html + esc(orig.slice(pos));
  }

  function snippet(p, terms) {
    var at = -1;
    terms.forEach(function (t) {
      var i = p.fText.indexOf(t);
      if (i !== -1 && (at === -1 || i < at)) at = i;
    });
    if (at === -1) return highlight(p.text.slice(0, 180), terms) + (p.text.length > 180 ? '…' : '');
    var start = Math.max(0, at - 80), end = Math.min(p.text.length, at + 140);
    while (start > 0 && p.text[start - 1] !== ' ') start--;
    while (end < p.text.length && p.text[end] !== ' ') end++;
    return (start > 0 ? '…' : '') + highlight(p.text.slice(start, end), terms) + (end < p.text.length ? '…' : '');
  }

  function search(q) {
    var terms = fold(q).split(/[^a-z0-9]+/).filter(function (t) { return t.length > 1; });
    if (!terms.length) return null;
    var hits = [];
    pages.forEach(function (p) {
      var score = 0;
      for (var k = 0; k < terms.length; k++) {
        var t = terms[k];
        var inTitle = p.fTitle.indexOf(t) !== -1;
        var inSub = p.fSub.indexOf(t) !== -1;
        var inHead = p.fHead.indexOf(t) !== -1;
        var n = count(p.fText, t);
        if (!inTitle && !inSub && !inHead && !n) return; // every term must appear
        score += (inTitle ? 60 : 0) + (p.fTitle === t ? 40 : 0) + (inSub ? 15 : 0) + (inHead ? 10 : 0) + n;
      }
      if (p.kind === 'Index') score -= 5;
      hits.push({ p: p, score: score, terms: terms });
    });
    hits.sort(function (a, b) { return b.score - a.score; });
    return hits;
  }

  function render() {
    var q = input.value.trim();
    var url = q ? '?q=' + encodeURIComponent(q) : location.pathname;
    history.replaceState(null, '', url);
    var hits = search(q);
    list.innerHTML = '';
    if (!hits) { status.textContent = pages.length + ' pages indexed. Type a name, a symbol or a theme.'; return; }
    status.textContent = hits.length ? hits.length + (hits.length === 1 ? ' page' : ' pages') + ' found' : 'Nothing found. Try a single word, or another spelling (Cronus or Kronos?).';
    hits.slice(0, 40).forEach(function (h) {
      var p = h.p;
      var heads = p.headings.filter(function (s) {
        var f = fold(s);
        return h.terms.some(function (t) { return f.indexOf(t) !== -1; });
      }).slice(0, 4);
      var li = document.createElement('li');
      li.className = 'search-result';
      li.innerHTML = '<a href="' + esc(p.url) + '">' +
        '<span class="search-kind">' + esc(p.kind) + '</span>' +
        '<span class="search-title">' + highlight(p.title, h.terms) + '</span>' +
        (p.subtitle ? '<span class="search-subtitle">' + highlight(p.subtitle, h.terms) + '</span>' : '') +
        '<span class="search-snippet">' + snippet(p, h.terms) + '</span>' +
        (heads.length ? '<span class="search-sections">Sections: ' + heads.map(function (s) { return highlight(s, h.terms); }).join(' · ') + '</span>' : '') +
        '</a>';
      list.appendChild(li);
    });
  }

  var timer;
  input.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(render, 120); });

  fetch('search-index.json')
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (data) {
      pages = data.map(function (p) {
        p.fTitle = fold(p.title);
        p.fSub = fold(p.subtitle || '');
        p.fHead = fold(p.headings.join(' | '));
        p.fText = fold(p.text);
        return p;
      });
      var q = new URLSearchParams(location.search).get('q');
      if (q) input.value = q;
      render();
    })
    .catch(function () {
      status.textContent = 'The search index could not be loaded. If you opened this file directly from disk, serve the folder instead (python3 -m http.server).';
    });
})();
