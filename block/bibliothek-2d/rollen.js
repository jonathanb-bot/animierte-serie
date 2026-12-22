// Rollen der Stadt als 2D-Figuren (Jonathan 20.12.): nur Optionen, angelegt mit B.Fg.figur({ ...ROLLEN.polizist, skala: 1 })
// Gesicht und Pose wie immer per Fg.pose(f, { ges: "wuetend", handR: "zeigen", … }). Eigene Varianten: { ...ROLLEN.baecker, hemd: "#…" }.
export const ROLLEN = {
  polizist: { hemd: "#2a4a8a", hose: "#1e2a48", muetze: "#1e2a48", krawatte: "#1a1a24", haare: "#3a2a1a", frisur: "kurz", schuhe: "#141418", skala: 1.08 },
  polizistin: { hemd: "#2a4a8a", hose: "#1e2a48", muetze: "#1e2a48", haare: "#e8c060", frisur: "zopf", schuhe: "#141418", skala: 1.0 },
  baecker: { hemd: "#ffffff", jacke: "#f4f0e8", hose: "#5a5a64", kochmuetze: true, haare: "#6a4a30", frisur: "kurz", schnurrbart: true, schuhe: "#2a2a30", skala: 1.05 },
  aerztin: { hemd: "#6ac8e8", jacke: "#ffffff", hose: "#3a4a6a", haare: "#2a1a10", frisur: "dutt", brille: true, schuhe: "#f0f0f0", skala: 1.0 },
  lehrer: { hemd: "#f6f4ee", krawatte: "#c82a2a", kragen: true, hose: "#4a4a58", haare: "#6a4a30", frisur: "kurz", brille: true, schuhe: "#3a2a20", skala: 1.05 },
  bauarbeiter: { hemd: "#f07a1a", weste: "#ffd23a", hose: "#3a4a6a", helm: "#ffd23a", haare: "#3a2a1a", frisur: "kurz", bart: "#5a3a20", schuhe: "#5a3a20", skala: 1.1 },
  buergermeister: { hemd: "#ffffff", jacke: "#2a2a48", krawatte: "#c8a030", goldkette: true, hose: "#2a2a48", haare: "#c8c8c8", frisur: "kurz", schuhe: "#141418", skala: 1.08 },
  reicher: { hemd: "#f6f4ee", jacke: "#5e626a", krawatte: "#3a3a40", hose: "#5e626a", zylinder: "#2a2a30", haare: "#c4c4c4", frisur: "kurz", sonnenbrille: false, goldkette: true, schuhe: "#141418", skala: 1.08 },
  clown: { hemd: "#ffd23a", muster: { hemd: "punkte" }, hose: "#2a6ae8", kragen: "#ffffff", nase: true, haare: "#ff3a3a", frisur: "locken", schuhe: "#e8343a", skala: 1.0 },
  ritter: { hemd: "#b8bcc8", hose: "#8a8e9a", ritterhelm: true, brust: "⚜", brustFarbe: "#c8a030", schuhe: "#6a6e7a", skala: 1.08 },
  koenig: { hemd: "#8a2ab8", jacke: "#c82a3a", krone: true, bart: "#8a5a30", haare: "#8a5a30", frisur: "kurz", goldkette: true, hose: "#3a2a5a", schuhe: "#3a2a20", skala: 1.08 },
  nachbarin: { hemd: "#3ab88a", muster: { hemd: "streifen" }, hose: "#5a3a2a", haare: "#2a1a10", frisur: "locken", schuhe: "#e8e0d0", skala: 0.98 },
  nachbar: { hemd: "#e8a83a", kapuze: true, hose: "#3a3a48", kappe: "#2a6ae8", haare: "#1a1a1a", frisur: "kurz", schuhe: "#ffffff", skala: 1.05 },
  kind: { hemd: "#3ab85a", kurzeHose: true, hose: "#2a3858", haare: "#e8c060", frisur: "strubbel", schuhe: "#e8343a", skala: 0.7 },
  maedchen: { hemd: "#ff8ac8", kleid: "#ff8ac8", haare: "#3a2210", frisur: "zopf", haarband: "#ffd23a", schuhe: "#ffffff", skala: 0.7 },
  baby: { hemd: "#a8d8ff", kurzeHose: true, hose: "#ffffff", haare: "#e8c060", frisur: "kurz", schuhe: "#ffffff", skala: 0.45 },
  oma2: { hemd: "#f2eee4", kleid: "#3a8a6a", haare: "#e8e8ec", frisur: "locken", brille: true, schal: "#e8343a", schuhe: "#5a3a2a", skala: 0.95 },
  // Geschichte (22.12., Folge 21 „Geisterarmee“): US-Soldat 1944 (olivgrüne Uniform, Helm), Bauer 1944, Junge 1944 (Schiebermütze, Hosenträger-Look)
  soldat44: { hemd: "#6e6c4a", hose: "#5a5a3e", stahlhelm: "#565a3a", haare: "#4a3420", frisur: "kurz", schuhe: "#4a3424", skala: 1.05 },
  bauer44: { hemd: "#d8d0b8", weste: "#5a4a3a", hose: "#4a4a42", haare: "#8a8a86", frisur: "glatze", schnurrbart: true, schuhe: "#3a2a20", skala: 1.02 },
  junge44: { hemd: "#ece6d4", weste: "#6a4a34", kurzeHose: true, hose: "#5a5248", haare: "#5a3418", frisur: "strubbel", schuhe: "#4a3424", skala: 0.74 },
  hausmeister: { hemd: "#5a7a4a", hose: "#5a7a4a", kappe: "#3a3a3a", haare: "#6a6a6a", frisur: "glatze", bart: "#8a8a8a", schuhe: "#3a2a20", skala: 1.05 },
};
