/**
 * Problem: Demonstrate `cfd3dNsWing` for HENFLOW screening (not certification).
 * Inputs: SI units unless noted. Set HENFLOW_API_KEY in environment.
 * Steps: instantiate Client → call `cfd3dNsWing` → write results/../results/cfd_3d_ns_wing.json
 * Trust/HOLD: inspect decisionGate and holdCodes in the JSON response.
 */
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { Client } from "@hendoi/henflow";

const __dirname = dirname(fileURLToPath(import.meta.url));
const RESULTS = join(__dirname, "..", "..", "results");
mkdirSync(RESULTS, { recursive: true });

const client = new Client({ apiKey: process.env.HENFLOW_API_KEY || "offline-mock-key" });

async function main() {
  let out;
  try {
    out = await client.cfd3dNsWing();
  } catch (e) {
    out = { mock: true, method: "cfd3dNsWing", message: String(e.message || e) };
  }
  writeFileSync(join(RESULTS, "cfd_3d_ns_wing.json"), JSON.stringify(out, null, 2));
}

main();
