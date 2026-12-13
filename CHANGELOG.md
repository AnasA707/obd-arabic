# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [6.0.0] - 2026-12-14

### Added

- Milestone dates streak milestones compare history
  streak milestones compare share/poster: after
  importing a classmate's milestones file, "مشاركة
  مقارنة معالم سلسلة تقدم معالم السلسلة" shares
  the side-by-side comparison (earlier
  first-earning date wins, missing dates stated
  never invented) and "طباعة ملصق مقارنة معالم
  سلسلة تقدم معالم السلسلة" prints a one-sheet
  poster (mine/theirs earned counts, per-milestone
  verdicts, decorative non-QR pattern). Before any
  import both buttons explain to import first.
  Pure
  `wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareShareText`
  / `posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareData`.
  Local-only, no global ranking, progress/history
  untouched.
- 80 codes (4750 -> 4830): P2694-P269E (cylinder
  9/10 and generic injector data incompatible,
  exhaust aftertreatment fuel injector A and glow
  plug circuits, with hot-exhaust and pressurised
  fuel fire-risk caveats) and P2831-P2875
  (shift fork A-E position circuits, incorrect
  neutral, stuck and unrequested movement,
  position correlation, clutch A/B pressure
  discharge/charge/engagement/disengagement,
  shift fork A/B actuators, clutch pressure too
  high, engagement/disengagement timing and stuck
  clutch, with limp-mode, creep and
  qualified-technician caveats). Existing codes
  skipped; no reserved/undocumented codes added.

## [5.9.0] - 2026-12-14

### Added

- Milestone dates streak milestones compare history
  streak milestones export/import/compare: "تصدير
  معالم سلسلة تقدم معالم السلسلة JSON" downloads
  the 3/5/10 milestones with first-earning dates,
  remaining wins and countdown; importing a
  classmate's file validates it (foreign/invalid
  files rejected, earned counts recomputed, dates
  never invented) and compares side by side,
  earlier first-earning date wins. Pure
  `wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesExport`
  / `...Import` / `...CompareText`; empty history
  explains how to start. Local-only, no global
  ranking, progress/history untouched.
- 80 codes (4670 -> 4750): P2554-P2590
  (throttle/fuel inhibit low/high, coolant level
  sensor and low level, PTO speed selector 2,
  A/C module MIL request, turbo boost position
  A/B, direct ozone reduction catalyst
  temperature/deterioration/efficiency, idle speed
  selector, turbo speed, vacuum reservoir, hood
  switch, cruise front distance, fuel additive
  module requests; ISO/SAE reserved P255F/P256F
  skipped), P260A-P260D/P260F (PTO control and
  engaged lamp, EVAP monitoring processor),
  P261A-P261D (coolant pump B), P262A-P263B
  (pilot injection learning, power off timer,
  sensor reference voltage G, MIL control low/
  high), and P268A-P2693 (injector and high
  pressure fuel pump calibration not learned,
  cylinder 1-8 injector data incompatible), with
  hot coolant/exhaust, turbo, pressurised fuel
  and injector-coding safety caveats.

## [5.8.0] - 2026-12-14

### Added

- Milestone dates streak milestones compare history
  streak milestones 3/5/10: "معالم سلسلة تقدم
  معالم السلسلة" with share text and printable
  poster shows 3/5/10 consecutive milestones
  comparisons where you were ahead in more
  milestones, based on the best local streak, with
  first-earning dates, remaining wins and countdown
  from the current streak. Pure
  `wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestones`
  / `...Text` / `...ShareText` /
  `posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesData`;
  empty history explains how to start. Local-only,
  no global ranking, progress/history untouched.
- 80 codes (4590 -> 4670): fuel-cell U3559-U3576
  (air inlet/charge-air cooler/expander sensors,
  cathode backpressure/bypass valves, hydrogen
  supply and anode inlet pressure sensors, anode
  multifunction/drain/header-drain valves and
  heaters, stack coolant temperature/mixing valve/
  differential pressure), emissions P2415-P2447
  (O2 sample error/swapped signals, EVAP switching/
  vent valves, HC adsorption catalyst, EGR cooling
  valve, exhaust temperature too high, secondary
  air sensors/valves/pumps both banks), particulate
  trap P2453/P2455, and P2539-P2553 (low pressure
  fuel sensor, torque management request A/B,
  throttle/fuel inhibit), with hydrogen (flammable,
  ventilated area, no flame leak test, qualified
  technician), hot exhaust and pressurised fuel
  safety caveats. P2448-P2452/P2454 and P2456+
  skipped (not in the generic list checked).

## [5.7.0] - 2026-12-14

### Added

- Milestone dates streak milestones compare history
  streak share text and printable poster:
  "مشاركة سلسلة تقدم معالم السلسلة" and
  "طباعة ملصق سلسلة تقدم معالم السلسلة" share/print
  the longest/current run of consecutive milestones
  comparisons where you were ahead in more milestones
  than your classmate. Pure
  `wallMilestoneDatesStreakMilestonesCompareHistoryStreakShareText` /
  `posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakData`;
  empty history explains how to start. Local-only,
  no global ranking, progress/history untouched.
- 80 codes U3509-U3558 (4510 -> 4590, contiguous):
  control module input power C circuit low/high/
  intermittent, control module cooling fan circuit,
  control module missing calibration, high voltage
  system interlock circuits B-P, and hydrogen tank
  high pressure/temperature sensors and tank A/B/C
  valves, with HV interlock (never bypass the loop,
  qualified technician) and hydrogen (flammable,
  ventilated area, no flame leak test, qualified
  technician) safety caveats.

## [5.6.0] - 2026-12-14

### Added

- Milestone dates streak milestones compare history
  best streak: "أطول سلسلة تقدم بمعالم السلسلة"
  shows the longest/current run of consecutive
  milestones comparisons where you were ahead in
  more milestones than your classmate, highlighted
  in the history text, its share text and its
  printable poster. Pure
  `wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak` /
  `...CompareHistoryStreakText`; a tie or loss
  breaks the run, empty history explains how to
  start. Local-only, no global ranking,
  progress/history untouched.
- 80 codes U050B-U050E, U052F-U0530, U054C-U0550,
  U055F-U0560, U0566-U0579, U057B-U057D, U0580,
  U0585-U0586, U058B-U058D, U05A0-U05AC,
  U05B2-U05BA, U05BD-U05C1, U0901, U3036 and
  U3500-U3508 (4430 -> 4510; existing codes and
  reserved/undocumented gaps skipped): invalid
  data from moveable roof B, door H, wireless
  charging A/B, object detection maintenance A/B,
  seat G/H/J/K/L, side obstacle C/D, electronic
  brake booster A/B, image processing sensors
  A-L, vehicle motion A/B, lighting drivers A-D,
  battery charger C/D, off-board charger, haptic,
  active grille shutters A-D, transmission fluid
  pump B, EVAP leak detection, NOx A/B/C and
  reductant quality/heater, particulate, NH3,
  safety integration, charge air cooler pump,
  engine disconnect clutch, thermal management,
  comfort displays, driver monitoring, front/rear
  radar, localization/mapping, night vision,
  trailer backup assist, interior lighting B,
  active radiator airflow and ion sense modules,
  plus communication authentication signal
  performance and control module input power
  A/B/C circuits, with brake, HV, ADAS, lighting,
  cooling and exhaust safety caveats. Titles
  verified against generic U-code references;
  original Arabic throughout.

## [5.5.0] - 2026-12-14

### Added

- Milestone dates streak milestones compare history
  poster: "طباعة ملصق سجل مقارنات معالم السلسلة"
  prints a one-sheet poster of the local last-20
  dates streak milestones comparison history (latest
  8 comparisons, overall ahead/behind/tied totals,
  older-count line, deterministic decorative non-QR
  pattern). Pure
  `posterWallMilestoneDatesStreakMilestonesCompareHistoryData`;
  empty history explains how to start. Local-only,
  no global ranking, progress/history untouched.
- 80 codes U0321-U032A, U0330-U0351, U049B-U04B6,
  U04BA-U04C0 and U0500 (4350 -> 4430; U032B-U032F
  and U0352-U0354 skipped as undocumented/conflicting
  in the references checked, U04B7-U04B9 skipped as
  an undocumented gap): software incompatibility
  with ride level, body, instrument panel, HVAC,
  auxiliary heater, immobilizer, security, steering
  angle/column, A/C compressor, tire pressure,
  acceleration sensor, gear shift B, radio, hybrid
  battery pack sensor, restraints, battery charger A,
  remote function, hybrid/EV battery interface A-P,
  engine disconnect clutch, brake booster, battery
  energy C, thermal management and active grille
  shutter A-D modules, plus invalid data received
  from tachograph, battery charger A/B, glow plug 2,
  ozone catalyst temperature, transmission range,
  coolant pump, hybrid/EV battery interface A-C and
  E-P, particulate sensors A/B, planetary gear, brake
  blending, brake system B, catalyst heater, switch
  inputs A-C, park lock, drive motor clutch, battery
  management and communication modules, with HV,
  brake, steering, restraints, cooling and exhaust
  safety caveats. Titles verified against generic
  U-code references; original Arabic throughout.

## [5.4.0] - 2026-12-14

### Added

- Milestone dates streak milestones compare history:
  importing a classmate file now also saves the 3/5/10
  dates ahead-streak milestones comparison to a local
  history (newest first, capped 20), with
  "سجل مقارنات معالم سلسلة الأسبقية" listing overall
  ahead/behind/tied totals, a share text, and a confirmed
  clear that leaves progress and milestones untouched.
  Pure
  `wallMilestoneDatesStreakMilestonesCompareHistoryAdd` /
  `...HistoryText` / `...HistoryShareText` /
  `...HistoryClear`; history is included in progress
  export/import/reset. Local-only, no global ranking.
- 80 codes U0270-U027C, U0284-U0285, U028A-U0290,
  U029F-U02C1 and U030A-U0320 (4270 -> 4350; existing
  codes skipped, U027D-U0283 skipped with no confident
  generic definition in the references checked): lost
  communication with image processing sensor L, seat
  switch/control modules, lighting drivers, haptic,
  battery/off-board chargers, active grille shutters,
  transmission fluid pump B, active aerodynamic modules,
  EVAP leak detection, NOx/reductant/particulate/NH3,
  safety integration, engine sound, charge-air cooler
  pump, engine disconnect clutch, thermal management,
  turbo boost control/sensors, hybrid battery coolant
  pumps, driver monitoring, front/rear radar, EVAP purge
  pump, localization/mapping, night vision, trailer
  backup assist, interior lighting and active radiator
  airflow, invalid data from hybrid battery interface D,
  and software incompatibility with EVAP/glow plug/
  reductant/NOx/fuel pump/drive motor/battery energy/
  4WD clutch/ABS/dynamics/park brake/brake/steering/
  transmission range/DC-DC/parking assist/accessory/
  power steering modules, with HV, brake, steering,
  lighting, cooling and driver-assistance caveats.

## [5.3.0] - 2026-12-14

### Added

- Milestone dates streak milestones compare share/poster:
  after importing a classmate file, "مشاركة مقارنة
  معالم سلسلة الأسبقية" shares the side-by-side 3/5/10
  dates ahead-streak milestones comparison (earlier
  first-earning date wins) with the code count and site
  URL, and "طباعة ملصق مقارنة معالم سلسلة الأسبقية"
  prints a one-sheet poster (decorative non-QR pattern).
  Pure
  `wallMilestoneDatesStreakMilestonesCompareShareText` /
  `posterWallMilestoneDatesStreakMilestonesCompareData`;
  pressing share/poster before an import shows a guard
  message explaining how to start. Read-only, local-only,
  no global ranking, progress/history untouched.
- 80 codes U017B-U017F, U0180-U018A, U0190-U0198,
  U019A-U019F, U01A0-U01BF, U020A-U020D, U022E-U022F and
  U0265-U026F (4190 -> 4270; existing codes skipped,
  reserved U022A-U022D/U023F skipped, nothing added
  without a confident generic definition in the
  references checked): lost communication with
  restraints sensors L-N and seat belt pretensioners,
  lighting/headlamp leveling, radio/antenna/audio/disc/
  television/computer/entertainment/telephone/telematic,
  tachograph, battery charger A, glow plug 2, ozone
  catalyst temperature, transmission range and coolant
  pump modules, hybrid/EV battery interface modules
  A-P, battery monitor, particulate sensor B, planetary
  gear, brake blending/brake system B, catalyst/fuel
  heaters, switch inputs, park lock, battery charger B,
  charge-air cooler pump B, DC/DC C, drive motor clutch,
  battery management, moveable roof B, door H, wireless
  charging, object detection and image processing
  sensors A-K, with SRS, high-voltage, brake, lighting
  and driver-assistance safety caveats.

## [5.2.0] - 2026-12-14

### Added

- Milestone dates streak milestones export/import/compare:
  "تصدير معالم سلسلة الأسبقية JSON" downloads the 3/5/10
  consecutive milestone-dates ahead-streak milestones with
  first-earning dates (missing dates stay empty, never
  invented), and "استيراد معالم سلسلة أسبقية زميل JSON"
  validates a classmate file (foreign files rejected,
  earned counts recomputed) and compares milestones side
  by side, earlier first-earning date wins. Pure
  `wallMilestoneDatesStreakMilestonesExport` /
  `wallMilestoneDatesStreakMilestonesImport` /
  `wallMilestoneDatesStreakMilestonesCompareText`; an
  empty history explains how to start. Read-only,
  local-only, no global ranking, progress/history
  untouched.
- 80 codes P2606, P2609, P2611-P2613, P264A-P264E,
  P2655-P2659, P265A-P265E, P2660-P2669, P266A-P266E,
  P2670-P2679, P267A-P267E, P2680-P2689, P273A-P273B,
  P278A-P278E, U0139, U0150 and U0170-U017A
  (4110 -> 4190; existing codes skipped, nothing added
  without a confident generic definition in the
  references checked): intake air heater B/system and
  A/C refrigerant distribution valve (P2606-P2613, P2607/P2608 skipped as duplicate allocation of P0544/P0545),
  rocker arm actuator position sensors A/B both banks
  and bank 2 actuators (P264A-P267E), fuel shutoff
  valve B, fuel mode lamp, actuator supply voltage B/C,
  injection pump timing/calibration, air cleaner inlet,
  coolant degassing/bypass valves and fuel supply
  heater (P2665-P2689), transmission friction elements
  G/H and kickdown switch (P273A-P278E), and lost
  communication with suspension module B, gateway E and
  restraints sensors A-K (U0139-U017A), with oil-level/
  pressure, hot-heater, refrigerant, high-pressure fuel,
  hot-coolant and SRS safety caveats.

## [5.1.0] - 2026-12-14

### Added

- Milestone dates streak milestones: "معالم سلسلة
  الأسبقية بالتواريخ" shows 3/5/10 consecutive
  milestone-dates comparisons where you were ahead in
  more milestones, based on the best local streak, with
  the date each milestone was first earned, remaining
  wins, and a countdown from the current streak, plus
  share text and a printable one-sheet poster (decorative
  non-QR pattern). Pure
  `wallMilestoneDatesStreakMilestones` /
  `wallMilestoneDatesStreakMilestonesText` /
  `wallMilestoneDatesStreakMilestonesShareText` /
  `posterWallMilestoneDatesStreakMilestonesData`; an
  empty history explains how to start. Local-only, no
  global ranking, progress/history untouched.
- 80 codes P2289-P2296, P2336-P2347, P2400-P2414,
  P2500-P2538 and P2600-P2605 (4030 -> 4110; P2297-P2335
  already existed and were skipped, and P2415+ was not
  added without a confident generic definition in the
  references checked): injector control pressure too
  high/low/erratic and fuel pressure regulator 2
  (P2289-P2296), cylinders 1-12 above knock threshold
  (P2336-P2347), EVAP leak detection pump, fuel cap
  sensor, EGR performance and O2 exhaust sample error
  (P2400-P2414), generator lamp, charging voltage, ECM
  power input/relay sense, event data recorder, A/C
  pressure sensor B and requests, vacuum reservoir and
  ignition switch positions (P2500-P2538), and coolant
  pump control plus intake air heaters A/B
  (P2600-P2605), with high-pressure fuel/oil, knock,
  refrigerant, charging and hot-coolant safety caveats.

## [5.0.0] - 2026-12-14

### Added

- Milestone dates history streak share/poster: "مشاركة
  سلسلة الأسبقية بالتواريخ" shares the longest/current
  run of consecutive local milestone-dates comparisons
  where you were ahead in more milestones, and "طباعة
  ملصق سلسلة الأسبقية بالتواريخ" prints it as a
  one-sheet poster (decorative non-QR pattern). Pure
  `wallMilestoneDatesHistoryStreakShareText` /
  `posterWallMilestoneDatesHistoryStreakData`; an empty
  history explains how to start. Local-only, no global
  ranking, progress/history untouched.
- 80 codes P2176, P2186 and P2205-P2288 (3950 -> 4030;
  P2177-P2185, P2187-P2199, P2200-P2204 and P2270-P2273,
  P2279-P2280 already existed and were skipped):
  throttle idle position not learned (P2176), coolant
  temperature sensor 2 intermittent (P2186), NOx sensor
  heater/sense bank 1 and full bank 2 family
  (P2205-P2225), barometric pressure (P2226-P2230),
  O2 signal shorted to heater, positive/negative current
  control and reference voltage (P2231-P2256),
  secondary air control A/B (P2257-P2260), turbo bypass,
  boost not detected and boost performance (P2261-P2263),
  water in fuel sensor and condition (P2264-P2269),
  O2 stuck lean/rich sensor 3 and swapped signals
  (P2274-P2278), and air leaks plus injector control
  pressure sensor/too high (P2281-P2288), with
  hot-exhaust, pressurised-fuel and high-pressure-oil
  safety caveats.

## [4.9.0] - 2026-12-14

### Added

- Milestone dates history best streak: "أطول سلسلة أسبقية
  بالتواريخ" shows the longest run of consecutive local
  milestone-dates comparisons where you were ahead in more
  milestones than your classmate, plus the current run and
  wins of total; the streak is also highlighted in the
  history text, its share text, and its printable poster.
  Pure `wallMilestoneDatesHistoryBestStreak` /
  `wallMilestoneDatesHistoryStreakText`; an empty history
  explains how to start. Local-only, no global ranking,
  progress/history untouched.
- 80 codes P2092-P2095 and P2100-P2175 (3870 -> 3950;
  P2096-P2099 already existed and were skipped):
  camshaft position actuator A/B control bank 2
  (P2092-P2095), throttle actuator motor, forced
  idle/shutdown/limited-power/limited-RPM protection,
  control module, stuck open (critical) / stuck closed,
  sensor minimum/maximum stop performance, motor current
  and throttle body range (P2100-P2119), throttle/pedal
  position sensors D/E/F and A-F voltage correlations
  (P2120-P2140), EGR throttle/vent control
  (P2141-P2145), fuel injector group A-D supply voltage
  (P2146-P2157), vehicle speed sensor B and A/B
  correlation (P2158-P2162), exhaust pressure regulator
  vent (P2169-P2171), and sudden/steady high/low airflow
  (P2172-P2175, sudden high airflow critical), with
  stuck-throttle, hot-exhaust, and pressurised-fuel
  safety caveats.

## [4.8.0] - 2026-12-14

### Added

- Milestone dates compare history poster: "طباعة ملصق سجل
  مقارنات التواريخ" prints the local history of the last 20
  milestone-dates comparisons as a one-sheet poster (overall
  ahead/behind/tied milestone totals plus the latest 8
  comparisons, decorative non-QR pattern). Pure
  `posterWallMilestoneDatesHistoryData`; an empty history
  explains how to start. Local-only, no global ranking,
  progress/history untouched.
- 80 codes P2009-P2091 (3790 -> 3870, skipping P2072-P2074
  whose generic definitions conflict between references):
  intake manifold runner control/position circuits both banks
  (P2009-P2023), EVAP fuel vapor temperature sensor
  (P2024-P2028), fuel fired heater (P2029-P2030), exhaust
  gas temperature sensors (P2031-P2036, P2080-P2087),
  reductant (AdBlue) pressure/temperature sensors, injectors,
  air pump and supply control (P2037-P2064), fuel level
  sensor B (P2065-P2069), intake manifold tuning valve and
  its position sensor (P2070-P2071, P2075-P2079), and
  camshaft position actuator control bank 1 (P2088-P2091),
  with aftertreatment/AdBlue and hot-exhaust safety caveats.

## [4.7.0] - 2026-12-14

### Added

- Milestone dates compare history: importing a classmate's
  milestone-dates JSON now also saves the comparison to a
  local history (newest first, capped at 20) with a saved-
  count confirmation. "سجل مقارنات تواريخ المعالم" lists
  past comparisons (date, earned milestones each side,
  ahead/behind/tied per milestone) with an overall summary;
  share text and confirmed clear buttons beside it; the
  history is included in progress export/import/reset.
  Pure `wallMilestoneDatesHistoryAdd` /
  `wallMilestoneDatesHistoryText` /
  `wallMilestoneDatesHistoryShareText` /
  `wallMilestoneDatesHistoryClear`. Local-only, no global
  ranking, progress untouched.
- 80 codes (3710 -> 3790): hybrid/EV battery modules
  186-256 performance P0FB9-P0FFF, completing the
  sequential module allocation that started at module 1
  (P0F00); P1xxx codes are manufacturer-specific and are
  not added as generic. Plus documented generic
  P2000-P2008 (NOx adsorber and particulate filter
  efficiency below threshold both banks, intake manifold
  runner control stuck open/closed both banks and circuit
  open bank 1), with HV and aftertreatment safety caveats.

## [4.6.0] - 2026-12-14

### Added

- Milestone dates compare share/poster: after importing a
  classmate's milestone-dates JSON, "مشاركة مقارنة تواريخ
  المعالم" shares the side-by-side first-earning-date
  comparison (3/5/10 milestones, earlier date wins) with
  site URL and code count, and "طباعة ملصق مقارنة تواريخ
  المعالم" prints it as a one-sheet poster (decorative
  non-QR pattern). Pure
  `wallMilestoneDatesCompareShareText` /
  `posterWallMilestoneDatesCompareData`; pressing either
  before an import explains how to start. Local-only, no
  global ranking, progress/history untouched.
- 80 codes P0F69-P0FB8 (3630 -> 3710, no skips): hybrid/EV
  battery modules 106-185 performance, continuing the
  sequential module allocation from modules 1-105, with HV
  caveats (compare module voltage/capacity/temperature
  live against the rest of the pack before any verdict).

## [4.5.0] - 2026-12-14

### Added

- Milestone dates import/compare: "استيراد تواريخ معالم
  زميل JSON" validates a classmate's exported milestone-
  dates file (foreign/invalid files rejected, earned counts
  recomputed, missing dates never invented) and compares
  first-earning dates of the 3/5/10 streak milestones side
  by side (earlier date wins, locked remaining wins shown).
  Pure `wallMilestoneDatesImport` /
  `wallMilestoneDatesCompareText`; read-only, local-only,
  no global ranking, progress/history untouched.
- 80 codes P0F19-P0F68 (3550 -> 3630, no skips): hybrid/EV
  battery modules 26-105 performance, continuing the
  sequential module allocation from modules 1-25, with HV
  caveats (compare module voltage/capacity/temperature
  live against the rest of the pack before any verdict).

## [4.4.0] - 2026-12-14

### Added

- Milestone dates JSON export: "تصدير تواريخ المعالم
  JSON" downloads a local JSON file with the
  first-earning date of each 3/5/10 streak milestone
  (earned/locked, remaining wins, best/current streak,
  wins of comparisons; missing dates exported as empty
  with `dateRecorded: false`, never invented). Pure
  `wallMilestoneDatesExport`; empty history explains how
  to start instead of downloading. Local-only, no global
  ranking, progress/history untouched.
- 80 codes P0EC9-P0F18 (3470 -> 3550, no skips):
  refrigerant distribution valve A stuck open and
  valve B stuck/control/over-temperature, battery
  temperature and voltage multiple-sensor correlation,
  hybrid battery E/F voltage, generator phase X/Y/Z
  current, battery pack B-F deterioration, charger
  coupler temperature sensor B and coupler temperature
  too high (critical: stop charging), battery energy
  control module B, discharge performance, drive motor
  A control module and motor C over-temperature
  (critical), coupler unlock disabled with high voltage
  present (critical: never force the coupler), drive
  motor C temperature sensor, charger input voltage
  sensors B/C, serial data gateway MIL request, and
  battery modules 1-25 performance, with HV caveats.

## [4.3.0] - 2026-12-14

### Added

- Milestone dates share text and printable poster:
  "مشاركة تواريخ المعالم" shares the first-earning date
  of each 3/5/10 streak milestone (remaining wins for
  locked ones, missing dates never invented) with the
  code count and site link, and "طباعة ملصق تواريخ
  المعالم" prints a one-sheet poster with earned/locked
  milestones, best streak, and a decorative non-QR
  pattern. Pure `wallMilestoneDatesShareText`/
  `posterWallMilestoneDatesData`; local-only, no global
  ranking, progress untouched.
- 80 codes P0E79-P0EC8 (3390 -> 3470, no skips):
  coolant bypass valve A stuck open/closed and valve B
  control circuit/stuck, auxiliary cooling coolant
  temperature sensor A, battery charger B temperature
  (critical: stop charging), input voltage/current and
  input sensors, drive motor A/B inverter voltage
  sensor B, DC/DC converter voltage sensor C, current
  sensors B/C, converter B performance and over
  temperature (critical), auxiliary cooling performance,
  A/C compressor motor voltage sensor B, current sensor
  and phase U/V/W current sensors (high current
  critical), A/C refrigerant temperature sensors A/B
  (never vent refrigerant), compressor speed sensor,
  and A/C power supply relay control, with HV caveats.

## [4.2.0] - 2026-12-14

### Added

- Milestone earning dates: each earned 3/5/10 streak
  milestone now shows the date it was first earned
  (chronological scan of the local wall-comparison
  history; entries without a valid date say so instead
  of inventing one) in the milestones text, share text,
  and printable poster, plus a dedicated
  "تواريخ تحقيق المعالم" button listing earned dates
  and remaining wins for locked milestones. Pure
  `wallMilestoneDatesText`/`wallMilestoneEarnedSuffix`;
  local-only, no global ranking, progress untouched.
- 80 codes P0E28-P0E78 (3310 -> 3390; P0E43 skipped,
  no documented generic definition): drive motor
  inverter temperature sensor H, internal battery
  monitor performance, battery charger A fuse and
  high-voltage fuses B/C (critical: never bypass or
  substitute), DC/DC converter voltage sensors A/B,
  pack coolant pump speed too high/low, control-pilot
  warning light and charge status indicators A/B,
  pack voltage sense E-H, DC/DC temperature sensor C
  and enable intermittent, charger control module
  processor performance, charge connector temperature
  A too high (critical: stop charging), charge mode
  control, charger enable/control circuits, charging
  precharge contactor and control (critical: stuck
  closed/open, never bypass), generator torque
  delivered performance, control pilot signal
  frequency too low/high, internal isolation fault
  (critical), coolant bypass valve A control, all
  with HV caveats.
- Arabic guide
  `docs/guides/wall-milestone-dates-hybrid-fuses.md`
  (49 guides), linked from the web-features guide.

## [4.1.0] - 2026-12-14

### Added

- Wall milestone countdown share text + printable poster:
  "مشاركة العد التنازلي" shares how many consecutive
  comparison wins remain from the current run to the next
  unearned 3/5/10 streak milestone, with earned count,
  best streak, and the site URL; "طباعة ملصق العد
  التنازلي" prints a one-sheet countdown poster (needed
  wins, best/current streak, earned milestones;
  all-earned state celebrates, empty history explains
  how to start instead). Pure
  `wallMilestoneCountdownShareText`/
  `posterWallMilestoneCountdownData`; local-only, no
  global ranking, decorative pattern explicitly not a
  QR code, progress untouched.
- 80 codes P0DD8-P0E27 (3230 -> 3310): cell balancing
  circuits L-N, auxiliary transmission fluid pump A
  motor over-temperature, charge status indicator B,
  pack cell voltage low/high (critical: never charge or
  jump a deeply discharged pack, stop charging on high
  cell voltage), pack coolant control valve C,
  pedestrian alert control module, generator inverter
  temperature sensors B/C, generator phase correlation
  and position learn, battery charger coolant valve,
  generator phase U/V/W current sensors and phase
  circuits, generator inverter power supply A, pack
  coolant heaters A/B, pack coolant pump B and driver
  current/temperature, drive motor inverter temperature
  sensor G, all with HV caveats.
- Arabic guide
  `docs/guides/wall-countdown-share-poster-hybrid-balancing.md`
  (48 guides), linked from the web-features guide.

## [4.0.0] - 2026-12-14

### Added

- Wall milestone countdown in the garage tab: a
  «العد التنازلي للمعلم القادم» button counts the
  consecutive comparison wins still needed from the
  current run to reach the next unearned 3/5/10 streak
  milestone (a broken run restarts the countdown), and
  the countdown line also appears in the milestones
  text, share text, and printable poster; all-earned
  and empty-history states explain themselves,
  local-only, progress untouched.
- 80 codes P0D84-P0DD7 (3150 -> 3230; P0D95-P0D98
  skipped, no documented generic definition): charger
  input intermittent, charging output voltage too high
  (critical), coupler status indicators A-C, charger A
  cooling performance, charger input frequency, coupler
  lock control, coupler temperature sensor A, coupler
  lock position sensor, drive motor B inverter voltage
  sensor A, pack/inverter voltage correlation A/B,
  isolation fault (critical), cell balancing
  performance and balancing circuits A-K, all with HV
  caveats.
- Arabic guide
  `docs/guides/wall-milestone-countdown-hybrid-coupler.md`
  (47 guides), linked from the web-features guide.

## [3.9.0] - 2026-12-14

### Added

- Wall streak milestones share text + printable poster:
  "مشاركة معالم السلسلة" shares the local 3/5/10 milestone
  summary with the site URL, and "طباعة ملصق معالم
  السلسلة" prints a one-sheet milestones poster (earned/
  locked with remaining consecutive wins and best streak;
  empty history explains how to start instead). Pure
  `wallStreakMilestonesShareText`/
  `posterWallStreakMilestonesData`; local-only, no global
  ranking, decorative pattern explicitly not a QR code,
  progress untouched.
- Dataset expanded from 3070 to 3150 codes (+80, original
  Arabic, titles verified against generic-code references;
  pure additions): P0D34-P0D83 — hybrid/EV battery system
  current, battery charger A input current/voltage sensors,
  14 volt output voltage/current sensors, charger output
  voltage/current sensors to the hybrid battery, charging
  connector proximity detection, charger 14V/output power
  performance and system discharge time too short/long
  (critical), battery pack cooling fan 2 sense and fan
  enable circuits, battery charger control module A
  performance, electric A/C compressor motor voltage
  sensor/voltage/current, control-module internal and
  output-driver temperature sensors, compressor phase
  U/V/W currents, and battery charger input circuit.
  Hybrid entries carry explicit high-voltage orange-circuit
  caveats; charging entries say try a known-good EVSE/cable
  and never use a damaged plug or bypass charging
  protection. Audit warning-free; validation/audit floor
  raised to 3150+; web/PWA cache bumped.
- Arabic guide
  `docs/guides/wall-streak-milestones-share-poster-hybrid-charger.md`
  (46 guides total).

## [3.8.0] - 2026-12-14

### Added

- Wall streak milestones: "معالم سلسلة التقدم" shows
  local milestone badges for best streaks of 3, 5 and 10
  consecutive comparison wins, with how many consecutive
  wins remain for locked milestones; earned milestones
  also appear in the streak share text and printable
  streak poster. Pure `wallStreakMilestones`/
  `wallStreakMilestonesText`; local-only, no global
  ranking, progress untouched.
- Dataset expanded from 2990 to 3070 codes (+80, original
  Arabic, titles verified against generic-code references;
  pure additions): P0CE4-P0D33 — battery pack coolant
  valve position sensor, electronics coolant pump A
  control/enable and temperature sensor A, control pilot
  circuit/charging switch A/ventilation switch, battery
  coolant pump A stuck (critical), charging positive and
  negative contactor A stuck/control circuits, charging
  high-voltage interlock, coolant valve B, control module
  date/time synchronization, battery charger A output/
  temperature/precharge/input voltage and current, charge
  indicators, drive motor A inverter voltage sensor A,
  and DC/DC converter over-temperature (critical) and
  current high. Hybrid entries carry explicit
  high-voltage orange-circuit caveats; stuck-closed
  contactor and interlock entries say never bypass them.
  Audit warning-free; validation/audit floor raised to
  3070+; web/PWA cache bumped.
- Arabic guide
  `docs/guides/wall-streak-milestones-hybrid-charging.md`
  (45 guides total).

## [3.7.0] - 2026-12-14

### Added

- Wall streak share text + printable poster: "مشاركة سلسلة
  التقدم" shares the local best/current streak summary with
  the site URL, and "طباعة ملصق سلسلة التقدم" prints a
  one-sheet streak poster (best/current streak, wins of
  total; empty history explains how to start instead).
  Pure `wallHistoryStreakShareText`/`posterWallStreakData`;
  local-only, no global ranking, decorative pattern
  explicitly not a QR code, progress untouched.
- Dataset expanded from 2910 to 2990 codes (+80, original
  Arabic, titles verified against generic-code references;
  pure additions): P0C94-P0CE3 — hybrid battery temperature
  sensors K completion and L-P, 14 volt power module
  current sensor B and A/B correlation, drive motor control
  module requested MIL, DC/DC converter step down/up
  voltage performance, hybrid battery charging/discharging
  voltage and current high (critical), drive motor A
  coolant temperature sensor and coolant pump control,
  charge port door A switch/position/unlock circuits,
  battery pack coolant temperature sensor B, drive motor A
  position sensor circuit C, and battery pack coolant
  control valve A. Hybrid entries carry explicit
  high-voltage orange-circuit caveats; charge-port entries
  say never force the door or bypass charging protection.
  Audit warning-free; validation/audit floor raised to
  2990+; web/PWA cache bumped.
- Arabic guide
  `docs/guides/wall-streak-share-poster-hybrid-charge.md`
  (44 guides total).

## [3.6.0] - 2026-12-14

### Added

- Wall comparison history best streak: "أطول سلسلة تقدم"
  shows the longest run of consecutive comparisons you won
  in the local history plus your current run; the streak is
  also highlighted in the history text, its share text and
  the printable history poster. Pure
  `wallHistoryBestStreak`/`wallHistoryStreakText`;
  local-only, no global ranking, progress untouched.
- Dataset expanded from 2830 to 2910 codes (+80, original
  Arabic, titles verified against generic-code references;
  pure additions): P0C44-P0C93 — hybrid battery pack
  coolant temperature sensor completion and coolant pump
  control/supply, drive motor A/B position exceeded
  learning limit, drive motor A/B and generator position
  sensor circuits A/B, hybrid battery temperature sensor
  correlations A/B through G/H and temperature sensors
  G-K, motor electronics coolant pump A/B performance,
  battery discharge/precharge time too short/long
  (critical), and drive motor/generator inverter voltage
  too high (critical). All entries carry explicit
  high-voltage orange-circuit caveats; precharge and
  inverter-voltage entries say do not keep restarting.
  Audit warning-free; validation/audit floor raised to
  2910+; web/PWA cache bumped.
- Arabic guide
  `docs/guides/wall-history-streak-hybrid-position.md`
  (43 guides total).

## [3.5.0] - 2026-12-14

### Added

- Wall comparison history printable poster: "طباعة ملصق سجل
  المقارنات" prints/saves a one-sheet poster of the local
  history (ahead/tied/behind summary, latest comparisons
  with dates/percents/scores/verdicts, site URL as plain
  text; empty history explains how to start instead).
  Pure `posterWallHistoryData`; local-only, no global
  ranking, decorative pattern explicitly not a QR code.
- Dataset expanded from 2750 to 2830 codes (+80, original
  Arabic, titles verified against generic-code references;
  pure additions): P0BF4-P0C43 — drive motor B phase
  V/W current sensors completing B, U-V-W correlation,
  drive motor A/B current, phase circuits, inverter power
  supply and per-phase over-temperature (critical),
  position-sensor-not-learned, torque-delivered
  performance, auxiliary transmission fluid pump module/
  phase/current/driver/stall/feedback, hybrid battery
  state-of-charge high, inverter/battery cooling
  performance, battery temperature sensor F, DC/DC
  converter temperature sensors A/B, and pack coolant
  temperature sensor. All entries carry explicit
  high-voltage orange-circuit caveats; over-temperature
  and stall entries say stop safely and do not keep
  restarting. Audit warning-free; validation/audit floor
  raised to 2830+; web/PWA cache bumped.
- Arabic guide
  `docs/guides/wall-history-poster-hybrid-phase.md`
  (42 guides total).

## [3.4.0] - 2026-12-14

### Added

- Wall comparison history share + clear: "مشاركة سجل
  المقارنات" shares/copies a summary of the local history
  (count, ahead/tied/behind, one line per comparison, site
  URL and code count; empty history explains how to start
  instead of sharing nothing), and "مسح سجل المقارنات"
  clears only the history key after a confirmation showing
  the saved count — progress itself is untouched. Pure
  `wallHistoryShareText`/`wallHistoryClear`; local-only, no
  global ranking.
- Dataset expanded from 2670 to 2750 codes (+80, original
  Arabic, titles verified against generic-code references;
  pure additions): P0BA4-P0BF3 — hybrid battery
  voltage-sense channels V-Z completing A-U, pack voltage
  variation (load-test guidance: a weak module can look
  fine at rest), cooling-fan supply voltage and fan sense,
  battery temperature sensor E, generator inverter
  temperature sensor, drive motor inverter temperature
  sensors C-F, and drive motor phase U/V/W current sensors
  (A complete, B started). All entries carry explicit
  high-voltage orange-circuit caveats; a lone odd channel
  points to its wiring, not a dead cell. Audit
  warning-free; validation/audit floor raised to 2750+;
  web/PWA cache bumped.
- Arabic guide
  `docs/guides/wall-history-share-clear-hybrid-vz.md`
  (41 guides total).

## [3.3.0] - 2026-12-14

### Added

- Wall comparison history: importing a classmate's wall JSON
  now also saves the comparison to a local history (newest
  first, capped at 20) under the achievement wall — the
  "سجل مقارنات الجدارين" button lists past comparisons with
  dates, both percents/scores and verdicts, plus a
  ahead/tied/behind summary. Pure
  `wallCompareHistoryAdd`/`wallCompareHistoryText`; stored
  locally only, included in progress export/import/reset,
  no global ranking, local progress untouched.
- Dataset expanded from 2590 to 2670 codes (+80, original
  Arabic, titles verified against generic-code references;
  pure additions): hybrid battery voltage-sense channels
  F-U, P0B54-P0BA3 (circuit/range/low/high/intermittent per
  channel), continuing channels A-E from v3.2.0. All entries
  carry explicit high-voltage orange-circuit caveats; a
  lone odd channel points to its wiring, not a dead cell.
  Audit warning-free; validation/audit floor raised to 2670+;
  web/PWA cache bumped.
- Arabic guide `docs/guides/wall-history-hybrid-sense-fu.md`
  (40 guides total).

## [3.2.0] - 2026-12-14

### Added

- Wall comparison share text + printable poster: after
  importing a classmate's wall JSON, two new buttons appear
  beside the import button — "مشاركة مقارنة الجدارين"
  (Web Share/clipboard text with both sides' tiles/percent/
  hall score, verdict with signed percent/score differences,
  only-mine/only-theirs tiles, site URL) and "طباعة ملصق
  مقارنة الجدارين" (one-sheet printable comparison poster,
  decorative non-QR pattern). Pure `wallCompareShareText`/
  `posterWallCompareData`; read-only, local progress
  untouched, no global ranking.
- Dataset expanded from 2510 to 2590 codes (+80, original
  Arabic, titles verified against generic-code references;
  pure additions): P0B04-P0B53 — auxiliary transmission
  fluid pump completion (phase V/W currents, supply voltage,
  hydraulic leakage, control module), hybrid battery pack
  current sensor B + A/B correlation, pack voltage sense
  B/C/D, hybrid battery A-D voltage (unstable/low/high),
  high-voltage service disconnect circuit (critical: never
  bypass the disconnect or its safety lock), motor
  electronics coolant pump B control, and hybrid battery
  voltage sense A-E channels. All hybrid entries carry
  explicit high-voltage orange-circuit caveats.
  Audit warning-free; validation/audit floor raised to 2590+;
  web/PWA cache bumped.
- Arabic guide
  `docs/guides/wall-compare-share-poster-hybrid-sense.md`
  (39 guides total).

## [3.1.0] - 2026-12-14

### Added

- Achievement wall comparison: importing a wall JSON file now
  also shows your local wall side by side with the imported
  snapshot — earned/total, percent and hall score for both,
  a verdict (yours ahead / imported ahead / tie, by percent
  then score) with signed percent/score differences, and the
  tiles only you have, only they have, and shared. Pure
  `wallCompare`/`wallCompareText`; read-only, local progress
  untouched, no global ranking.
- Dataset expanded from 2430 to 2510 codes (+80, original
  Arabic, titles verified against generic-code references;
  pure additions): hybrid completion P0AB4-P0AFF — battery
  air-temperature sensor B completion, engine mount B, hybrid
  system performance, battery voltage-sense A and current
  sensor A, powertrain MIL request, battery temperature
  sensors B/C/D, cooling fan 3, battery airflow and airflow
  valve A, positive/negative contactor control and precharge
  contactor circuits (stuck closed/open), drive-motor
  inverter temperature sensors A/B, 14-volt module internal
  over-temperature, battery system voltage (unstable/low/
  high), pack sensor module, pack temperature too low, and
  voltage too low for step-up/step-down conversion — plus
  auxiliary transmission fluid pump phase U/V currents
  P0B00-P0B03. All hybrid entries carry explicit
  high-voltage orange-circuit caveats (contactors/precharge
  critical: start from the 12V battery, never bypass a
  contactor, stuck-closed means HV present when off).
  Audit warning-free; validation/audit floor raised to 2510+;
  web/PWA cache bumped.
- Arabic guide `docs/guides/wall-compare-hybrid-contactors.md`
  (38 guides total).

## [3.0.0] - 2026-12-14

### Added

- Achievement wall progress import: a «استيراد تقدم الجدار JSON»
  button beside the wall export button reads a previously exported
  `obd-arabic-wall-<date>.json` file, validates it (app/kind/
  localOnly/tiles), and displays a read-only snapshot summary
  (earned/total, percent, rank, hall score, earned tiles, next
  locked goal, export date) for comparison with classmates.
  Import never overwrites local progress; invalid or foreign
  files are rejected with an Arabic message.
- Dataset expanded from 2350 to 2430 codes (+80, original
  Arabic, titles verified against generic-code references;
  existing codes skipped): hybrid P0A51-P0AB3 — drive motor
  A/B and generator current sensors, phase U/V/W currents,
  inverter performance, battery-energy MIL request, motor
  electronics over-temperature, battery cooling fan 1 stuck
  on/low/high, 14-volt power module current/voltage, drive
  motor/generator performance, inverter cooling performance,
  DC/DC converter performance, high-voltage fuse, battery
  temperature sensor A, isolation sensor, and battery air
  temperature sensors A/B — all with explicit high-voltage
  orange-circuit caveats (isolation/fuse critical: never
  touch, never bypass, qualified hybrid technician).
  Audit warning-free; validation/audit floor raised to 2430+;
  web/PWA cache bumped.
- Arabic guide `docs/guides/wall-import-hybrid-currents.md`
  (37 guides total).

## [2.9.0] - 2026-12-14

### Added

- Achievement wall progress export: a «تصدير تقدم الجدار JSON»
  button beside the wall share/poster buttons downloads a local
  JSON file (`obd-arabic-wall-<date>.json`) with completion
  percent, earned/total tiles, rank, hall score, next locked
  goal, and per-tile earned/detail state. Explicitly local-only
  (`localOnly: true`), no account or server; clipboard/message
  fallback if download fails.
- Dataset expanded from 2270 to 2350 codes (+80, original
  Arabic, titles verified against generic-code references;
  reserved codes skipped): chassis stability/indicator
  completion C0054-C008A (steering signals C/D, multi-axis
  acceleration, stability active-too-long/general, 2/4WD
  status, brake temperature, delivered/requested torque, TCS
  PWM/switch/mode, low tire pressure/diameter, variable-effort
  steering, ABS/brake/TPMS/traction/dynamics indicators) with
  brake-fluid-first, tire-pressure-first and level-ground
  calibration checks; plus hybrid P0A10-P0A50 (DC/DC converter
  status/enable, engine mount A, motor/generator torque,
  temperature and position sensors incl. over-temperature and
  overspeed, drive motor B control module) and P0A98/P0AA4/
  P0AA5 (battery cooling fan 2 stuck on, negative contactor
  stuck closed/open), all with explicit high-voltage orange-
  circuit caveats. Exact C meaning can vary by manufacturer.
  Audit warning-free; validation/audit floor raised to 2350+;
  web/PWA cache bumped.
- Arabic guide `docs/guides/wall-export-chassis-hybrid.md`
  (36 guides total).

## [2.8.0] - 2026-12-14

### Added

- Achievement wall printable poster: a «طباعة ملصق الإنجازات»
  button beside the wall share button prints (or saves as PDF) a
  one-sheet poster of the local achievement wall — completion
  percent and earned/total tiles, rank and hall score, earned
  tile names, and the next locked goal (or wall complete) — with
  the site URL as plain text. Even a fresh wall prints at 0%
  with the first goal. Explicitly local-only, no global ranking;
  the square pattern stays decorative and explicitly not a QR
  code.
- Dataset expanded from 2194 to 2270 codes (+76, original
  Arabic, titles verified against generic-code references): the
  remaining generic body codes B00B7-B00E8 (driver/passenger
  seat occupant position sensors A-E, passenger occupant
  classification A-E with track/recline sensors, seatbelt and
  restraint malfunction/disable indicators and switch, and
  second/third-row pretensioners B/C), all with explicit SRS
  safety caveats (never probe deployment loops with a
  multimeter, disconnect battery and wait per the manufacturer
  manual, qualified technician); plus generic chassis codes
  C0001-C0053 (TCS channel valves, ABS inlet/outlet/hydraulic
  release per wheel, ABS pump motor, brake booster and stop
  lamp control, tone wheels/wheel-speed sensors and supplies,
  brake pedal/pressure/booster sensors, brake fluid and lining
  wear, steering wheel position sensor signals A/B) with
  brake-fluid-first and qualified-brake-technician checks.
  Exact B/C meaning can vary by manufacturer more than
  powertrain codes. Audit warning-free; validation/audit floor
  raised to 2270+; web/PWA cache bumped.
- Arabic guide `docs/guides/achievement-poster-body-chassis.md`
  (35 guides total).

## [2.7.0] - 2026-12-14

### Added

- Achievement wall («جدار الإنجازات 🧱») in the garage tab:
  one tile per study badge (earned/locked) plus weekly-champion,
  season-leader, daily-round streak and hall-score tiles, with a
  completion percentage, the next locked goal, and share text
  (Web Share/clipboard). Explicitly local-only, no global ranking.
- Dataset expanded from 2114 to 2194 codes (+80, original
  Arabic, titles verified against generic-code references):
  the control-module/power/ignition family U3000-U3035 (module
  internal/shutdown/wake-up, VIN mismatch, battery voltage,
  accessory/retained power, input power A-D and ground A-D,
  ignition switch and input/output position circuits, wake-up
  A/B, power correlation, module disable/feedback, and message
  authentication/security-certificate codes), with voltage-drop
  under load, battery/charging-first, parasitic-draw and
  software/configuration-matching first checks; plus restraints
  completion B002A/B003A-B/B004A-B, pretensioner B/C
  B007A-B007F, side restraints sensors 4-6 B009A-B009F,
  occupant classification/position B00A0-B00A1 and driver-seat
  classification/track/recline sensors B00B0-B00B6, all with
  explicit SRS safety caveats (never probe deployment loops
  with a multimeter, disconnect battery and wait per the
  manufacturer manual, qualified technician). Exact meaning of
  U3xxx codes depends on which module stored them. Audit
  warning-free; validation/audit floor raised to 2190+;
  web/PWA cache bumped.
- Arabic guide `docs/guides/achievement-wall-module-codes.md`
  (34 guides total).

## [2.6.0] - 2026-12-14

### Added

- Hall of fame printable poster: a «طباعة ملصق قاعة المشاهير»
  button beside the hall share button prints (or saves as PDF) a
  one-sheet poster of the local hall board — rank and hall score,
  level and earned badges, archived weekly champions/most titles
  and season leader, daily-round correct days/streak and best
  study streak — with the site URL as plain text. Even a fresh
  board prints with the starting rank. Explicitly local-only, no
  global ranking; the square pattern stays decorative and
  explicitly not a QR code.
- Dataset expanded from 2034 to 2114 codes (+80, original
  Arabic, titles verified against generic-code references):
  the lost-communication smart-sensor/actuator family continued
  U0650-U069F (exhaust pressure valves, EGR sensors/temperature,
  diesel intake airflow, boost/bypass position and turbo speed,
  HVAC cabin actuators, fuel rail bank 2/reductant/oil
  temperature+level, charge-air cooler, low-pressure fuel,
  coolant pumps/heater/fans 3-4, ion sense, fuel level,
  transmission fluid pressure, disconnect clutch, barometric,
  extra throttle/pedal, catalyst/exhaust temperature and
  pressure, humidity, hybrid battery coolant pumps, particulate
  pressure C/D), with power/ground and local digital-signal
  (SENT/LIN/CAN) first checks, overheating caution on coolant
  pumps, manual oil-level check for U0668, and HV cautions on
  hybrid entries. Audit warning-free; validation/audit floor
  raised to 2100+; web/PWA cache bumped.
- Arabic guide `docs/guides/hall-poster-smart-sensors.md`
  (33 guides total).

## [2.5.0] - 2026-12-14

### Added

- Hall of fame page («قاعة المشاهير 🌟») in the garage tab: one
  local board combining study badges/level/XP, archived weekly
  champions and the season leader, daily-round correct days and
  current streak, and best study streak, with a combined hall
  score/rank and share text. Explicitly local-only, no global
  ranking.
- Dataset expanded from 1954 to 2034 codes (+80, original
  Arabic, titles verified against generic-code references),
  breaking 2000 codes: the lost-communication smart-sensor/
  actuator family U0600-U064F (oil/fuel/particulate pressure,
  throttle/pedal, MAP/MAF, boost, intake temperature, coolant
  bypass/pumps/fans, reductant, exhaust temperature, A/C
  refrigerant sensors/valves, hybrid/EV coolant and battery
  current sensors, EVAP, wastegate, EGR/intake-runner position),
  with power/ground and local digital-signal (SENT/LIN/CAN)
  first checks, an urgent actual-oil-pressure check for U0600,
  and HV cautions on hybrid entries. Audit warning-free;
  validation/audit floor raised to 2020+; web/PWA cache bumped.
- Arabic guide `docs/guides/hall-of-fame-smart-sensors.md`
  (32 guides total).

## [2.4.0] - 2026-12-14

### Added

- Champion poster variant: a «طباعة ملصق بطل الموسم» button
  under the champion history prints (or saves as PDF) a
  one-sheet poster honouring the local season leader — name,
  weekly titles, appearances and points (10 per title + 1 per
  appearance), plus the runner-up — with the site URL as plain
  text, and a matching share text. Explicitly local-only, no
  global ranking; the square pattern stays decorative and
  explicitly not a QR code; an empty season explains itself
  instead of printing nothing.
- Dataset expanded from 1880 to 1954 codes (+74, original
  Arabic, titles verified against generic-code references):
  the invalid-data-received family continued U0518-U059F
  (door switches C-G, door window motors A-G, heated steering
  wheel, rear gate, rain sensing, side obstacle detection,
  entrapment, image processing, headlamps, parking assist,
  running boards, entertainment, seats, interior lighting,
  impact classification, remote start, front display/controls
  interfaces, special-purpose modules, seat switches, audio
  amplifier B, speech recognition, rear camera, hybrid/
  converter modules, NOX sensors; ISO/SAE reserved codes
  skipped), with the same implausible-vs-lost-communication
  checks. Audit warning-free; validation/audit floor raised
  to 1950+; web/PWA cache bumped.
- Arabic guide `docs/guides/champion-poster-invalid-data.md`
  (31 guides total).

## [2.3.0] - 2026-12-14

### Added

- Season standings printable poster: a «طباعة ملصق ترتيب
  الموسم» button under the champion history prints (or saves
  as PDF) a one-sheet poster of the local season table —
  ranked points (10 per title + 1 per appearance), titles and
  appearances, plus your personal daily-round correct days and
  streak — with the site URL as plain text. Explicitly
  local-only, no global ranking; the square pattern stays
  decorative and explicitly not a QR code; an empty season
  explains itself instead of printing nothing.
- Dataset expanded from 1810 to 1880 codes (+70, original
  Arabic, titles verified against generic-code references):
  the invalid-data-received family continued U0455-U0517
  (restraints occupant classification, coolant temperature,
  information centers, head-up display, parking assist,
  audible alert, compass, navigation, rear HVAC, fuel cell,
  starter/generator, restraints sensors A-N, seatbelt
  pretensioners, lighting, radio/audio/disc, telephone,
  telematics, door modules A-G, folding/movable roof, seat
  modules A-D, yaw rate, mirrors, remote actuation, door
  switches A/B; ISO/SAE reserved codes skipped), with the
  same implausible-vs-lost-communication checks. Audit
  warning-free; validation/audit floor raised to 1880+;
  web/PWA cache bumped.
- Arabic guide `docs/guides/season-poster-invalid-data.md`
  (30 guides total).

## [2.2.0] - 2026-12-14

### Added

- Season standings share text: a «مشاركة ترتيب الموسم» button
  under the champion history shares/copies the local season
  table (ranked points, titles and appearances, plus your
  personal daily-round correct days and streak) via the Web
  Share API with clipboard fallback. Explicitly local-only, no
  global ranking; an empty season explains itself instead of
  sharing nothing.
- Dataset expanded from 1743 to 1810 codes (+67, original
  Arabic, titles verified against generic-code references):
  the invalid-data-received family U0400-U0454 (ECM/PCM, TCM,
  gear shift, throttle, ABS, vehicle dynamics, brakes,
  steering, body, instrument panel, immobilizer, steering
  angle, tire pressure, gateways A-E, restraints, and more),
  with causes/checks distinguishing implausible data from lost
  communication (check companion codes, voltage, source live
  data and software/calibration match before replacing any
  module). Audit warning-free; validation/audit floor raised
  to 1810+; web/PWA cache bumped.
- Arabic guide `docs/guides/season-share-invalid-data.md`
  (29 guides total).

## [2.1.0] - 2026-12-14

### Added

- Season standings: a local season table under the champion
  history, computed from archived weekly champions of the
  current calendar year (10 points per title + 1 per bracket
  appearance, ties broken by titles then appearances), with
  your personal daily-round correct days and current streak.
  Local-only, no global ranking.
- Year codes calendar poster: a printable one-sheet calendar
  collecting every day of the current year (12 months, leap-
  year correct) with its date-seeded code of the day (same for
  everyone), plus a shareable text listing the year month by
  month. The square pattern stays decorative and explicitly
  not a QR code.
- Dataset expanded from 1676 to 1743 codes (+67, original
  Arabic, titles verified against generic-code references):
  lost-communication modules continued (column lock, digital
  audio C/D, entrapment, image processing, headlamp, parking
  assist B, entertainment, seat E/F, impact classification,
  remote start, displays/interfaces, special-purpose modules,
  seat switches, speech recognition, rear camera,
  U0236-U0264), hybrid/converter lost-communication modules
  (radiator anti-tamper, transmission fluid pump, DC/AC and
  AC/DC converters, hybrid powertrain, NOX sensors,
  U0286-U029E), and software-incompatibility codes
  U0300-U0309. Audit warning-free; validation/audit floor
  raised to 1740+; web/PWA cache bumped.
- Arabic guide `docs/guides/season-year-poster.md`
  (28 guides total).

## [2.0.0] - 2026-12-14

### Added

- Champion history across weeks: finished weekly tournament
  champions are archived locally (one entry per week, first
  result stands, capped at 52 weeks) with a history list and
  most-titles summary under the bracket; included in the
  progress backup. Local-only, no global ranking.
- Month codes calendar poster: a printable calendar collecting
  every day of the current month with its date-seeded code of
  the day (same for everyone) and Arabic meaning, plus a
  shareable text listing the month. The square pattern stays
  decorative and explicitly not a QR code.
- Dataset expanded from 1593 to 1676 codes (+83, original
  Arabic, titles verified against generic-code references):
  vehicle communication bus families completed (high/medium/low
  speed CAN and buses A-E: performance, open, low, high and
  shorted lines, U0003-U0072) and lost-communication modules
  (door switches and window motors A-G, heated steering wheel,
  rear gate, rain sensing, cruise front distance sensor,
  U0215-U0235); U0002 corrected to high-speed CAN bus
  performance (was duplicating the low-speed title). Audit
  warning-free; validation/audit floor
  raised to 1660+; web/PWA cache bumped.
- Arabic guide `docs/guides/champions-month-poster.md`
  (27 guides total).

## [1.9.0] - 2026-12-14

### Added

- Weekly tournament 8-player option: the local bracket now offers
  4 or 8 players; the 8-player format adds quarterfinals before
  the semifinals and final, played through the duel quiz on one
  device, week-scoped and local-only as before. Ties are
  replayed and only the current match's players can advance.
- Week codes archive poster: a printable poster collecting the
  week's seven daily codes (Monday to Sunday, each the same
  date-seeded code of the day for everyone) with meanings in one
  sheet for the institute board or study notebook, plus a
  shareable text listing the week. The square pattern stays
  decorative and explicitly not a QR code.
- Dataset expanded from 1524 to 1593 codes (+69, original
  Arabic, titles verified against generic-code references):
  cylinder deactivation completed — cylinder 4 exhaust valve
  control (P3429-P3432), cylinders 5-12 deactivation/intake and
  exhaust valve control circuits (P3433-P3496, oil
  level/viscosity/pressure first checks), and cylinder
  deactivation system bank 2 (P3497). Audit warning-free;
  validation/audit floor raised to 1590+; web/PWA cache bumped.
- Arabic guide `docs/guides/tournament8-week-poster.md`
  (26 guides total).

## [1.8.0] - 2026-12-14

### Added

- Duel best-of series: the 2-player quiz gains a format picker —
  single match, or best-of-five "first to 3 match wins" with a
  series champion announced as soon as a player reaches three
  wins, then a fresh-series rematch. Ties count for neither.
  Still local-only.
- Poster code-of-the-day variant: a daily printable poster
  carrying the same date-seeded code of the day for everyone
  (meaning, system, severity, safest first check) plus a
  shareable text. The square pattern stays decorative and
  explicitly not a QR code.
- Weekly tournament bracket: a local 4-player single-elimination
  bracket (two semifinals, then a final) played through the duel
  quiz on one device, saved locally scoped to its week and
  included in the progress backup; ties are replayed, and a new
  week starts a new tournament. Local-only, no global ranking.
- Dataset expanded from 1460 to 1524 codes: pressure control
  solenoid H intermittent/control-circuit family completed
  (P281A-P281E), solenoid J (P281F, P2820-P2827) and K
  (P2828-P2829, P282A-P282F, P2830), O2 sensor
  range/performance and negative-voltage families
  (P2A00-P2A11), and cylinder deactivation system bank 1 with
  cylinders 1-6 intake/exhaust valve control circuits
  (P3400-P3428, oil level/viscosity/pressure first checks).
  Titles verified against generic-code references; audit
  warning-free. Validation/audit floor raised to 1520+;
  web/PWA cache bumped.
- Arabic guide `docs/guides/tournament-daily-poster.md`
  (25 guides total).

## [1.7.0] - 2026-12-13

### Added

- Duel system picker and rematch: the 2-player quiz can focus on
  one system (questions stay inside it), and a rematch button
  restarts with the same players/rounds/system while tracking the
  series record (wins/ties) across matches. Still local-only.
- Daily-round streak and share text: daily results are kept as a
  local history (one entry per date, first result stands), the
  consecutive-correct-day streak is shown, and a spoiler-free
  share text (never includes the answer) can be shared/copied so
  friends can still play the same daily round. History is
  included in the progress backup whitelist.
- Printable poster / share card in the garage tab: an Arabic
  poster with the code count, feature list, and the site URL as
  plain text, plus a copyable share text. The square pattern on
  the poster is decorative only and explicitly labelled not a
  QR code (no external QR library, nothing scannable faked).
- Dataset expanded from 1396 to 1460 codes: torque-converter
  clutch pressure-control solenoid family (P2756-P2764),
  input/turbine speed sensor B (P2765-P2768), TCC circuit
  low/high (P2769-P2770), 4WD low switch (P2771-P2774),
  upshift/downshift switches (P2775-P2782), torque-converter
  temperature too high (P2783, critical), input speed A/B
  correlation and clutch/actuator overtemperature and adaptive
  learning limits (P2784-P2789), gate-select/gear-shift
  direction circuits (P2790-P2795), auxiliary transmission
  fluid pump (P2796-P2799), transmission range sensor B,
  A/B correlation and alignment (P2800-P2806), and pressure
  control solenoids G (P2807-P2815) and H (P2816-P2819).
  Titles verified against generic-code references; audit
  warning-free. Validation/audit floor raised to 1460+;
  web/PWA cache bumped.
- Arabic guide `docs/guides/duel-daily-poster.md`
  (24 guides total).

## [1.6.0] - 2026-12-13

### Added

- Daily seeded guess round: "جولة اليوم" in the guess game is
  generated from a date-only seed at fixed medium level, so
  everyone opening the site that day gets the same case and
  options; one scored attempt per day, stored locally.
- "Did you mean" suggestion chips in search: when a typo'd query
  returns few results, nearest vocabulary words from the dataset,
  Saudi dialect aliases, and glossary are offered as tappable
  corrected queries. Code-like queries stay exact.
- Two-player pass-and-play quiz in the study tab: named players
  alternate questions on one device (3/5/10 each, 10 points per
  correct answer), winner/tie announced, last result stored
  locally and included in the progress backup. No global ranking.
- Dataset expanded from 1326 to 1396 codes: torque-management
  feedback signal B (P2641-P2644), rocker-arm actuator A/B
  bank 1 (P2645-P2654, oil-level/pressure first checks),
  transmission friction-element apply time A-F (P2700-P2705),
  shift solenoid F (P2706-P2710), unexpected gear disengagement
  and hydraulic leakage (P2711-P2712), pressure-control
  solenoids D/E/F full families (P2713-P2739), transmission
  fluid temperature sensor B (P2740-P2744), intermediate shaft
  speed sensors B/C (P2745-P2752), and transmission fluid
  cooler control (P2753-P2755). Titles verified against
  generic-code references; audit warning-free.
  Validation/audit floor raised to 1390+; web/PWA cache bumped.
- Arabic guide `docs/guides/daily-duel-suggestions.md`
  (23 guides total).

## [1.5.0] - 2026-12-13

### Added

- "Guess the fault" difficulty levels and timed mode: easy (full
  clues + system hint, 10 points, 60s), medium (no vehicle,
  15 points, 45s), hard (complaint only, 25 points, 30s);
  optional countdown with a speed bonus up to 10 points, and a
  timeout counts as a wrong answer and reveals the root cause.
  Local score/streak unchanged in spirit and still on-device only.
- Arabic text-to-speech for lesson/guide summaries in the learning
  path: each lesson speaks its title, goal/guide summary, try-it
  codes with meanings, and checkpoint question (speechSynthesis,
  ar-SA), with stop button and honest no-Arabic-voice fallback.
- Arabic typo-tolerant fuzzy search: letter folding (hamza forms,
  ة/ه, ى/ي, ؤ/و, ئ/ي, tatweel, repeated letters) plus a bounded
  edit-distance pass (1 edit for medium words, 2 for long) that
  only runs when exact search is nearly empty; approximate hits
  are labelled, exact results rank first, and Saudi dialect slang
  matching tolerates typos too.
- Dataset expanded from 1258 to 1326 codes: ignition coils E-L
  primary low/high and secondary (P2312-P2335), lost
  communication with door/roof/seat/steering-column/mirror/remote
  modules (U0199-U0214, with door-harness and water-ingress
  checks), ECM engine-off timer (P2610), cam/crank signal output
  and throttle-position output circuits (P2614-P2622), injector
  control pressure regulator (P2623-P2625), wideband O2 pumping
  current trim both banks (P2626-P2631), fuel pump B control and
  A/B low flow (P2632-P2636), and torque-management feedback
  signal A (P2637-P2640). Titles verified against generic-code
  references; audit warning-free. Validation/audit floor raised
  to 1320+; web/PWA cache bumped.
- Arabic guide `docs/guides/levels-voice-fuzzy.md` (22 guides
  total).

## [1.4.0] - 2026-12-13

### Added

- Case-linked quiz in the case-study tab: three questions per case
  (expected code set, safest first check, key lesson) with
  near-duplicate-filtered options, 70% pass mark, and explanations
  from the case steps after scoring.
- Simulator freeze-frame snapshot export: current RPM/coolant/MAF/
  STFT/LTFT values plus scenario codes can be sent to the workshop
  job card or attached to the printable diagnostic report, clearly
  labelled educational simulation values, not a real vehicle reading.
- "Guess the fault" game tab: complaint + vehicle + simulated live
  data clues, choose the likeliest code set; 10 points per correct
  answer plus a streak bonus, local score/streak persisted on-device
  and included in the progress backup.
- Arabic text-to-speech for code explanations in the detail view
  (speechSynthesis, ar-SA, Arabic voice preferred) with stop button
  and an honest fallback message when no Arabic voice is installed.
- Dataset expanded from 1194 to 1258 codes: higher-load lean/rich
  and stuck O2 signal (P2191-P2199), NOx sensor bank 1
  (P2200-P2204), rear O2 stuck lean/rich (P2270-P2273), intake leak
  and MAF restriction (P2279-P2280), O2 out of range on deceleration
  and pedal incompatibility (P2297-P2299), ignition coils A-D
  primary low/high and secondary (P2300-P2311), and hybrid
  HV interlock variants, engine failed to start, control modules,
  battery power-off/charge/temperature/deterioration/replace,
  cooling fans 1-2, temperature sensor, contactors, and voltage
  isolation fault (P0A0B-P0AA6, explicit high-voltage caveats).
  Titles verified against generic-code references; audit
  warning-free. Validation/audit floor raised to 1250+;
  web/PWA cache bumped.
- Arabic guide `docs/guides/game-and-voice.md` (21 guides total).

## [1.3.0] - 2026-12-13

### Added

- Teacher exam quality pass: distractors that are near-duplicates of
  the answer or of another option (token similarity >= 0.6 or
  substring containment, e.g. low/high titles of the same circuit)
  are rejected, so questions are not ambiguous; each question now
  carries an explanation (meaning, common cause, first check) and a
  printable explanation sheet is available next to the answer key.
- Case-study library in the web page: 12 realistic Arabic diagnostic
  stories (lean vacuum leak, single-cylinder misfire, stuck-open
  thermostat, EVAP cap leak, catalyst killed by neglected misfire,
  crank-sensor no-start, slipping belt charging, shift solenoid,
  ABS wheel-speed wiring, contaminated MAF, fan-relay overheating,
  low-battery network codes), clearly labelled illustrative
  training cases, revealed step by step
  (complaint -> codes -> tests -> root cause -> lesson) with code
  chips linking to each code's page.
- Live-data simulator with animated gauges (RPM, coolant, MAF,
  STFT, LTFT) and six fault-injection scenarios (normal reference,
  vacuum leak, misfire, rich, stuck-open thermostat, overheating),
  deterministic pure logic, clearly labelled educational sample
  values, not a real vehicle connection.
- Dataset expanded from 1137 to 1194 codes: wastegate solenoid B
  high (P0250), up/down shift switch and 5-6 shift (P0827-P0829),
  transmission pressure high and MIL-request circuit
  (P0869, P0898-P0899), gate/gear-shift control errors and
  intermittent circuits (P0908-P0909, P0919, P0941, P0959),
  shift solenoids C-F and fluid-pressure sensors E/F
  (P0980-P0999), fuel-additive and body module A lost communication
  (U0118, U0141), hybrid motor-electronics cooling, DC/DC converter
  and HV interlock (P0A00-P0A0A, with high-voltage safety caveats),
  post-catalyst fuel trim (P2096-P2099), and off-idle/idle
  lean-rich (P2177-P2180, P2187-P2190). Code pattern widened to
  allow hex letters (P0Axx) in core, audit, tests, and voice search.
  Validation/audit floor raised to 1190+; web/PWA cache bumped.
- Arabic guide `docs/guides/cases-and-simulator.md` (20 guides total).

### Fixed

- P0972-P0979 corrected to shift solenoids A/B/C control circuits
  (range/low/high); they were mislabelled as pressure-control
  solenoids D/E. P0248/P0249 corrected to wastegate solenoid B
  range/performance and circuit low (P0250 is circuit high).
  Audit remains warning-free.

## [1.2.0] - 2026-12-13

### Added

- Spaced-repetition flashcards (SM-2 lite) in the web quiz tab:
  again/hard/good/easy grading, intervals of 1 day, 6 days, then
  ease-scaled, lapse handling, a daily due queue with stats, and the
  existing flashcard know/miss buttons feeding the same schedule
  (`obd-srs`, on-device only).
- Local progress backup in the garage tab: export all whitelisted
  on-device progress (favourites, lessons, quizzes, SRS schedule,
  sessions, board, theme) to a JSON file or copyable text, import
  from file or pasted text with validation and a confirm-before-
  overwrite step, and a double-confirmed reset. Nothing is sent to
  any server.
- Teacher/classroom mode: printable multiple-choice exam (5-30
  questions, meaning/first-check/cause) generated from a system or a
  learning-path lesson, optional fixed seed for reproducible papers,
  and an answer key printed on its own separate page. Labelled
  plainly as classroom practice/self-study, not an official exam or
  accreditation from SJAHI or any body.
- Saudi workshop dialect search: 41 curated slang aliases (بواجي,
  بلف الحرارة, طرمبة بنزين, دبة التلوث, حساس القربة, نتعة القير,
  لمبة المكينة, سخانات الديزل…) mapped to standard terms, systems
  and suggested codes, ranked first with an explanatory note; example
  chips under the search box.
- Dataset expanded from 1067 to 1137 codes: fuel volume/shutoff and
  engine-position (P0001-P0009), HO2S heater bank 1 sensor 3 and
  boost control A with turbine overspeed (P0042-P0049), HO2S heater
  bank 2 sensor 3 and air-assisted injector (P0063-P0067), oxygen
  sensor 3 families for both banks plus fuel delivery/timing and
  fuel temperature/composition (P0142-P0149, P0162-P0169), timing
  reference signal B and glow-plug module low (P0375-P0379, P0383),
  glow-plug module and cylinders 1-12 with module communication
  (P0670-P0684), and transmission brake-switch, gear 6 ratio, TCM
  engine-speed output, mode switch and intermediate shaft speed
  (P0719, P0724, P0729, P0737-P0739, P0790-P0794).
  Validation/audit floor raised to 1120+; web/PWA cache bumped.
- Arabic guide `docs/guides/study-and-classroom.md` (19 guides total).

### Fixed

- P0062 corrected to HO2S heater control circuit (bank 2 sensor 3);
  it was mislabelled as heater resistance bank 2 sensor 4.
- P0384 corrected to glow plug control module control circuit high;
  it duplicated P0683's communication-circuit title. Audit is
  warning-free again.

## [1.1.0] - 2026-12-13

### Added

- Lesson-linked quizzes in the learning path: five questions per lesson
  drawn from its try-it codes and system, 70% pass mark, results stored
  on-device, passing marks the lesson done. Printable completion summary
  that states plainly it is a self-study summary, not an official
  certificate or accreditation from SJAHI or any body.
- Diagnostic sessions: save a decision-tree result locally, resume it,
  delete it, or send it to the workshop job card / diagnostic report.
- Gamified garage («كراجي»): XP and levels from lessons, quiz answers,
  flashcards, streak, saved sessions and favourites; nine badges;
  deterministic weekly challenge; leaderboard that is explicitly
  local-only on the device.
- Interactive Arabic glossary tab (42 terms) searchable by scan-tool
  abbreviation or Arabic word, plus tappable term chips in code detail
  that jump to the term's explanation.
- Search performance: tokenised AND search with debounced input and
  lazy rendering (60 cards, "show more"), and a PWA install-prompt
  helper with manual-install fallback text.
- Dataset expanded from 985 to 1067 codes: transmission clutch/gear-lever
  position, clutch-pedal switches A/B, fluid-pressure sensors B/C/D,
  park/neutral and drive switches, traction-control input, TCM
  communication/power-relay families, reverse/upsift/downshift switches.
  Validation floor 1030+; web/PWA cache bumped.
- Arabic guide `docs/guides/garage-and-glossary.md` (18 guides total).

### Fixed

- All six duplicate-English-title audit warnings: P0185-P0188 titles
  corrected to circuit/range/low/high, P0631 is the TCM VIN code,
  U0119 is the fuel-cell control module (with high-voltage caution),
  and EBCM second-circuit/malfunction records are now distinct.
  `scripts/audit_data.py` now reports no warnings.

## [1.0.0] - 2026-12-13

### Added

- Learning path for SJAHI students in the web page: ten ordered lessons
  linking Arabic guides, try-it codes and a checkpoint question each,
  with progress bar and completion stored only on the device.
- Interactive diagnostic decision trees (misfire, lean mixture, no-start,
  overheating): one question per step, back/restart, explicit safety
  stops, ending in the safest next check — guidance, never a definitive
  diagnosis.
- Printable Arabic workshop job-card generator: vehicle, complaint,
  codes with meanings and first checks, checks done, result, technician,
  odometer and signature lines. VIN is optional and masked in preview
  and print.
- Printable flashcard deck (cut-out cards) and study sheet from
  favourites, history, or a chosen system; per-system mini-quiz launched
  from the car explorer.
- Persisted dark-mode toggle (defaults to the system preference) and
  accessibility polish: skip link, visible focus, 44px touch targets,
  reduced-motion support, mobile layout fixes.
- `scripts/audit_data.py`: dataset quality audit (duplicates, ordering,
  field completeness, Arabic titles, terminology consistency, checklist
  references, safety caveats) with `--json`, wired into CI.
- Dataset expanded from 925 to 985 codes: turbo bypass valve, swapped O2
  signals, HO2S heater low/high/resistance completion, IAT sensor 2,
  barometric pressure, injector circuit/contribution for cylinders 2-12,
  and transmission brake/clutch switch, speed-sensor, shift-solenoid and
  shift-timing families. Validation floor 970+; web/PWA cache bumped.
- Arabic guide `docs/guides/learning-and-workshop.md` (17 guides total).

## [0.9.0] - 2026-12-13

### Added

- Creative offline web features: interactive SVG car/system explorer
  (click a system to filter its codes and see its guide), deterministic
  code of the day, daily quiz challenge with a localStorage study streak,
  flip flashcards with known/review tracking, side-by-side comparison of
  two codes with shared-root-cause hints, Arabic voice search via the Web
  Speech API with graceful fallback, Web Share API sharing, and a clearly
  labelled ELM327 adapter simulator with sample data (demo only, no real
  connection, never sends code-clearing commands). Arabic guide in
  `docs/guides/web-features.md`. Still one self-contained page plus PWA
  companions, no external dependencies.
- Dataset expanded from 875 to 925 codes: wastegate solenoid B,
  injection-pump fuel metering A/B, camshaft sensor B bank 2, cruise
  control input/vacuum/vent/servo families, alternative-fuel module
  memory, VIN programming and module-temperature codes, power-steering
  control, and intermittent-circuit variants. Validation floor 920+;
  web/PWA cache bumped.

## [0.8.0] - 2026-12-13

### Added

- Mode 06 on-board monitor test-result decoding in `decode`: CAN records
  (MID/TID/UASID, scaled value/min/max, pass/fail/not-run, remaining
  margin, supported-MID bitmasks) and the pre-CAN TID/CID layout with raw
  counts. Manufacturer-defined TIDs (>= 0x80) and unknown scaling are
  labelled honestly instead of guessed.
- Mode 09 calibration ID (`49 04`) and calibration verification number
  (`49 06`) decoding, with the honest note that CVNs compare against the
  manufacturer's reference, not a universal value.
- Per-code freeze-frame/live-data checklists (`data/checklists.json`) for
  P0300, P0171, P0174, P0420, P0128, P0442, P0455 and P0016: which PIDs
  to record, how to interpret them, steps and traps. Shown in CLI lookup
  and the web detail view; Arabic guide in
  `docs/guides/freeze-frame-checklists.md`.
- Arabic Mode 06 guide (`docs/guides/mode06.md`): record layout, margin
  interpretation, not-run results, pre-CAN limits, CAL ID/CVN, and honest
  inspection limits.
- Creative offline web tools in `docs/index.html`: symptom-checker wizard
  (guidance, not diagnosis), multi-code root-cause hints, client-side
  ELM327 paste decoder, student quiz/flashcards, dashboard with
  system/severity bars and code-family explorer, favourites/history,
  shareable `#P0300` links, and a printable Arabic diagnostic report.
  Still one self-contained file, no external dependencies.
- Dataset expanded from 813 to 875 codes: cooling 22 -> 36 (fan-speed
  sensor, thermostat heater, fan 3, cooling performance, ECT sensor 2),
  body 39 -> 72 (generic SRS deployment circuits, load limiters,
  restraints sensors, roll-over sensor, all with explicit safety
  caveats), plus cruise-control/brake-switch and air-temperature
  intermittent codes. Validation floor raised to 870+; web/PWA
  regenerated with a v0.8.0 cache version.

## [0.7.0] - 2026-12-13

### Added

- Mode 02 freeze-frame decoding in the ELM327 parser and `decode` command
  (`42 xx` replies, associated DTC from PID 02, snapshot PIDs decoded with
  the same SAE J1979 formulas, CAN headers supported).
- Readiness/monitor status decoding (Mode 01 PID 01): MIL state, stored
  DTC count, spark/compression ignition type, and supported/complete/
  incomplete continuous and non-continuous monitors with Arabic labels.
- Mode 09 VIN decoding (`49 02`, single or split replies). The VIN is
  masked by default in text and JSON output (`--show-vin` reveals it
  locally only) with an explicit privacy warning not to share it publicly;
  log summaries never carry the full VIN.
- Whole-log analysis: `obd-arabic decode --file log.txt` summarises an
  ELM327 session (unique DTCs by kind, per-PID sample counts and min/max
  ranges, adapter errors, readiness, freeze-frame DTC, masked VIN) in
  Arabic or `--json`.
- Arabic readiness-monitors and emissions-inspection preparation guide
  (`docs/guides/readiness-monitors.md`) with honest limits: clearing codes
  resets monitors, rules vary by jurisdiction, repair before inspection.
- Dataset expanded from 739 to 813 codes: automated-manual-transmission
  clutch/gate/shift actuators and position sensors, shift-lock solenoid,
  hydraulic pressure sensor/unit/pump relay, ASM control/mode circuits, and
  pressure-control solenoids A-E (P0900-P0979 families), all with original
  Arabic titles, causes, and safe first checks. Dataset-size validation
  raised to 800+ codes; web/PWA regenerated with a v0.7.0 cache version.

## [0.6.0] - 2026-12-13

### Added

- ELM327 raw-response parser (`obd_arabic.elm327`, pure parsing — no serial
  port, no vehicle connection, no code clearing): decodes Mode 03/07/0A
  stored/pending/permanent DTCs from SAE J2012 two-byte encoding and common
  Mode 01 PIDs with SAE J1979 formulas (RPM, speed, coolant/intake/ambient/
  oil temperatures, MAP, MAF, throttle, load, fuel trims, O2 sensor voltage
  with associated trim, fuel level, control-module voltage, and more), plus
  ATRV adapter voltage. Handles CAN headers, ISO-TP multi-frame lines,
  ELM327 indexed multi-line output, spaceless hex, command echoes, and
  adapter chatter (`NO DATA`, `?`, `SEARCHING...`, `UNABLE TO CONNECT`,
  negative responses) explained in Arabic instead of failing.
- `obd-arabic decode` command: paste adapter response lines as arguments or
  via stdin, get Arabic-labelled DTCs linked to dataset records (with
  shared-root-cause hints) and live-data values; `--json` supported.
- Arabic ELM327 guide (`docs/guides/elm327.md`): adapter safety, request/
  response structure, manual DTC and PID decoding, common adapter messages,
  and the tool's limits.
- Offline PWA for the web lookup on GitHub Pages: generated
  `docs/manifest.webmanifest`, `docs/sw.js` (cache-first, versioned by
  dataset size) and `docs/icon.svg`; the single `docs/index.html` still works
  standalone from a file with no external dependencies.
- Dataset expanded from 660 to 739 codes: injector cylinders 9-12, ignition
  coils K/L, timing-reference and CKP B families, catalyst temperature/heater
  and EGT sensors, purge-flow and EGR B/throttle families, brake-switch
  correlation, A/C evaporator and refrigerant loss, intake-air heaters,
  power-steering and brake-booster pressure sensors, and cruise-control
  input/switch codes, all with original Arabic titles, causes, and safe
  first checks. Dataset-size validation raised to 700+ codes.

## [0.5.0] - 2026-12-13

### Added

- Dataset expanded from 587 to 660 codes, strengthening the thinnest areas:
  chassis (ABS solenoids, wheel-speed range/performance, yaw/lateral/longitudinal
  acceleration sensors, EBCM relay/valve, brake switch, TPMS sensors) and a new
  body system (airbag deployment stages, side/curtain airbags, seatbelt sensors
  and pretensioners) with explicit SRS safety caveats — never probe deployment
  loops with an ordinary multimeter. C/B definitions vary by manufacturer more
  than powertrain codes; the README now says so plainly.
- `obd-arabic quiz` study mode: seeded multiple-choice quiz on code meanings
  (same-system distractors), `--count`, `--seed`, `--system`, and non-interactive
  `--answers` for automated checking, with tests.
- PyPI packaging readiness: full metadata (author Anas Alabdali, classifiers,
  project URLs), sdist/wheel built and verified locally to include the dataset;
  not uploaded to PyPI.
- Dataset-size validation raised to 650+ codes; web lookup regenerated (660).
- Multi-code lookup (`obd-arabic P0300 P0171`) with shared-root-cause
  co-occurrence hints, a "why not replace the part yet" misdiagnosis guide
  (P0420, P0171/P0174, O2 sensors, module/U codes), glossary acronyms paired
  with scan-tool labels and colloquial aliases (MAF/MAP/CKP/CMP/EVAP, B1S1),
  and quiz modes for safest-first-check and root-cause questions with trap
  explanations. Family coverage checked: P0010-P0025, P02xx, P0440-P0464,
  P05xx incl. P0560-P0563, P06xx, P07xx-P08xx, U/C/B all represented.

## [0.4.0] - 2026-12-13

### Added

- Dataset expanded from 375 to 587 common generic OBD-II codes, adding
  intake/exhaust valve-control solenoids, fuel composition and oil
  temperature sensors, cylinder contribution, secondary air and catalyst
  families, more EVAP and exhaust-pressure codes, fan/idle/battery-temperature
  codes, control-module/relay/reference-voltage families, transmission shift
  and pressure solenoids, and more lost-communication U-codes, all with
  original Arabic titles, causes, and safe first checks.
- Related-code suggestions on `lookup` (same family/system first;
  `--no-related` to hide), with core and CLI tests.
- Arabic freeze-frame and live-data (PID) reference guide with typical ranges
  and manufacturer-variation caveats (`docs/guides/freeze-frame-pids.md`).
- Arabic EVAP diagnostic guide and hybrid/EV safety-awareness guide
  (high-voltage warnings, no unsafe instructions).
- Printable Arabic workshop sheet of common codes and first checks
  (`docs/workshop-sheet.md`).
- Dataset-size validation raised to 450+ codes.

## [0.3.0] - 2026-12-13

### Added

- Dataset expanded from 236 to 375 common generic OBD-II codes, adding
  crank/cam correlation, turbo boost and wastegate, fuel temperature and
  rail pressure, knock sensor bank 2, glow plugs, transmission shift and
  pressure solenoids, and more lost-communication U-codes, all with original
  Arabic titles, causes, and safe first checks.
- `obd-arabic export` command: export codes to CSV (spreadsheet-friendly,
  UTF-8 with BOM) or JSON, to a file or stdout, filtered by system/severity.
- Arabic automotive diagnostics glossary (`docs/glossary.md`): freeze frame,
  fuel trim, closed/open loop, CAN bus, and more, explained simply.
- Three more Arabic diagnostic guides: no-start (crank/no-crank), ABS and
  wheel-speed sensors, and automatic transmission shifting
  (`docs/guides/`).
- Export command tests; dataset-size validation raised to 320+ codes.

## [0.2.0] - 2026-12-13

### Added

- Dataset expanded from 71 to 236 common generic OBD-II codes across 10
  systems, with original Arabic titles, causes, and safe first checks.
- Self-contained Arabic RTL web lookup (`docs/index.html`) with instant
  search, system/severity filters, and a code detail view; works offline on
  phones and is suitable for GitHub Pages. Regenerate with
  `scripts/build_web.py`.
- Arabic diagnostic workflow guides: misfire, lean/rich, cooling, and
  starting/charging (`docs/guides/`).
- `obd-arabic stats` command and `list --severity` filtering.
- Data-validation and web-page tests; GitHub issue templates and `ROADMAP.md`.

## [0.1.0] - 2026-12-13

### Added

- Initial release of the `obd-arabic` command-line tool.
- Lookup by exact code (including the bare-code shorthand, e.g. `obd-arabic P0300`).
- Keyword search across Arabic and English text.
- Listing filtered by system, by English key or Arabic name.
- `--json` output for lookup, search, and list.
- Bundled dataset of 60+ common generic OBD-II codes with Arabic explanations,
  severity, common causes, and suggested first checks.
- Unit tests and GitHub Actions CI.
