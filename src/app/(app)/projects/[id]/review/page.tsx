import Link from "next/link";
import { notFound } from "next/navigation";
import { requireSession } from "@/lib/auth";
import { getProject } from "@/modules/projects/repository";
import { listProjectFiles } from "@/modules/model/repository";
import { listReviews } from "@/modules/review/repository";
import { runReviewAction } from "@/modules/review/actions";
import { uploadDrawingAction } from "@/modules/model/actions";
import { engineHealth } from "@/modules/craft/client";
import { REVIEW_SYSTEMS, SYSTEM_LABEL, reviewSystemsOf } from "@/modules/review/systems";
import { ActionForm } from "@/components/action-form";
import { Card, Field, Select, Pill, Empty, NoPermission } from "@/components/ui";

export default async function ReviewPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const session = await requireSession();
  const project = await getProject(session.organizationId, id);
  if (!project) notFound();
  const mayRun = session.permissions.has("craft.commit");
  const mayUpload = session.permissions.has("document.upload");
  const [files, runs, engine] = await Promise.all([
    listProjectFiles(session.organizationId, id),
    session.permissions.has("craft.preview") ? listReviews(session.organizationId, id) : Promise.resolve([]),
    engineHealth(),
  ]);
  const aiModel = engine?.ai ?? null;
  const uploads = files.filter((f) => f.kind === "uploaded");
  const dxfs = uploads.filter((f) => f.classification === "drawing" && /\.dxf$/i.test(f.filename));
  const specs = uploads.filter((f) => f.classification === "specification");
  const boqs = uploads.filter((f) => f.classification === "boq" && /\.xlsx$/i.test(f.filename));
  const projectSystems = reviewSystemsOf(project.systemCodes);
  const inScope = new Set(projectSystems.length ? projectSystems : REVIEW_SYSTEMS);
  const box = "mt-1 accent-[var(--accent)]";
  const small = "w-full rounded-md border border-line-strong bg-black/25 px-2 py-1 text-xs text-foreground outline-none focus:border-accent";

  return (
    <div className="space-y-6">
      <div>
        <Link href={`/projects/${id}`} className="text-xs text-muted hover:text-foreground">
          ← {project.name}
        </Link>
        <h1 className="mt-1 text-2xl font-light tracking-tight text-foreground">BOQ from drawings &amp; specs</h1>
        <p className="mt-1 max-w-3xl text-sm text-muted">
          Takes off every device floor by floor, adds the equipment the drawings don&apos;t show (panels, NVRs,
          switches, controllers, patch panels, cable) with the arithmetic in Remarks, writes descriptions to the
          spec, and checks drawings, spec and client BOQ against each other and SPI&apos;s rules. Every flag
          cites both sides; every assumed figure is listed with what would confirm it.
        </p>
      </div>

      <div className="grid gap-4 xl:grid-cols-5">
        <div className="space-y-4 xl:col-span-2">
          <Card title="Attach files" description="Floor plan (DXF), specifications (PDF, DOCX, TXT) or the client BOQ (XLSX). Up to 150 MB each.">
            {!mayUpload ? (
              <NoPermission what="uploading documents" />
            ) : (
              <ActionForm action={uploadDrawingAction} submitLabel="Attach" resetOnSuccess>
                <input type="hidden" name="projectId" value={id} />
                <Select
                  label="These files are"
                  name="kind"
                  defaultValue="specification"
                  options={[
                    { value: "specification", label: "Specifications" },
                    { value: "boq", label: "Client BOQ" },
                    { value: "drawing", label: "Drawings" },
                    { value: "auto", label: "Decide by file type (PDF = drawing)" },
                  ]}
                />
                <Field label="Files">
                  <input
                    type="file"
                    name="files"
                    multiple
                    required
                    accept=".dxf,.pdf,.docx,.txt,.xlsx"
                    className="block w-full text-sm text-muted file:mr-3 file:rounded-full file:border-0 file:bg-white/10 file:px-3 file:py-1.5 file:text-sm file:text-foreground"
                  />
                </Field>
              </ActionForm>
            )}
          </Card>
          <Card title="New BOQ" description="Drawings only (Mode A), or drawings with specs (Mode B). A client BOQ is checked and filled in.">
            {!mayRun ? (
              <NoPermission what="running engine checks" />
            ) : dxfs.length + specs.length + boqs.length === 0 ? (
              <Empty>Nothing to check yet. Attach a drawing, spec or BOQ above.</Empty>
            ) : (
              <ActionForm action={runReviewAction} submitLabel="Build BOQ & check">
                <input type="hidden" name="projectId" value={id} />
                <fieldset className="space-y-1.5">
                  <legend className="mb-1 text-xs font-medium text-muted">
                    Floor plans (DXF) — one per floor; a typical floor counts × its number of floors
                  </legend>
                  {dxfs.length === 0 ? (
                    <p className="text-xs text-faint">None uploaded. Attach plans as “Drawings”.</p>
                  ) : (
                    dxfs.map((d, i) => (
                      <div key={d.id} className="grid grid-cols-[auto_1fr_7rem_3.5rem] items-center gap-2">
                        <input type="checkbox" name="drawingIds" value={d.id} defaultChecked={i === 0}
                          className="accent-[var(--accent)]" aria-label={`Use ${d.filename}`} />
                        <span className="truncate text-sm text-foreground" title={d.filename}>{d.filename}</span>
                        <input name={`floor_${d.id}`} placeholder="Floor name" className={small} aria-label="Floor name" />
                        <input name={`mult_${d.id}`} type="number" min={1} max={200} defaultValue={1} className={small}
                          aria-label="Number of floors like this" title="Number of floors like this (typical floor)" />
                      </div>
                    ))
                  )}
                </fieldset>
                <fieldset className="space-y-1.5">
                  <legend className="mb-1 text-xs font-medium text-muted">Specifications</legend>
                  {specs.length === 0 ? (
                    <p className="text-xs text-faint">None uploaded. Upload one as “Specifications”.</p>
                  ) : (
                    specs.map((s) => (
                      <label key={s.id} className="flex items-center gap-2 text-sm text-foreground">
                        <input type="checkbox" name="specIds" value={s.id} defaultChecked className="accent-[var(--accent)]" />
                        <span className="truncate">{s.filename}</span>
                      </label>
                    ))
                  )}
                </fieldset>
                <Select
                  label="Client BOQ (XLSX)"
                  name="boqId"
                  includeBlank="— none —"
                  defaultValue={boqs[0]?.id ?? null}
                  options={boqs.map((b) => ({ value: b.id, label: b.filename }))}
                />
                <label className="flex items-start gap-2 text-sm text-foreground">
                  <input type="checkbox" name="useRules" defaultChecked className="mt-1 accent-[var(--accent)]" />
                  <span>
                    Recommend quantities from SPI&apos;s rules
                    <span className="block text-xs text-faint">
                      Smoke detection, call points, sounder-strobes, access control and data outlets, each
                      citing its rule. Cameras and access points have no placement rule and are not recommended.
                    </span>
                  </span>
                </label>
                <label className={`flex items-start gap-2 text-sm ${aiModel ? "text-foreground" : "text-faint"}`}>
                  <input type="checkbox" name="useAi" disabled={!aiModel} defaultChecked={!!aiModel && specs.length > 0}
                    className="mt-1 accent-[var(--accent)]" />
                  <span>
                    Also read the specs with AI{aiModel ? ` (${aiModel.model})` : ""}
                    <span className="block text-xs text-faint">
                      {aiModel
                        ? "Every reading must quote its clause word for word, or it is refused and listed. Runs on SPI's own server; specs do not leave it. Slower: minutes on a laptop."
                        : "No model is set up on the engine (SPI_AI_PROVIDER). Only the rule reader runs."}
                    </span>
                  </span>
                </label>
                <fieldset>
                  <legend className="mb-1 text-xs font-medium text-muted">Systems in the BOQ</legend>
                  <div className="grid grid-cols-2 gap-1">
                    {REVIEW_SYSTEMS.map((sys) => (
                      <label key={sys} className="flex items-center gap-2 text-sm text-foreground">
                        <input type="checkbox" name="scope" value={sys} defaultChecked={inScope.has(sys)} className="accent-[var(--accent)]" />
                        {SYSTEM_LABEL[sys]}
                      </label>
                    ))}
                  </div>
                </fieldset>
                <div className="grid grid-cols-2 gap-2">
                  <Field label="Client" name="client" defaultValue={project.clientName ?? ""} />
                  <Field label="Quotation / SO no." name="reference" placeholder="QTN-xxxx-26.R0" />
                </div>
                <label className="flex items-start gap-2 text-sm text-foreground">
                  <input type="checkbox" name="derive" defaultChecked className={box} />
                  <span>
                    Add the equipment the drawings don&apos;t show
                    <span className="block text-xs text-faint">
                      Panel loops, isolators, loop cable, NVR and storage, PoE switches, door controllers, locks and
                      power supplies, patch panels, racks, cable boxes, amplifiers. Arithmetic in Remarks.
                    </span>
                  </span>
                </label>
                <details className="text-xs text-muted">
                  <summary className="cursor-pointer">Design figures (empty = the stated default, listed as an assumption)</summary>
                  <div className="mt-2 grid grid-cols-2 gap-2">
                    <Field label="Devices per FA loop" name="loopCapacity" type="number" placeholder="125" />
                    <Field label="CCTV recording days" name="retentionDays" type="number" placeholder="30 (spec wins)" />
                    <Field label="Camera bitrate (Mbit/s)" name="bitrate" type="number" step="0.1" placeholder="4" />
                    <Field label="Doors per controller" name="doorsPerController" type="number" placeholder="2" />
                    <Field label="Avg cable run (m)" name="avgRun" type="number" placeholder="45" />
                    <Field label="Cable wastage (%)" name="wastagePct" type="number" placeholder="15" />
                  </div>
                  <label className="mt-2 flex items-center gap-2 text-sm text-foreground">
                    <input type="checkbox" name="includeGeneral" className="accent-[var(--accent)]" />
                    Add testing, commissioning, as-builts and training lines
                  </label>
                </details>
                <details className="text-xs text-muted">
                  <summary className="cursor-pointer">Supplier RFQ sheet</summary>
                  <div className="mt-2 grid grid-cols-2 gap-1">
                    {REVIEW_SYSTEMS.map((sys) => (
                      <label key={sys} className="flex items-center gap-2 text-sm text-foreground">
                        <input type="checkbox" name="rfq" value={sys} className="accent-[var(--accent)]" />
                        {SYSTEM_LABEL[sys]}
                      </label>
                    ))}
                  </div>
                  <p className="mt-1 text-faint">The ticked systems go on a separate sheet with no rates and no internal remarks.</p>
                </details>
                <details className="text-xs text-muted">
                  <summary className="cursor-pointer">Drawing options</summary>
                  <div className="mt-2 space-y-2">
                    <Field label="Device layers" name="deviceLayers" hint="Comma-separated, e.g. E-FIRE, E-SEC. Empty counts every layer, so doors and windows show as not counted." />
                    <Field label="Floor-to-floor height (m)" name="storeyHeight" type="number" step="0.01" hint="Empty: the engine assumes one and says so." />
                  </div>
                </details>
              </ActionForm>
            )}
          </Card>
        </div>

        <div className="xl:col-span-3">
          <Card title={`Checks (${runs.length})`}>
            {runs.length === 0 ? (
              <Empty>No checks run yet.</Empty>
            ) : (
              <ul className="divide-y divide-line">
                {runs.map((r) => (
                  <li key={r.id}>
                    <Link href={`/projects/${id}/review/${r.id}`} className="flex items-center justify-between gap-3 py-3 hover:bg-white/[0.02]">
                      <div className="min-w-0">
                        <div className="truncate text-sm text-foreground">{r.inputs.join(" · ") || "—"}</div>
                        <div className="text-xs text-faint">{r.createdAt.toLocaleString()}</div>
                      </div>
                      <div className="flex shrink-0 items-center gap-2">
                        {r.summary && (
                          <>
                            <span className="rounded-full bg-warn/15 px-2 py-0.5 text-[11px] font-medium text-warn">
                              {r.summary.review} to review
                            </span>
                            <span className="rounded-full bg-white/8 px-2 py-0.5 text-[11px] text-muted">
                              {r.summary.info} notes
                            </span>
                          </>
                        )}
                        <Pill value={r.status} />
                      </div>
                    </Link>
                  </li>
                ))}
              </ul>
            )}
          </Card>
        </div>
      </div>
    </div>
  );
}
