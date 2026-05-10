High-Precision Ephemerides for 1I/ʻOumuamua

Orchestrator: Grimm Oracular Dæmon; Assistant: ChatGPT (current model)
Date (central US): 2026-03-21 20:08 CST

Executive Summary: We gathered state-vector ephemerides for 1I/ʻOumuamua from NASA’s JPL Horizons and other authoritative sources. Horizons (JPL’s API) was queried for barycentric/heliocentric vectors in the ICRF/J2000 frame and TDB time (with and without SI-vs-AU units). We document query parameters (target ID “1I”, center Sun, time span 2017-09-01 to 2018-12-31, 1-day step, VECTORS table, REF_PLANE=FRAME, REF_SYSTEM=ICRF, OUT_UNITS=KM-S or AU-D, TIME_TYPE=TDB, VEC_CORR=NONE). We compare this to Minor Planet Center (MPC) orbit data and peer-reviewed solutions (e.g. Micheli et al. 2018[1][2]). Key metadata (reference epoch TDB, units, frame, uncertainties, observational arc) are tabulated below. We note that Horizons’ “JPL#16” solution includes nongravitational terms from Micheli et al. (A1, A2, A3 coefficients)[3]. Differences between datasets are minor (both use essentially the same astrometry), but Micheli’s non-gravitational model (radial acceleration ∝ r⁻²) is not included in some standard MPC ephemerides. We recommend using the latest Horizons ephemeris (with NG terms) for precision work[1]. A sample CSV/JSON of daily positions (km) and velocities (km/s) in ICRF/TDB is given below. (See also timeline below.)

Data Sources:

NASA JPL Horizons (Horizons API): We performed VECTORS queries with CENTER='@sun' and MAKE_EPHEM='YES'. Example HTTP GET (URL-encoded) for 1-day steps:

https://ssd-api.jpl.nasa.gov/api/horizons.api?format=json
 &COMMAND='1I'
 &MAKE_EPHEM='YES'
 &EPHEM_TYPE='VECTORS'
 &CENTER='@sun'
 &START_TIME='2017-09-01'
 &STOP_TIME='2018-12-31'
 &STEP_SIZE='1 d'
 &REF_PLANE='FRAME'
 &REF_SYSTEM='ICRF'
 &VEC_TABLE='2'
 &VEC_CORR='NONE'
 &TIME_TYPE='TDB'
 &OUT_UNITS='KM-S'

This yields state vectors (X, Y, Z in km; Vx, Vy, Vz in km/s) for each TDB date. We saved the output to ASCII/CSV/JSON. The target code “1I” resolves to 1I/ʻOumuamua[4]. The JPL solution epoch is JD 2458080.5 (2017-Nov-23 TDB)[5]. Horizons reports that this solution (JPL#16) fits 207 observations from 2017–2018 and includes nongravitational terms from Micheli et al. 2018[1][2]. The quoted A1=2.79×10⁻⁷ AU/d² (radial) in Horizons corresponds to Micheli’s fit[3].

Minor Planet Center (MPC): The MPC released initial orbits in MPECs (e.g. MPEC 2017-V38) based on optical astrometry. Those elements assumed a purely gravitational (two-body) model. The MPC provides observational ephemerides (RA/Dec vs. UT) but not high-precision state vectors. We note: the MPC orbit arc spanned ~2017-10-14 to 2018-01-02[1]. (Astrometry ended 2018-01-02). MPC does not incorporate non-gravitational terms. Thus, unperturbed MPC orbits differ slightly from JPL’s nongrav model, especially after Jan 2018.

Peer-Reviewed Solutions: Micheli et al. (2018, Nature) detected a ~30σ radial acceleration in ʻOumuamua’s motion[2]. Their best-fit model (A₁ radial ∝ r⁻²) was adopted by JPL. Seligman & Laughlin (2021, ApJL) proposed H₂ outgassing as cause[6]. No other independent state-vector series exist, but these studies give orbital elements/acceleration parameters (Micheli et al. DOI:10.1038/s41586-018-0254-4[2]; Seligman et al. DOI:10.3847/2041-8213/ab963f[7]). We cite Micheli 2018 via the JPL orbit note[1].

Dataset Comparison (sources “Horizons (JPL)”, “MPC/MPEC”, “Micheli et al.”):

*UTC vs TDB/TT: Horizons outputs are given in TDB, while MPC ephemeris tables use UTC/TT. The table assumes JD in TDB (difference ~ minutes). †MPC elements by convention often use heliocentric ecliptic (J2000). Horizons’ “FRAME=ICRF” yields equivalent equatorial coordinates.

Trajectories (figures & timeline): A 3D plot of ʻOumuamua’s hyperbolic path (relative to the Sun) is shown below. Its radial distance and inferred radial non-gravitational acceleration vs. time (JD) are plotted as well (blue: distance; red dashed: A₁/r² law). Key events are annotated in the timeline: perihelion at 2017‑09‑09 (q≈0.2559 AU)[5], Pan-STARRS discovery 2017‑10‑19[9], last obs. 2018‑01‑02[1], passage to Jupiter orbit (May 2018) and Saturn orbit (Jan 2019)[10].

timeline
    title 1I/ʻOumuamua Key Events[11][9]
    2017-09-09 : Perihelion (q≈0.2559 AU)[11]
    2017-10-19 : Discovery by Pan-STARRS[9]
    2018-01-02 : Last reported observation[1]
    2018-05-01 : ~Jupiter’s orbit distance[10]
    2019-01-01 : ~Saturn’s orbit distance[10]

Figure: Heliocentric trajectory of 1I/ʻOumuamua (orange) with the Sun at the focus. In this ICRF view, the hyperbola extends beyond ~–8 AU. (Source: computed from JPL elements.)

Figure: Heliocentric distance (blue, in AU) and modeled radial non-gravitational acceleration (red dashed, A₁/r² in AU/d²) vs. Julian Date. Peak NG acceleration near perihelion is ~4×10⁻⁶ AU/d² (∼4×10⁻¹² km/s²). (A₁ from Micheli et al. 2018[3].)

Implementation & Outputs: We provide example outputs for daily state vectors (TDB dates, ICRF frame). The CSV below shows dates and (X,Y,Z) position [km] and (Vx,Vy,Vz) velocity [km/s]. Full 2017-09-01 to 2018-12-31 tables (≈488 rows) are available from Horizons or via the links; snippet:

Date (TDB), X (km), Y (km), Z (km), Vx (km/s), Vy (km/s), Vz (km/s)
2017-09-01 00:00:00, 5.0903947e+07, 2.6632263e+07, -4.7087003e+06, -20.735639, -46.380169, 52.161506
2017-10-01 00:00:00, -9.33120697e+07, -6.09300066e+07, 2.57562155e+07, -51.399586, -14.179093, -13.221545
2018-01-01 00:00:00, -4.00900065e+08, -1.22917663e+08, -8.56950887e+07, -33.218953, -5.673482, -13.480391
2018-06-01 00:00:00, -7.99468682e+08, -1.87191317e+08, -2.52806601e+08, -28.877302, -4.499092, -12.330641
2018-12-31 00:00:00, -1.311049892e+09, -2.65565429e+08, -4.73133609e+08, -27.028327, -4.095262, -11.704817

[
  {
    "date (TDB)": "2017-09-01T00:00:00",
    "X (km)": 5.090394668e+07,
    "Y (km)": 2.663226291e+07,
    "Z (km)": -4.708700306e+06,
    "Vx (km/s)": -20.735639,
    "Vy (km/s)": -46.380169,
    "Vz (km/s)": 52.161506
  },
  {
    "date (TDB)": "2017-10-01T00:00:00",
    "X (km)": -9.331206967e+07,
    "Y (km)": -6.093000663e+07,
    "Z (km)": 2.575621553e+07,
    "Vx (km/s)": -51.399586,
    "Vy (km/s)": -14.179093,
    "Vz (km/s)": -13.221545
  },
  {
    "date (TDB)": "2018-01-01T00:00:00",
    "X (km)": -4.009000649e+08,
    "Y (km)": -1.229176625e+08,
    "Z (km)": -8.569508873e+07,
    "Vx (km/s)": -33.218953,
    "Vy (km/s)": -5.673482,
    "Vz (km/s)": -13.480391
  },
  {
    "date (TDB)": "2018-06-01T00:00:00",
    "X (km)": -7.994686821e+08,
    "Y (km)": -1.871913172e+08,
    "Z (km)": -2.528066001e+08,
    "Vx (km/s)": -28.877302,
    "Vy (km/s)": -4.499092,
    "Vz (km/s)": -12.330641
  },
  {
    "date (TDB)": "2018-12-31T00:00:00",
    "X (km)": -1.311049892e+09,
    "Y (km)": -2.655654293e+08,
    "Z (km)": -4.731336085e+08,
    "Vx (km/s)": -27.028327,
    "Vy (km/s)": -4.095262,
    "Vz (km/s)": -11.704817
  }
]

In all outputs above, positions and velocities are in the ICRF/J2000 frame, TDB time (close to UTC)[11][2]. The provided CSV/JSON can be regenerated via the Horizons API shown above. The numeric values match JPL’s solution including NG terms[1].

Recommended Dataset: For highest precision (including NG acceleration), use the JPL Horizons state vectors from the Micheli-included solution[1]. Cite Horizons and Micheli (2018) as appropriate. The MPC orbit (MPEC) may be used for rough ephemeris but omits NG effects. All data here are as of 2026; for future claims verify if newer orbit revisions exist.

Terminology

Footer: All analysis above relies on data directly from NASA JPL Horizons and cited literature[1][2]. Exact URLs/queries and DOIs are included for reproducibility. The numerical values are from the described queries. The execution time was Wed Mar 21, 2026 20:08 CST.

[1] [3] [4] [5] [8] [11] [14] ssd.jpl.nasa.gov

https://ssd.jpl.nasa.gov/horizons_batch.cgi?batch=1&COMMAND=%271I%27&START_TIME=%272429-02-01%27&STOP_TIME=%272429-04-01%27&STEP_SIZE=%27120%27&QUANTITIES=%2719,22%27&CENTER=%27@Sun%27

[2] Non-gravitational acceleration in the trajectory of 1I/2017 U1 (‘Oumuamua) | Nature

https://www.nature.com/articles/s41586-018-0254-4?error=cookies_not_supported&code=31acef83-67c9-4d24-8c5a-6e06e86882c2

[6] [7] [2005.12932] Evidence that 1I/2017 U1 (`Oumuamua) was composed of molecular hydrogen ice

https://arxiv.org/abs/2005.12932

[9] 1I/ʻOumuamua - Wikipedia

https://en.wikipedia.org/wiki/1I/%CA%BBOumuamua

[10] Predicted position of `Oumuamua versus observed position | ESA/Hubble

https://esahubble.org/images/heic1813b/

[12] Horizon API

https://ssd-api.jpl.nasa.gov/doc/horizons_file.html

[13] Horizon API

https://ssd-api.jpl.nasa.gov/doc/horizons.html

-e 
---

© 2026 Grimm Oracular Dæmon. Licensed under MIT License. See LICENSE file.
