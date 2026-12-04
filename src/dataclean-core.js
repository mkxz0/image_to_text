/**
 * DataClean deterministic browser core.
 * No eval, dynamic code execution, network access, or implicit file uploads.
 */
export const LIMITS = Object.freeze({ maxRows: 250000, maxColumns: 500, maxCellChars: 1000000, maxPlanSteps: 20 });

export const OPERATION_CATALOG = Object.freeze({
  trim: { params: [], description: "Trim leading and trailing whitespace in all cells" },
  remove_empty_rows: { params: [], description: "Remove rows whose cells are all empty" },
  remove_duplicates: { params: ["columns"], description: "Remove duplicate rows" },
  lowercase: { params: ["column"], description: "Convert a column to lowercase" },
  uppercase: { params: ["column"], description: "Convert a column to uppercase" },
  sort: { params: ["column", "direction"], description: "Sort rows by a column" },
  replace: { params: ["column", "search", "replacement"], description: "Replace literal text in a column" },
  drop_column: { params: ["column"], description: "Remove a column" },
  fill_empty: { params: ["column", "value"], description: "Fill empty cells in a column" }
});

const own = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
const empty = v => v === null || v === undefined || String(v).trim() === "";
const copyTable = t => ({ headers: [...t.headers], rows: t.rows.map(r => [...r]) });

export function normalizeTable(input, options = {}) {
  if (!input || !Array.isArray(input.headers) || !Array.isArray(input.rows)) throw new TypeError("Expected headers and rows arrays");
  const maxRows = options.maxRows ?? LIMITS.maxRows;
  const maxColumns = options.maxColumns ?? LIMITS.maxColumns;
  if (input.headers.length > maxColumns || input.rows.length > maxRows) throw new RangeError("Dataset exceeds configured limits");
  const headers = input.headers.map((h, i) => String(h ?? "").trim() || `column_${i + 1}`);
  if (new Set(headers).size !== headers.length) throw new TypeError("Column names must be unique");
  const rows = input.rows.map((row, ri) => {
    if (!Array.isArray(row) || row.length !== headers.length) throw new TypeError(`Invalid row width at row ${ri + 1}`);
    return row.map(v => {
      if (v !== null && typeof v === "object") return JSON.stringify(v);
      const s = v == null ? "" : String(v);
      if (s.length > LIMITS.maxCellChars) throw new RangeError("Cell exceeds maximum length");
      return s;
    });
  });
  return { headers, rows };
}

export function profileTable(input) {
  const table = normalizeTable(input);
  const columns = table.headers.map((name, index) => {
    const values = table.rows.map(r => r[index]);
    const nonEmpty = values.filter(v => !empty(v));
    const numeric = nonEmpty.filter(v => Number.isFinite(Number(v))).length;
    const dates = nonEmpty.filter(v => !Number.isNaN(Date.parse(v))).length;
    const unique = new Set(nonEmpty).size;
    const counts = new Map();
    for (const v of nonEmpty) counts.set(v, (counts.get(v) || 0) + 1);
    const top = [...counts].sort((a,b) => b[1]-a[1]).slice(0,3).map(([value,count])=>({value,count}));
    return {
      name, index, total: values.length, empty: values.length - nonEmpty.length,
      emptyRatio: values.length ? (values.length - nonEmpty.length) / values.length : 0,
      unique, duplicateRatio: nonEmpty.length ? 1 - unique / nonEmpty.length : 0,
      inferredType: !nonEmpty.length ? "empty" : numeric === nonEmpty.length ? "number" : dates === nonEmpty.length ? "date" : "text",
      top
    };
  });
  const signatures = new Set(table.rows.map(r => JSON.stringify(r)));
  return { rowCount: table.rows.length, columnCount: table.headers.length, duplicateRows: table.rows.length - signatures.size, columns };
}

/** Accepts a JSON object only. Callers must parse model output before validation. */
export function validatePlan(plan, headers) {
  if (!plan || typeof plan !== "object" || Array.isArray(plan) || plan.version !== 1 || !Array.isArray(plan.steps)) {
    throw new TypeError("Plan must be a version 1 object with a steps array");
  }
  if (plan.steps.length > LIMITS.maxPlanSteps) throw new RangeError("Plan has too many steps");
  const available = new Set(headers);
  return plan.steps.map((step, index) => {
    if (!step || typeof step !== "object" || Array.isArray(step) || !own(OPERATION_CATALOG, step.op)) throw new TypeError(`Unsupported operation at step ${index + 1}`);
    const allowed = new Set(["op", ...OPERATION_CATALOG[step.op].params]);
    for (const key of Object.keys(step)) if (!allowed.has(key)) throw new TypeError(`Unexpected parameter '${key}' at step ${index + 1}`);
    const required = step.op === "remove_duplicates" ? [] : OPERATION_CATALOG[step.op].params;
    for (const key of required) if (!own(step, key)) throw new TypeError(`Missing parameter '${key}' at step ${index + 1}`);
    if (own(step,"column") && !available.has(step.column)) throw new TypeError(`Unknown column '${step.column}'`);
    if (own(step,"columns") && (!Array.isArray(step.columns) || !step.columns.length || step.columns.some(c=>!available.has(c)))) throw new TypeError("columns must contain existing column names");
    if (own(step,"direction") && !["asc","desc"].includes(step.direction)) throw new TypeError("direction must be asc or desc");
    for (const key of ["search","replacement","value"]) if (own(step,key) && typeof step[key] !== "string") throw new TypeError(`${key} must be a string`);
    return structuredClone(step);
  });
}

export function applyPlan(input, plan) {
  let table = normalizeTable(input);
  const steps = validatePlan(plan, table.headers);
  for (const step of steps) {
    const idx = step.column === undefined ? -1 : table.headers.indexOf(step.column);
    switch (step.op) {
      case "trim": table.rows = table.rows.map(r=>r.map(v=>v.trim())); break;
      case "remove_empty_rows": table.rows = table.rows.filter(r=>r.some(v=>!empty(v))); break;
      case "remove_duplicates": {
        const indices = (step.columns || table.headers).map(c=>table.headers.indexOf(c));
        const seen = new Set();
        table.rows = table.rows.filter(r=>{const k=JSON.stringify(indices.map(i=>r[i]));if(seen.has(k))return false;seen.add(k);return true;});
        break;
      }
      case "lowercase": table.rows = table.rows.map(r=>r.map((v,i)=>i===idx?v.toLocaleLowerCase():v)); break;
      case "uppercase": table.rows = table.rows.map(r=>r.map((v,i)=>i===idx?v.toLocaleUpperCase():v)); break;
      case "sort": table.rows.sort((a,b)=>a[idx].localeCompare(b[idx],undefined,{numeric:true,sensitivity:"base"})*(step.direction==="desc"?-1:1)); break;
      case "replace": table.rows = table.rows.map(r=>r.map((v,i)=>i===idx?v.split(step.search).join(step.replacement):v)); break;
      case "drop_column": table.headers.splice(idx,1); table.rows=table.rows.map(r=>{r.splice(idx,1);return r;}); break;
      case "fill_empty": table.rows = table.rows.map(r=>r.map((v,i)=>i===idx&&empty(v)?step.value:v)); break;
    }
  }
  return table;
}

export function previewPlan(input, plan, sampleSize = 10) {
  const before = normalizeTable(input);
  const after = applyPlan(before, plan);
  return {
    before: { rows: before.rows.length, columns: before.headers.length },
    after: { rows: after.rows.length, columns: after.headers.length },
    removedRows: Math.max(0, before.rows.length - after.rows.length),
    removedColumns: Math.max(0, before.headers.length - after.headers.length),
    changedSample: after.rows.slice(0, Math.max(0, sampleSize)).map(r=>[...r]),
    result: after
  };
}

function safeCsvCell(value) {
  let s = String(value ?? "");
  // Spreadsheet applications may execute formula-like cells when a CSV is opened.
  if (/^[\u0000-\u0020]*[=+@-]/.test(s)) s = "'" + s;
  return '"' + s.replace(/"/g, '""') + '"';
}
export function toSafeCsv(input, delimiter = ",") {
  const table = normalizeTable(input);
  if (typeof delimiter !== "string" || delimiter.length !== 1 || /["\r\n]/.test(delimiter)) throw new TypeError("Invalid delimiter");
  return [table.headers, ...table.rows].map(row=>row.map(safeCsvCell).join(delimiter)).join("\r\n");
}
