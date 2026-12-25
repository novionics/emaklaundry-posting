import assert from "node:assert";
import { picu } from "./worker.js";

let terkirim;
await picu({ GH_TOKEN: "x" }, async (url, opsi) => ((terkirim = JSON.parse(opsi.body)), { status: 204 }));
assert.deepStrictEqual(terkirim, { ref: "main", inputs: { uji: "false" } });
await assert.rejects(picu({ GH_TOKEN: "x" }, async () => ({ status: 403 })), /403/);
await assert.rejects(picu({}), /GH_TOKEN/);
console.log("ok");
