"use server";

import path from "node:path";
import { z } from "zod";
import { redirect } from "next/navigation";
import { revalidatePath } from "next/cache";
import { requirePermission } from "@/lib/rbac";
import { runAction, optionalText, optionalNumber, type ActionState } from "@/lib/action";
import { getProject } from "@/modules/projects/repository";
import { getProjectDocuments } from "@/modules/model/repository";
import { DEVICE_RULES } from "@/modules/model/viewer-assets.generated";
import { runAndRecord, failure, outputKey, renderPreview } from "@/modules/model/run";
import { REVIEW_SYSTEMS } from "./systems";

/**
 * Build a BOQ from a project's drawings (one per floor), specifications and
 * client BOQ, and check them against each other and SPI's rules
 * (engines/craft/review/check.py). Keeps the workbook, the client's BOQ filled
 * in, and a drawing with the recommended positions per floor with its picture.
 */

const num = (min: number, max: number) =>
  optionalNumber.refine((v) => v === null || (v >= min && v <= max), `Must be between ${min} and ${max}`);

const schema = z.object({
  projectId: z.string().uuid(),
  drawings: z.array(z.object({
    id: z.string().uuid(),
    floor: z.string().trim().max(60),
    multiplier: z.coerce.number().int().min(1).max(200),
  })).max(60),
  specIds: z.array(z.string().uuid()).max(20),
  boqId: z.string().uuid().nullable(),
  deviceLayers: optionalText,
  storeyHeight: optionalNumber,
  useRules: z.boolean(),
  useAi: z.boolean(),
  derive: z.boolean(),
  includeGeneral: z.boolean(),
  scope: z.array(z.enum(REVIEW_SYSTEMS)),
  rfq: z.array(z.enum(REVIEW_SYSTEMS)),
  client: optionalText,
  reference: optionalText,
  loopCapacity: num(8, 1000),
  retentionDays: num(1, 3650),
  bitrate: num(0.1, 100),
  doorsPerController: num(1, 64),
  avgRun: num(1, 90),
  wastagePct: num(0, 100),
});

const ext = (name: string) => path.extname(name).toLowerCase();
const blankToNull = (v: FormDataEntryValue | null) => (v ? String(v) : null) || null;
const text = (f: FormData, k: string) => (f.get(k) as string | null) ?? "";

export async function runReviewAction(
  _prev: ActionState,
  formData: FormData
): Promise<ActionState> {
  let runId: string | null = null;
  const state = await runAction(async () => {
    const drawingIds = formData.getAll("drawingIds").map(String);
    const parsed = schema.parse({
      projectId: formData.get("projectId"),
      drawings: drawingIds.map((id) => ({
        id,
        floor: text(formData, `floor_${id}`),
        multiplier: text(formData, `mult_${id}`) || "1",
      })),
      specIds: formData.getAll("specIds").map(String),
      boqId: blankToNull(formData.get("boqId")),
      deviceLayers: text(formData, "deviceLayers"),
      storeyHeight: text(formData, "storeyHeight"),
      useRules: formData.get("useRules") === "on",
      useAi: formData.get("useAi") === "on",
      derive: formData.get("derive") === "on",
      includeGeneral: formData.get("includeGeneral") === "on",
      scope: formData.getAll("scope").map(String),
      rfq: formData.getAll("rfq").map(String),
      client: text(formData, "client"),
      reference: text(formData, "reference"),
      loopCapacity: text(formData, "loopCapacity"),
      retentionDays: text(formData, "retentionDays"),
      bitrate: text(formData, "bitrate"),
      doorsPerController: text(formData, "doorsPerController"),
      avgRun: text(formData, "avgRun"),
      wastagePct: text(formData, "wastagePct"),
    });
    if (parsed.drawings.length === 0 && parsed.specIds.length === 0 && !parsed.boqId) {
      return { ok: false, error: "Choose at least a drawing, a specification or a BOQ." };
    }
    // A spec alone is still checked against itself and the code; a BOQ alone
    // has nothing to be checked against.
    if (parsed.boqId && parsed.drawings.length === 0 && parsed.specIds.length === 0) {
      return { ok: false, error: "A BOQ needs a drawing or a specification to be checked against." };
    }
    if (parsed.scope.length === 0) return { ok: false, error: "Choose at least one system for the BOQ." };
    const session = await requirePermission("craft.commit");
    const project = await getProject(session.organizationId, parsed.projectId);
    if (!project) return { ok: false, error: "Project not found." };

    const ids = [...parsed.drawings.map((d) => d.id), ...parsed.specIds, parsed.boqId]
      .filter((x): x is string => !!x);
    const docs = await getProjectDocuments(session.organizationId, parsed.projectId, ids);
    if (docs.length !== new Set(ids).size) return { ok: false, error: "A chosen file was not found." };
    const byId = new Map(docs.map((d) => [d.id, d]));
    const notDxf = parsed.drawings.map((d) => byId.get(d.id)!).find((d) => ext(d.filename) !== ".dxf");
    if (notDxf) return { ok: false, error: `${notDxf.filename}: drawings must be DXF; devices are counted from blocks.` };
    const boq = parsed.boqId ? byId.get(parsed.boqId)! : null;
    if (boq && ext(boq.filename) !== ".xlsx") return { ok: false, error: "The BOQ must be an .xlsx workbook." };
    const specs = parsed.specIds.map((sid) => byId.get(sid)!);
    const bad = specs.find((s) => ![".pdf", ".docx", ".txt"].includes(ext(s.filename)));
    if (bad) return { ok: false, error: `${bad.filename}: a specification must be PDF, DOCX or TXT.` };

    const stamp = new Date().toISOString().slice(0, 16).replace(/[-:T]/g, "");
    const slug = (project.code || "project").replace(/[^\w-]+/g, "_");
    const name = `BOQ_${slug}_${stamp}`;
    const ref = (d: { id: string; storageKey: string; filename: string }) => ({
      document_id: d.id, storage_key: d.storageKey, filename: d.filename,
    });
    // Only settings the person typed are sent; the engine's defaults, each
    // recorded as an assumption, cover the rest.
    const settings: Record<string, unknown> = { include_general: parsed.includeGeneral };
    if (parsed.loopCapacity !== null) settings.loop_capacity = Math.round(parsed.loopCapacity);
    if (parsed.retentionDays !== null) settings.retention_days = Math.round(parsed.retentionDays);
    if (parsed.bitrate !== null) settings.camera_bitrate_mbps = parsed.bitrate;
    if (parsed.doorsPerController !== null) settings.doors_per_controller = Math.round(parsed.doorsPerController);
    if (parsed.avgRun !== null) settings.scs_avg_run_m = parsed.avgRun;
    if (parsed.wastagePct !== null) settings.cable_wastage = parsed.wastagePct / 100;

    const run = await runAndRecord(session, parsed.projectId, "review.check", "commit", {
      document_id: parsed.projectId,
      project_name: project.name,
      client: parsed.client ?? project.clientName,
      // Turns on local-law checks (e.g. KSA-CCTV-04 recording retention).
      jurisdiction: project.jurisdiction,
      reference: parsed.reference,
      drawings: parsed.drawings.map((d, i) => ({
        ...ref(byId.get(d.id)!),
        floor: d.floor || (parsed.drawings.length > 1 ? `Drawing ${i + 1}` : null),
        multiplier: d.multiplier,
      })),
      specs: specs.map(ref),
      boq: boq ? { ...ref(boq), sheet: null } : null,
      layers: parsed.deviceLayers ? parsed.deviceLayers.split(",").map((s) => s.trim()).filter(Boolean) : null,
      device_rules: parsed.useRules ? DEVICE_RULES : null,
      storey_height_m: parsed.storeyHeight,
      ai_read_specs: parsed.useAi,
      derive_items: parsed.derive,
      settings,
      scope_systems: parsed.scope,
      rfq_systems: parsed.rfq.length ? parsed.rfq : null,
      output_key: outputKey(session.organizationId, parsed.projectId, `${name}.xlsx`),
      output_name: `${name}.xlsx`,
      markup_key: outputKey(session.organizationId, parsed.projectId, `${name}_recommended.dxf`),
      markup_name: `${name}_recommended.dxf`,
      client_boq_key: outputKey(session.organizationId, parsed.projectId, `${name}_client_BOQ_SPI.xlsx`),
      client_boq_name: `${name}_client_BOQ_SPI.xlsx`,
    }, ids, parsed.useAi ? 900_000 : 180_000);

    if (run.result.status === "error" || run.result.status === "invalid_input") {
      return { ok: false, error: failure("review.check", run.result) };
    }
    for (const dxf of run.documents.filter((d) => d.name.endsWith(".dxf"))) {
      await renderPreview(session, parsed.projectId, dxf);
    }
    revalidatePath(`/projects/${parsed.projectId}/review`);
    runId = run.operationId;
    return { ok: true, message: "BOQ ready." };
  });
  if (state.ok && runId) {
    redirect(`/projects/${formData.get("projectId")}/review/${runId}`);
  }
  return state;
}
