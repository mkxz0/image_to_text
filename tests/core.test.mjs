import test from "node:test";
import assert from "node:assert/strict";
import { normalizeTable, profileTable, validatePlan, applyPlan, previewPlan, toSafeCsv } from "../src/dataclean-core.js";

const data = { headers:["name","age"], rows:[[" Alice ","20"],["Bob",""],[" Alice ","20"],["","30"]] };

test("normalizes and enforces dimensions and unique headers", () => {
  assert.deepEqual(normalizeTable(data).headers, ["name","age"]);
  assert.throws(()=>normalizeTable({headers:["x","x"],rows:[]}), /unique/);
  assert.throws(()=>normalizeTable({headers:["x"],rows:[["a","b"]]}), /width/);
});

test("profiles missing values, types, and duplicate rows", () => {
  const p = profileTable(data);
  assert.equal(p.duplicateRows, 1);
  assert.equal(p.columns[1].inferredType, "number");
  assert.equal(p.columns[1].empty, 1);
});

test("validates strict allowlisted plans and rejects arbitrary code/parameters", () => {
  assert.throws(()=>validatePlan({version:1,steps:[{op:"eval",code:"alert(1)"}]},data.headers), /Unsupported/);
  assert.throws(()=>validatePlan({version:1,steps:[{op:"trim",extra:true}]},data.headers), /Unexpected/);
  assert.throws(()=>validatePlan({version:1,steps:[{op:"uppercase",column:"missing"}]},data.headers), /Unknown column/);
});

test("applies deterministic operations and produces a preview", () => {
  const plan={version:1,steps:[{op:"trim"},{op:"remove_duplicates",columns:["name","age"]}]};
  const p=previewPlan(data,plan);
  assert.equal(p.after.rows,3);
  assert.equal(p.removedRows,1);
  assert.equal(p.result.rows[0][0],"Alice");
  assert.equal(applyPlan(data,{version:1,steps:[{op:"fill_empty",column:"age",value:"0"}]}).rows[1][1],"0");
});

test("CSV export neutralizes spreadsheet formulas", () => {
  const csv=toSafeCsv({headers:["value"],rows:[["=1+1"],["+SUM(A1:A2)"],["normal"]]});
  assert.match(csv, /"'=1\+1"/);
  assert.ok(csv.includes(String.raw`"'+SUM(A1:A2)"`));
});
