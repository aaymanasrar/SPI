/** The systems a review BOQ is built for, as the engine names them. */
export const REVIEW_SYSTEMS = ["fire_alarm", "public_address", "cctv", "access_control", "data", "intrusion"] as const;
export type ReviewSystem = (typeof REVIEW_SYSTEMS)[number];

export const SYSTEM_LABEL: Record<ReviewSystem, string> = {
  fire_alarm: "Fire alarm",
  public_address: "PA / voice alarm",
  cctv: "CCTV",
  access_control: "Access control",
  data: "Structured cabling",
  intrusion: "Intrusion",
};

/** The project's selected systems (database codes) as review systems. */
const FROM_PROJECT: Record<string, ReviewSystem> = {
  fire_alarm: "fire_alarm",
  cctv: "cctv",
  acs: "access_control",
  structured_cabling: "data",
  network: "data",
  // 0030 systems the review engine already has a vocabulary for. The rest
  // (nurse call, BMS, power, ...) have no review vocabulary yet and are left out
  // rather than forced into a system whose devices they do not have.
  fibre_backbone: "data",
  wlan: "data",
  voice_evacuation: "public_address",
  public_address: "public_address",
  intrusion_detection: "intrusion",
};

export function reviewSystemsOf(projectSystemCodes: string[]): ReviewSystem[] {
  return [...new Set(projectSystemCodes.map((c) => FROM_PROJECT[c]).filter((s): s is ReviewSystem => !!s))];
}
