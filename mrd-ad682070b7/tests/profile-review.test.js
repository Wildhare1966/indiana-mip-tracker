// MIP-19: the gate between the model's reply and the operator's review.
// Run: node mrd-ad682070b7/tests/profile-review.test.js   (names and addresses here are invented)
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8').replace(/\r\n/g, '\n');
const between = (a, b) => { const i = html.indexOf(a), j = html.indexOf(b, i); assert(i > 0 && j > i, 'missing block: ' + a); return html.slice(i, j); };
const ctx = vm.createContext({ URL, console });
vm.runInContext(
  between('function esc(s) {', '// P52 B1') +
  between('function _today()', '// Drop the warm caches') +
  between('function _isSearchRedirect', 'function dismissMuniUpdateLog') +
  between('function _officialHosts', 'var MEMBER_SEARCH_CAVEAT') +
  between('// ── Update Profile: one member per click', 'function switchView') +
  between('function cleanProfileLink', 'async function fetchAndMergeMemberProfiles'), ctx);
const hosts = ['exampletown.in.gov'];
const g = { sources: [{ uri: 'https://vertexaisearch.cloud.google.com/grounding-api-redirect/x', title: 'exampletown.in.gov' }, { uri: 'https://news.example.com/a', title: 'news.example.com' }] };
const grade = (lines, opts) => ctx.gradeProfileReply([].concat(lines).join('\n'), hosts, g, opts);
let n = 0; const test = (name, fn) => { fn(); n++; console.log('ok  ' + name); };

test('a sourced fact is kept with its source and evidence date', () => {
  const r = grade('EMPLOYER | Engineer, Acme Works | 2026-03-02 | https://exampletown.in.gov/council');
  assert.equal(r.items.length, 1);
  assert.equal(r.items[0].evidence, '2026-03-02'); assert(r.items[0].official && r.items[0].inSearch);
});
test('no source, a search redirect and Ballotpedia are all left out', () => {
  const r = grade(['EMPLOYER | A | | none', 'BOARD_SEAT | B | | https://vertexaisearch.cloud.google.com/grounding-api-redirect/x', 'CIVIC_ORG | C | | https://ballotpedia.org/x']);
  assert.equal(r.items.length, 0); assert.equal(r.dropped.noSource, 3);
});
test('photo, INBiz, committee and disclosure need an official source', () => {
  const r = grade(['PHOTO | https://x.example.com/a.jpg | | https://news.example.com/a', 'INBIZ_ROLE | Acme LLC, member | | https://news.example.com/a',
    'CAMPAIGN_COMMITTEE | Friends of Test | | https://news.example.com/a', 'DISCLOSURE | CAN-12, 2026 | | https://news.example.com/a', 'INBIZ_ROLE | Beta LLC, manager | | https://inbiz.in.gov/x']);
  assert.equal(r.dropped.notOfficial, 4); assert.equal(r.items.length, 1);
});
test('Tier C is dropped and never reaches the review', () => {
  const bad = ['Married to Pat, two children', 'Member of First Baptist Church', 'Lives in Oak Ridge', 'Works from 123 N Main St', 'Call 317-555-0100', 'pat@example.com',
    'Outspoken conservative on growth', 'Age 54, Acme Works', 'Son of a former mayor', 'Pastor at Example Chapel'];
  const r = grade(bad.map(b => 'EMPLOYER | ' + b + ' | | https://exampletown.in.gov/a'));
  assert.equal(r.items.length, 0); assert.equal(r.dropped.tierC, bad.length);
  assert(!JSON.stringify(r).includes('Pat'));
});
test('ordinary public facts are not mistaken for Tier C', () => {
  const ok = ['Attorney, Smith and Sons LLP', 'Rotary Club, president 2024', 'Board of Zoning Appeals, 2020-2023', 'Realtor, Example Homes', 'Parks Board, 2019'];
  assert.equal(grade(ok.map(b => 'CIVIC_ORG | ' + b + ' | | https://exampletown.in.gov/a')).items.length, ok.length);
});
test('links must be on the right site; unknown fields are ignored', () => {
  const r = grade(['LINKEDIN | https://www.linkedin.com/in/test-person | | none', 'LINKEDIN | https://example.com/in/x | | https://example.com', 'FACEBOOK | javascript:alert(1) | | https://x.com', 'FAMILY | Two children | | https://exampletown.in.gov/a']);
  assert.equal(r.items.length, 1); assert.equal(r.dropped.badLink, 2); assert.equal(r.dropped.unknown, 1);
  assert.equal(r.items[0].inSearch, false);   // flagged: the model may have built it
});
test('a rejected or saved result does not come back', () => {
  const line = 'CIVIC_ORG | Rotary Club | | https://news.example.com/a';
  assert.equal(grade(line, { rejected: ['CIVIC_ORG|rotary club'] }).dropped.already, 1);
  assert.equal(grade(line, { isSaved: () => true }).items.length, 0);
});
test('Accept adds to a list field, replaces the employer, and refuses to overflow the cell', () => {
  const it = { field: 'CIVIC_ORG', value: 'Rotary Club', source: 'https://news.example.com/a', evidence: '2026-01-02' };
  assert.equal(ctx.profileAcceptPatch(it, { civic_affiliations: 'Parks Board' }).patch.civic_affiliations, 'Parks Board; Civic organization: Rotary Club (evidence 2026-01-02, https://news.example.com/a)');
  assert(ctx.profileAcceptPatch(it, { civic_affiliations: 'x'.repeat(1990) }).error);
  assert(!/Old job/.test(ctx.profileAcceptPatch({ ...it, field: 'EMPLOYER' }, { professional_background: 'Old job' }).patch.professional_background));
});
console.log(n + ' passed');
