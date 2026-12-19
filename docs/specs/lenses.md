---
area: configuration-model
status: done
shipped: 2026-12-18
topic: "Lenses: companies with roles and name history, lens models, one lens per mount, one-time migration"
status_note: "lens model update decided 2026-12-16, being built (L18; phase plan L18.19): R0 dev test rows removed 2026-12-17 (V0022); P1 safety net tests 2026-12-17; A0 menu groups 2026-12-17 (V0023); A1a mount kinds and application area 2026-12-17 (V0024); A1b mount and lens screens 2026-12-17 (V0025); A2a one certainty list on the lens 2026-12-17 (V0026); A2b model dating fields and data 2026-12-17 (V0027, R1 answer Q1 applied); A2c model dating on the form, lists and caption 2026-12-17 (V0028); A2d model year, year_to and doubtful dropped 2026-12-17 (V0029); A3a-1 versions and generations, schema and data 2026-12-17 (V0030); A3a-2 versions and generations on the screens 2026-12-17 (V0031); A3b-1 focal and aperture on the lens, lens key on version, mount, generation, focal and area 2026-12-17 (V0032, FK2); A3b-2 focal and aperture on the lens form and list, gone from the model form and list 2026-12-17 (V0033); A3c-1 model focal fields and focal / aperture text dropped 2026-12-17 (V0034, FT); A3c-2 lens model link dropped, lenses added in the version form, read-only lens overview on the model form, no add button on the lenses list 2026-12-17 (V0035, IL, VS); A4a shutter tables, company unknown with the shutter-producer role, the unknown shutter and 625 option rows 2026-12-17 (V0036, USP, SR); A4b shutter screens (option table on Shutter lenses, Shutters list with sizes, shutter-producer role on the company form) 2026-12-17 (V0037), track A done; B0 export importer (tools/importer), Source and SourceKeyHistory (V0039, applied by the user with the backend stopped), pilot import clean on a DB copy 2026-12-17; B5 market prices 2026-12-17 (V0040: 3,766 prices, 3,765 thelensdb sources, 111 skipped; V0041: price table on the model form, Sources list); B1 dating details and new models 2026-12-18 (full export snapshot; V0042: the export dating on all models, 210 new models with version /v1; V0043: the eight dating fields on the lens and its form instead of from_year / to_year); B2 real mounts, generations, formats 2026-12-18 (V0044: 109 market prices of the new models; V0045: 34 image formats, 5 Fuji mounts, kinds of Visoflex, Mamiya C, Ricoh GXR, the generations of Leica R and Nikon F, adapter table, mount kind NOT NULL; V0046: thread size, default format, note and adapters on the mount form, format and image circle on the model form, Image Formats list); B7 names, model texts and model relations 2026-12-18 (V0047: summary on all 7,999 models, description, the English note of the source notes, milestone reasons, 579 names, 419 model relations incl. 295 SUCCESSOR; V0048: texts, name and relation tables on the model form); B6 companies, brands, builders 2026-12-18 (V0049: 123 new companies, 312 company relations, rare relation kinds as company notes, the brand Voigtländer with 3 ownerships, 321 builders; V0050: note, relations both ways and brand ownerships on the company form, Brands list, sold under and builders on the model form), B-Run 2 done; B3 versions, lenses, lens facts 2026-12-18 (V0051: 9,252 versions, 14,049 lenses, 11,281 of them updated in place, no MV merge, 113 RANGE models split by the export, filter systems, hoods, focus drives, lens notes, order codes, prices when new; V0052: facts and tables on the version and lens forms, converter factor, Master data group); B4 shutter options 2026-12-18 (V0053: 6 shutters of Deckel, Copal and Gauthier with 25 sizes, 99 lenses with a named shutter, 833 options); B6b companies and brands of the export v2 2026-12-18 (V0054: relation direction, 80 relations turned round, 6 rebadging relations, 5 new companies, the brands Contax, Kodak, Miranda, Rollei; V0055: Directed on the relation form and tables), B-Run 3 done; B8 constructions, types, features, patents 2026-12-18 (V0056: 53 construction types, 1,244 patents, 5,421 constructions with features, patent and model links, 145 bare ones for photracs models, design texts and differing counts kept in notes; V0057: Construction menu group, construction, type, patent and feature forms, the model's constructions table; V0058: model element / group counts and design text dropped, NH); B9 lens setup data 2026-12-18 (V0059: 28,733 surfaces, 9,391 aspheric coefficients, 2,356 zoom positions, 9,430 gaps of the 1,347 design constructions, copied 1:1 from the knowhowAi patents DB by design id, the export has none, SUD; V0060: surfaces and zoom positions on the construction form); B10 lens lines 2026-12-18 (V0061: 382 lines, 224 SERIES, 130 GROUP, 28 SYSTEM, with 3,154 members, the 143 system lines placed as the export sorted them; V0062: Lens Lines list and form, the model's lines table), B-Run 4 done, track B built up to B10 (B11-B13 later topics); BG1 shutter-options table visible while it has rows 2026-12-18 (V0063, bug F1 of the track-A review); AD mount adapters table visible while it has rows 2026-12-18 (V0064, same fix as BG1); LB1–LB6 lens bug fixes 2026-12-18 (read-only tables, hidden tables drop unsaved rows, evaluation after a row delete, key check of an edit, read-only relays keep their value, relations to the model; V0065, V0066); step 1 built 2026-12-14 in phases L0–L5 (migrations V0007–V0014; implementation notes L5.7, L17), merged into main 2026-12-14; enum fields as dropdowns 2026-12-15 (V0015, L17.6); year fields as year pickers with validity rules 2026-12-15 (V0017, L17.7); lens model focal kind, numbers, note, elements/groups 2026-12-15 (V0018/V0019, L17.8); Camera Role form, role years, dev test rows removed 2026-12-15 (V0020/V0021, L17.9); open points in L8"
---

# Lenses Specification

```{note}
**Script names (since separation phase S1, 2026-12-19):** the migration
scripts named below as `V0007`–`V0066` (except the framework script `V0016`)
are application scripts now: they moved unchanged to
`cyrodracs/src/main/resources/db/migrations-app/` as `A0007`–`A0066`, same
number, letter `A` instead of `V` (since separation phase S4c1 the folder is
`cyrodracs/photracs/src/main/resources/db/migrations-app/`). Their ledger rows keep the `V` names. The
old names in this spec are history and stay; the folder's `README.md` maps
each one.
```

## L1 Goal and scope

The photo app gets a list view **`lenses`** that shows all lenses with
their producer, lens name and mount. The data comes from a lens database
built in another project and is copied into the app once (L5).

**Rule: no new framework concepts.** Everything is built from what the
framework already has: JPA entities with `@ManyToOne` references, enums,
`ENTITY_LIST` view nodes, entity providers, renderers, data forms and
dot-path columns. The only edits in framework code are the registration
lines every new entity needs today (L7.1). If clean modelling turns out to
need a new framework concept, it is raised for discussion, not added on the
fly.

**In scope (step 1):**

- Companies modelled with the Party/Role pattern (L3.2–L3.4), including
  their name history, and the existing camera side rebuilt on top of it.
- Mounts: the existing `CameraLensMount` extended and filled from the
  source (L3.5).
- `CameraLensModel` (the base) and `CameraLens` (one per mount) (L3.6,
  L3.7).
- A one-time migration into the dev DB and the UI-test snapshot (L5; the
  separate test DB retires in framework phase A0a).
- View nodes `lenses` and `lensModels`; camera configuration adapted to the
  new producer paths (L6).

**Out of scope (later steps):** relationships between companies
(Accountability), OEM and brand roles, series (marketing lines and optical
types), the optical designs and patents of the source, the maker tier, and
all Fuji lenses (L5.6).

An explainer of the patterns used here, with examples from the source data,
was published as the artifact "Lens data model patterns" during the design
discussion (2026-12-13).

## L2 Sources

| Source | What it holds | Used for |
|---|---|---|
| `~/photography/knowhowAi/_tools/patents/db/lenses.sqlite` (+ `schema.sql`) | `maker` (323), `mount` (133), `lens` (7,999), `lens_mount` (11,322 rows); also patents and optical designs | lenses, lens models, mounts |
| `~/photography/knowhowAi/_tools/maps/gantt-modern.yaml`, `gantt-historic.yaml`, `gantt-extra.yaml` | 981 makers with `segments` (name history), `camera_from/to`, `lens_from/to`, `relations` | companies, name history, role periods |

- `lenses.sqlite` is regenerated by `build_db.py` from YAML files in that
  project and is never edited by hand. It is **only a source**: after the
  migration the app is the master of its data (decided 2026-12-13).
- All 323 makers of `lenses.sqlite` exist in the maker lists under the
  same id, so both sources are joined on the maker id.
- The source's text ids (`super-takumar-m42-150mm-f4-1965`) are compound
  names. They never become app ids; they are kept as `sourceKey` (L3.1).

## L3 Domain model

All entities live in `sciens.cyrodracs.camera` (application code), use
`GenerationType.IDENTITY` and a numeric `id`, like the existing entities
(`domainEntities.md`).

```
CompanyName ──► PhotoEquipmentCompany ◄── CameraProducer ◄── Camera
                        ▲                                       │
                        └──────────── CameraLensProducer        ▼
                                             ▲            CameraLensMount
                                       CameraLensModel          ▲
                                             ▲                  │
                                        CameraLens ─────────────┘
```

Arrows mean "points to" (`@ManyToOne`). `Camera` reaches the mount through
the existing `CameraLensMount2CameraProducer`.

### L3.1 Keys

- **`id`**: numeric surrogate key, assigned by the DB. All references use it.
- **`sourceKey`** (String, nullable): where the row came from, for example
  `maker:nikon`, `mount:nikon-f`,
  `lens:laowa-105mm-f2-stf…@canon-ef`. With a one-time migration it is a
  provenance note; later migrations from the same source (designs, OEM,
  Fuji lenses) use it to find the rows the first one created. Not shown in
  list views.

### L3.2 PhotoEquipmentCompany

Who a company is, independent of what it makes (Party).

| Field | Type | Notes |
|---|---|---|
| id | Long | |
| name | String | short current name for lists ("Nikon"), from the maker list's `name` |
| foundedYear | see L3.8 | start of the first name segment |
| closedYear | see L3.8 | end of the last name segment, empty if still active |
| fullName | String | the full source maker name incl. the part in brackets ("Chinon (Sanshin Kogaku)"); equals `name` for Polaroid and testCP001 (round 20, O1) |
| sourceKey | String | `maker:<id>` |

Table `PHOTO_EQUIPMENT_COMPANY`.

### L3.3 CompanyName (temporal property)

The official names of a company over time, one row per period.

| Field | Type | Notes |
|---|---|---|
| id | Long | |
| company | PhotoEquipmentCompany | `@ManyToOne`, not null |
| name | String | e.g. "Nippon Kōgaku K.K." |
| fromYear | see L3.8 | |
| toYear | see L3.8 | empty = still valid |

Table `COMPANY_NAME`. Periods of one company should not overlap. Shown as
a GRID on the company form (existing concept).

### L3.4 Roles: CameraProducer and CameraLensProducer

A role says what a company does and when. Cameras and lenses point to the
role, not to the company.

| Field | Type | Notes |
|---|---|---|
| id | Long | |
| company | PhotoEquipmentCompany | `@ManyToOne`, not null |
| fromYear | see L3.8 | `camera_from` / `lens_from` of the maker list |
| toYear | see L3.8 | `camera_to` / `lens_to`; `ongoing` = empty |

- **`CameraProducer`** (table `CAMERA_PRODUCER`) is the existing entity,
  rebuilt: `name`, `foundationYear` and `shutdownYear` move to the company;
  it gains `company`, `fromYear`, `toYear`. Its ids stay, so `Camera`,
  `CameraLensMount` and `CameraLensMount2CameraProducer` keep their
  references unchanged.
- **`CameraLensProducer`** (table `CAMERA_LENS_PRODUCER`) is new, one row
  per lens maker.

### L3.5 CameraLensMount (extended)

The existing mount entity becomes the single mount table (the source's
`mount` is the same concept).

| Field | Type | Notes |
|---|---|---|
| id, name | (existing) | |
| producer | CameraProducer | existing, the mount's designer; empty for mounts from the source |
| kind | `CameraLensMountKind` (new enum) | see below |
| flangeMm | Double | flange distance, only where known |
| fromYear, toYear | see L3.8 | |
| sourceKey | String | `mount:<id>` |

`CameraLensMountKind` answers "how does the lens attach to the camera",
from not standardized to standardized:

| Value | Meaning | Source `kind` |
|---|---|---|
| `BARREL` | non-standard thread or flange, often no shutter | `fassung` |
| `SHUTTER` | lens cells screwed into a shutter | `verschluss` |
| `FIXED` | built in, not interchangeable | `fest` |
| `THREAD` | standardized thread (M39, M42, T2) | `gewinde` |
| `BAYONET` | bayonet (Nikon F, Canon EF) | `bajonett` |
| `ADAPTER_SYSTEM` | interchangeable mount adapter (Adaptall); a normal mount | `adaptersystem` |
| `ENLARGER` | enlarger lens mount | `vergroesserer` |
| `CINE` | cine mount | `kino` |
| `OTHER` | anything else (front-cell systems, projection) | `sonstige` |

"Barrel", "Shutter" and "Fixed" are ordinary mount rows of their kind, as in
the source. Standardized shutter sizes (Copal 0/1/3) can become their own
mounts later.

### L3.6 CameraLensModel

What all versions of a lens share: producer, name, optics.

| Field | Type | Source column |
|---|---|---|
| id | Long | |
| producer | CameraLensProducer | `maker_id` |
| name | String | `name`, unchanged |
| focalKind | `FocalKind` (since L17.8) | UNIFOCAL, VARIOFOCAL, RANGE, UNKNOWN |
| focalMin, focalMax | Double | `f_min`, `f_max` ("to" only for VARIOFOCAL and RANGE, L17.8) |
| apertureMin, apertureMax | Double | `n_min` (largest opening), `n_max` ("to" as focal) |
| kind | `CameraLensKind` (new enum) | `kind`: NORMAL, WIDE, TELE, ZOOM, MACRO, FISHEYE, MIRROR, CONVERTER, ENLARGER, SPECIAL, OTHER (all 11 source values) |
| year | see L3.8 | `year` (first year known) |
| yearTo | Integer | `year_to` (last year known) |
| elements, groups | Integer | from `design` "4/3" (since L17.8) |
| design | String | `design` where the two numbers do not say it all ("5/?", "Triplet"; L17.8) |
| note | String | free text; what the old focal/aperture texts said beyond the numbers (L17.8) |
| milestone | Boolean | `milestone` |
| doubtful | Boolean | `doubt`: some detail of the entry was not confirmed (L16) |
| sourceKey | String | `lens:<id>` |

All enums are mapped with `@Enumerated(EnumType.STRING)`
(`EnumValuesService` requires it). Hibernate creates a `CHECK (… in (…))`
constraint for enum columns on SQLite and never changes it later: adding an
enum value afterwards means rebuilding the table, so the value lists must
be complete from the start (review 1).

**Rule:** same producer + same optics = same model. Mount, period and
mechanics may differ within a model (variants, L3.7). A different focal
length is a different model; groupings of models (series) come later.
Since L17.8 one entry may also stand for several fixed focal lengths of
one design (focal kind RANGE, e.g. "Componon-S 28–360" or a dual lens);
splitting them into models belongs to the topic "Lens model update".
The old text fields `focal` and `aperture` left the entity in L17.8; their
columns stay in the table until that topic.

### L3.7 CameraLens

One lens per mount: what was actually sold and what someone owns.

| Field | Type | Notes |
|---|---|---|
| id | Long | |
| model | CameraLensModel | `@ManyToOne`, not null |
| mount | CameraLensMount | `@ManyToOne`, empty = mount unknown |
| fromYear, toYear | see L3.8 | when this lens was built for this mount; empty in step 1 (the source has no per-mount years in structured form) |
| mountCertainty | `MountCertainty` (new enum) | `lens_mount.status`: ok → CERTAIN, teilweise → PARTLY, unklar → UNCLEAR |
| sourceKey | String | `lens:<lens id>@<mount id>` |

The later link to the optical designs belongs here, not on the model: a
variant for another flange distance may have changed optics.

### L3.8 Year fields

All year fields in this spec are `Integer` (decided 2026-12-13): the
sources know only years, so no months are invented. The existing
`YearMonth` fields `foundationYear`/`shutdownYear` of `CameraProducer` are
replaced by the company's `foundedYear`/`closedYear`. To check in step 1:
`Integer` fields in list columns, filters and forms (`INPUT_NUMBER`).
Since 2026-12-15 the editable year fields of the forms are year pickers
with validity rules (L17.7).


### L3.9 Implementation notes (phase L1, 2026-12-14)

- Entities `PhotoEquipmentCompany`, `CompanyName`, `CameraLensProducer`,
  `CameraLensModel`, `CameraLens`, enums `CameraLensKind`,
  `CameraLensMountKind`, `MountCertainty` in `sciens.cyrodracs.camera`;
  `CameraProducer` gained `company`, `fromYear`, `toYear` (old fields stay
  until L3c), `CameraLensMount` gained `kind`, `flangeMm`, `fromYear`,
  `toYear`, `sourceKey`. Five new `DataFormEntityType` values.
- Schema script `db/migrations/V0007__lenses_schema.sql`, written from
  Hibernate's schema export and applied to dev and the snapshot. A
  backend start with `ddl-auto=update` on a migrated database leaves the
  schema unchanged (checked by comparing `.schema` before and after).
- The unique index (model, mount) and the unique `source_key` indexes
  (company, model, lens, mount) exist only in the script: the SQLite
  dialect exports no unique constraints.
- `LensEntitiesRoundTripTest`: all new fields and enums survive a save and
  reload; the second lens for the same model and mount is refused.
## L4 What changes for the existing camera side

- `CameraProducer.name` → `CameraProducer.company.name`, so config that
  reads the producer's name changes paths (L6.2).
- Existing producers are matched to makers of the maker lists. **The
  sources are the guide** (decided 2026-12-13): a matched company takes
  name, founded/closed years and name history from the maker list, and
  the camera role its `camera_from/to`; the app's current values are
  replaced. All twelve real producers have an unambiguous match:

  | App producer (id) | Maker id | Company name from the source |
  |---|---|---|
  | Mamiya (1) | `mamiya` | Mamiya |
  | Ernemann (2) | `ernemann` | Ernemann |
  | Nikon (3) | `nikon` | Nikon |
  | Minolta (4) | `minolta` | Minolta |
  | Fuji (5) | `fujifilm` | Fujifilm |
  | ZeissIkon (6) | `zeiss-ikon` | Zeiss Ikon |
  | Pentax (7) | `pentax` | Pentax |
  | Praktica (8) | `kw-praktica` | KW / Pentacon (Praktica) |
  | Chinon (9) | `chinon` | Chinon (Sanshin Seisakusho) |
  | Hasselblad (11) | `hasselblad` | Hasselblad |
  | Polaroid (12) | `polaroid` | Polaroid |
  | Leica (13) | `leitz` | Leitz |

  `testCP001` (10, test data) stays as a company without `sourceKey`.
  Polaroid is the only one that is not a lens maker; it gets no lens
  producer role. Names that change on screen (Fuji → Fujifilm, Leica →
  Leitz, Praktica → KW / Pentacon (Praktica), …) need the UI tests and
  guide examples checked.
- Existing mounts are matched to source mounts: M42 → `m42`, F-Mount →
  `nikon-f`, K-mount → `pentax-k`. **X-Mount** stays unmatched (Fujica X or
  Fujifilm X is unclear; L5.6).
- Backend tests that build `CameraProducer` objects (about ten test
  classes) and UI tests that check producer columns are updated.

## L5 Migration (one-time)

### L5.1 Mechanism

A migration script on the application side (not framework code), Python
with `sqlite3` and `yaml`, reading both sources read-only and writing into
an app DB. Tables are created by Hibernate (`ddl-auto=update`) when the
backend starts with the new entities; the script fills them.

- Location: `cyrodracs/tools/migrations/lenses/` (versioned; `cyrodracs_db`
  is not a git repo). Moved with the photo app to
  `cyrodracs/photracs/tools/migrations/lenses/` in separation phase S4c1.
- Run before: `cyrodracs_db/backup.sh`. During development the script is
  re-run against a restored backup; it is not built to update data in
  place.

### L5.2 Companies, names, roles

1. Companies: every maker of `lenses.sqlite` (323) plus the existing camera
   producers (L4). Camera-only makers of the maker lists are **not**
   migrated (decided 2026-12-13: only lens producers are needed now).
2. Names: each `segments` entry → one `CompanyName`.
3. Roles: a `CameraLensProducer` for every lens maker (`lens_from/to`); the
   existing `CameraProducer` rows get their `company` and
   `camera_from/to`.

### L5.3 Mounts

Each of the 133 source mounts becomes a `CameraLensMount` with `kind` per
L3.5, except where L4 maps it onto an existing row (that row gets `kind`,
`flangeMm`, years and `sourceKey`).

### L5.4 Lens models and lenses

- One `CameraLensModel` per source `lens` row (name, focal, aperture, kind,
  year imported unchanged).
- One `CameraLens` per distinct mapped mount of that lens (`lens_mount`
  rows with `mount_id`, status `ok` or `teilweise`).
- A lens with no mapped mount (no `lens_mount` row, or only `unklar` rows)
  gets one `CameraLens` with an empty mount.
- `lens_mount` has 22 duplicate (lens, mount) pairs, hence "distinct";
  `unklar` rows (77) always have an empty mount.
- Expected volume (checked with SQL, review 1): **7,789 models and 11,311
  lenses**, 522 of them with an empty mount; 32 lenses are skipped because
  their only mounts are Fuji mounts. 12 (producer, name) groups share a
  name (e.g. Leitz Elmarit-R 180 mm, 1968 and 1979): separate models,
  told apart by year.
- Many values are empty in the source (year 1,736×, focal 619×,
  `f_min` 711×); they stay empty.
- Name history from the maker lists needs repair: some segment names were
  split at ", " by the YAML writer (rest of the name became a key with
  value `null`, e.g. `gantt-modern.yaml` near line 659); `migrate.py`
  rejoins them and reports each case. Segment `to` = `null` and `ongoing`
  both become empty.

### L5.5 Both databases

The migration runs on the dev DB `cyrodracs_db/appConfig.db` and on the
UI-test snapshot `photracs_tests_ui/snapshot/photracs.db` (which the
backend tests also use, framework phase A0a), as numbered scripts with the
apply script (L15). There is no separate test DB any more.

### L5.6 Postponed: Fuji

All Fuji lenses wait until the meaning of the existing `X-Mount` is
decided. The **company** Fujifilm is created (the camera producer Fuji
needs it); its **lens producer role and its lenses** are skipped, as are
the lens/mount pairs on Fuji mounts (`fujica-x`, `fujifilm-x`,
`fujifilm-gfx`, `fuji-gx680`, `fujica-g690`). A lens whose only mounts are
Fuji mounts is skipped. This drops 221 third-party lenses on `fujifilm-x`
for now. `hasselblad-xpan` (XPan / Fujifilm TX, lenses by Hasselblad) is
migrated. The Fuji mounts themselves are not migrated yet.

### L5.7 Implementation notes (phase L2, 2026-12-14)

- `V0008__lens_mount_renderers.sql` (before the data): the mount
  templates `lensMountWithProducerCaption` and `mountMappingCaption` show
  the producer only when there is one (`{{#producer}} …{{/producer}}`;
  the old template throws in JMustache for a mount without producer), and
  `lensMountWithProducerCaption` gets the search field `name`.
- `V0009__lenses_data.py`: the data migration (Python, sources read-only
  from `tools/migrations/lenses/`), one transaction with its ledger row.
  The checksum of `sources.sha256` is pinned in the script, so the ledger
  checksum of the script covers the sources too, and the script refuses to
  run when a source file differs. Rows are matched by source key; a real
  run is refused when the ledger holds V0009, `--dry-run` computes, rolls
  back and lists shortened names, repaired split names, translated mounts
  and the producer matches.
- Rules found in the data: a (lens, mount) pair listed twice takes the
  more certain status; a lens without mapped mount is `UNCLEAR` when it
  has only `unklar` rows (72), empty when it has no mount row (450);
  `testCP001` becomes a company without source key, its years from the
  old `YearMonth` fields.
- Counts (dev and snapshot): 325 companies, 581 names, 321 lens roles, 129
  mounts (4 existing, 3 of them matched, 125 new), 7,789 models, 11,311
  lenses (522 without mount); 32 Fuji-only lenses skipped.
- With 129 mounts the mount select is searchable (F9). The test form's
  small select is now over the camera producers (`e2eAnyProducer`), and
  the testkit's `Field.choose` types a search term in a searchable select
  (moved here from L4b). `run.sh` takes `PHOTRACS_SNAPSHOT=<db>` for a
  trial run on another database.
- `LensDataTest`: counts, sample lenses, a lens without mount, no Fuji
  lens, the camera producers' companies.

## L6 Application configuration

All existing concepts; examples follow the real configuration of the
camera views.

### L6.1 New views

- **`lenses`** (`ENTITY_LIST` on `CameraLens`, main view), columns:
  Producer `model.producer.company.name`, Lens `model.name`, Mount
  `mount.name`, Focal length `model.focal`, Aperture `model.aperture`,
  Kind `model.kind`, Year `model.year`.
- **`lensModels`** (`ENTITY_LIST` on `CameraLensModel`): Producer
  `producer.company.name`, Lens `name`, Focal length, Aperture, Kind, Year,
  Doubtful `doubtful` (✓ or empty, filter and sort; round 20, O3),
  and a GRID of its lenses on the model form (`parentReference: model`,
  L13).
- **`companies`** (`ENTITY_LIST` on `PhotoEquipmentCompany`): name,
  founded, closed; the form shows GRIDs for names and roles
  (`parentReference: company`, L13).
- Entity providers, renderers and **edit forms** for the new entities,
  built like the camera ones (decided 2026-12-13: editable in step 1, not
  read-only).
- **Navigation:** `lenses` is the first node of the view tree (prominent,
  one click), followed by `lensModels` and `companies`; the existing nodes
  keep their place, so UI tests that click them are unaffected. The tree
  is ordered by row id (`AppConfigTreeBuilder.build`), so the three view
  nodes get fixed ids below the first view node (48): free ids 21, 22, 35
  (same in dev and the snapshot). All other new rows are looked up by code,
  as the ids of dev and the snapshot differ. Grouping
  the growing tree with `GROUP` nodes (existing concept,
  `viewIntegration.md`) is a separate later step.

### L6.2 Changed camera configuration

Complete list from review 1 (row ids of the dev DB):

- Renderers: `cameraProducerName` (template 44, search field 290, sort
  field 292), `producerCaption` (template 155, search fields 304, 308,
  309, sort field 306), `lensMountWithProducerCaption` (191),
  `mountMappingCaption` (258): `name`/`producer.name` →
  `company.name`/`producer.company.name`, year fields → the company's
  `Integer` years.
- Provider sort field `cameraProducer.name` (195).
- `cameraProducers` view column key `name` (54).
- `cameraProducer` form (elements and bindings 14–19, 24–26): the
  ENTITY_SELECT for the company takes the place of the name field (the
  producer has no name of its own since V0012, so a read-only name next
  to it would show the same text twice; decided 2026-12-14, Lenses round
  25 E3); the years become read-only dotted bindings `company.*`
  (`INPUT_NUMBER` instead of `DATE_PICKER__YEAR_MONTH`).
- Filters of the views `Nikon`, `Minolta`, `chinonCameras` (92, 117,
  237): see decision D1 (L11).
- **Null-safe templates.** JMustache (default compiler, used in
  `ViewDataService`, `GridDataService`, `EntitySelectService`,
  `PickerCandidatesService`, `PendingDotPathResolverService`) throws on a
  null value or missing key. Every template on an optional reference is
  guarded: `{{name}}{{#producer}} ({{producer.company.name}}){{/producer}}`
  for mounts (the 125 new mounts have no producer), `{{#mount}}…{{/mount}}`
  for lenses (522 without mount).
- `ConfigIntegrityChecker` does not check templates, search fields or sort
  fields, so P4 is verified by rendering, not by the integrity check
  alone.
- `Editable` rows for every new form element, in dev and the snapshot (one
  numbered script, rows found by code). Since framework phase A1 both have
  the `Editable` type and the seeder no longer migrates defaults; a check
  query finds elements without a row (lens phase L4a).
- The existing `Editable` rows 327–329 (true) of the `cameraProducer`
  elements become false: as dotted `company.*` bindings they would
  otherwise write through and rename the company. Those elements get
  `ReloadOnChangeOf company`, so they refresh when the company changes.

### L6.3 To check in step 1 (framework behaviour, no new concepts)

- List cells display three-step dot paths (`model.producer.company.name`);
  filters already support any depth (`dataBinding.md`).
- Entity renderer templates and search fields work with dot paths
  (`{{company.name}}`, search on `company.name`).
- Paging, column filters and pickers stay fast with 11,500 rows on
  SQLite; indexes on the foreign keys if needed.

If one of these fails, it is reported and discussed before any framework
change.

## L7 Code changes

### L7.1 Framework (registration lines only)

- `DataFormEntityType`: `PHOTO_EQUIPMENT_COMPANY`, `COMPANY_NAME`,
  `CAMERA_LENS_PRODUCER`, `CAMERA_LENS_MODEL`, `CAMERA_LENS` (accepted
  2026-12-13).
- **No GraphQL `addType`, query fields or controller methods** (review 1):
  list views, forms and pickers use the generic JSON endpoints
  (`dev/framework-vs-app.md`), and an unpaged `findAll` over 11,000 rows
  would be a trap.
- Frontend: the admin editor's hard-coded entity list `_kEntityValues`
  (`app_config_detail_panel.dart`) gets the same five values, otherwise
  the new types cannot be chosen there (decision D5).
- `CameraProducerRepository.findByName` is a derived query on a field
  that disappears; Spring Data would fail at startup. It becomes
  `findByCompany_Name` (application code).

### L7.2 Application

- Entities, enums and repositories in `sciens.cyrodracs.camera`.
- Migration script (L5.1).
- Configuration rows (L6) in both DBs.
- Tests: backend tests for the rebuilt producer and the new views; UI tests
  for the `lenses` view (list, paging, filter by producer).
- Docs: `domainEntities.md`, the guide pages that describe the camera
  catalog (`./build.sh check` lists them).
- Docs, didactic (user, 2026-12-13): after the framework step for
  parent–child tables and the lenses are implemented, the concept page
  "Related data" (`concepts/related-data.md`) and the administrator how-tos
  are rewritten (for the framework step: done 2026-12-14, phase D)
  so administrators take the shortest configuration: in a
  form, a table of children → `parentReference`; refine with a provider
  (declarative filter and sort) only when needed; a provider alone for
  data not about the record and for list views; Java expressions only for
  filters that depend on the edited record beyond the parent link.
  The user's framing (2026-12-14), to carry into those pages: the old way
  treated every form element as independent of the form it sits in; the
  new way stresses that a form's elements very often show *children of
  the record loaded in the form*. Both serve real cases, but the second is
  the usual one in typical applications, so the docs lead with it.

## L8 Open points

Found while building step 1 (2026-12-14); none blocks the lens views:

1. **Enum fields in forms** (L17.4): a `SELECT` gets no options from an
   enum binding, so `CameraLensModel.kind` and `CameraLens.mountCertainty`
   are read-only in the forms. **Decided 2026-12-14** (Lenses round 25
   E1 = A): framework step "a `SELECT` bound to an enum without options
   of its own takes the enum's values"; built in topic CW51A. **Done
   2026-12-15** (L17.6; framework part: `dataForms.md`, "Options of
   SELECT and RADIO_GROUP from an enum binding").
2. **Boolean cells** (L17.4): the column Doubtful shows `true`/`false`
   instead of ✓ or empty (L6.1). **Decided 2026-12-14** (E2 = A):
   framework display rule, in every list and table true shows as ✓ and
   false as an empty cell; built in topic CW51A. **Done 2026-12-15**
   (`gridElement.md` G1.6.11).
3. **Searchable select with semantics on** (`filteredEntitySelect.md`
   F9.3): a click on a candidate reopens the list; mouse users without
   semantics are not affected. Screen readers: a later accessibility
   topic.
4. **Fuji lens data** waits (L5.6).

Decided before (2026-12-13): year fields, navigation and edit forms, see
L3.8 and L6.1.

## L9 Before implementation

Implementation starts only on the user's explicit request, and only after
several rubber-duck reviews of the implementation plan (decided
2026-12-13). Each review takes the plan and this spec and looks for gaps:
order of steps, what breaks on the camera side, the L6.3 checks, test
coverage, data volume. Findings go into this spec before the first line
of code.

## L10 Implementation plan

Draft 2026-12-13, input for the rubber-duck reviews (L9). Work happens on a
branch `lenses` in each touched repo; commits only on the user's command.

### L10.1 Facts checked in the code before planning

- List cells resolve dot paths of any depth (`ColumnRenderer.resolveValue`,
  one getter per segment), so `model.producer.company.name` displays.
- Renderer templates get a nested context for every `@ManyToOne`
  (`ColumnRenderer.buildEntityContext` recurses), so `{{company.name}}`
  works in an `EntityRenderer` template.
- Picker search fields are walked as paths
  (`PickerCandidatesService` → `FilterExecutor.walkPath`), so a search
  field `company.name` works.
- `Integer` and `Double` fields map to `INPUT_NUMBER`
  (`DataBindingService.TYPE_TO_ELEMENT`) and are converted by
  `ValueConverter`.
- Configuration rows have so far been added with SQL in the style of
  `photracs_tests_ui/snapshot/test-config.sql` (types looked up by code).
- Tables are created by Hibernate (`ddl-auto=update`, SQLite dialect); it
  adds tables and columns but never drops or changes columns.
- **Conflict found:** the views `Nikon`, `Minolta` and `chinonCameras`
  filter with `producer.name EQUALS "Nikon" / "Minolta" / "Chinon"`, and
  about 49 backend test lookups use `findByName("Fuji")`,
  `findByName("Leica")` and similar. Taking the source's names (L4:
  "Chinon (Sanshin Seisakusho)", "Fujifilm", "Leitz") breaks the
  `chinonCameras` view and those tests unless they are changed in the same
  step. To decide in the review.

### L10.2 Phases (revised after review 1)

Prerequisite (2026-12-14): the framework step "parent–child tables"
(`gridElement.md` G9, `filteredEntitySelect.md` F8, F9,
`viewIntegration.md` V5) is implemented; the forms of L13 rely on it.
Status: the framework step is done (2026-12-14).

| Phase | Content | Done when |
|---|---|---|
| P0 Preparation | Branch `lenses` in backend, frontend, docs, UI tests; `cyrodracs_db/backup.sh`; copies of dev and test DB to work on | backups exist |
| P1 Entities + schema + migration (one step, on DB copies only) | entities, enums (`EnumType.STRING`, complete value lists), repositories, `CameraProducer` rebuilt, `CameraLensMount` extended, `findByName` replaced, `DataFormEntityType` lines; `schema.sql` exported from Hibernate (`jakarta.persistence.schema-generation.scripts.*`) so names and CHECKs match; new columns on existing tables nullable (SQLite cannot add NOT NULL columns; "required" via `Mandatory` config); indexes on `camera_lens(model_id)`, `camera_lens(mount_id)`, `camera_lens_model(producer_id)`; `migrate.py` with `--dry-run`, YAML repair (L5.4) and validation queries. The dev backend is never started on an unmigrated DB. | on a migrated copy the context starts, no ALTER is logged, counts match L5.4 |
| P2 Configuration | `config.sql`: new views (fixed low ids), providers, null-safe renderers, forms with `Editable` rows; all changes of L6.2; applied to the DB copies | every list, form and picker of the app renders on the copy |
| P3 Tests adapted | about 22 backend test files: `findByName` → id or `sourceKey` lookups (27 producer, 11 mount calls), YearMonth expectations (e.g. the 1934 typeahead test), seeder tests that re-create old templates and search fields (`GridConfigSeederTest`, `CameraFormSeederTest`, `AddActionAndViewNodeSeederTest`); `photracs_tests_ui/snapshot/test-config.sql` (YearMonth bindings 100040–100043, `cameraProducerName`), which the backend tests also apply (`TestDatabaseSession`) | `./mvnw test` green on the migrated test DB |
| P4 New tests | backend: view data of `lenses` (total, page, filter by producer, sort), null-safe renderers, save of a `CameraLensModel` and of a lens through the model's GRID, delete behaviour (D2); UI: `LensListTest`; existing UI tests updated (`AppLoadsTest`, `CameraLifecycleTest`, `FormsTest`: producer labels and years); snapshot refreshed from the dev DB | all tests green |
| P5 Real DBs | migration and `config.sql` applied to the real dev and test DB | app works on dev DB |
| P6 Docs | `domainEntities.md`, diagram `domain-entities.puml`, STALE guide pages, this spec's status | `build` and `check` green |
| P7 Final check | full test run, the app looked at (screenshots), report | user review |

### L10.3 Questions for the reviews

1. Schema: script-owned DDL (explicit, reviewable) or Hibernate
   `ddl-auto=update` plus a script that only moves data and drops old
   columns? Which matches what the backend expects at startup?
2. Order: entities (P1) before the DB migration (P2) means the backend
   cannot start on an unmigrated DB in between. Acceptable, or migrate
   first?
3. Producer names (conflict in L10.1): source names everywhere, or keep
   the app's short names as `PhotoEquipmentCompany.name` and the source's
   long names only in the name history?
4. Performance with ~11,500 lens rows: indexes, column-filter DISTINCT
   queries on three-step paths, pickers.
5. Anything in the framework that is camera-specific and breaks when
   `CameraProducer` loses `name` (expressions, `EditorEntityBuilder`,
   GRID configs such as `mountsForCurrentProducer`, admin editor
   proposals)?

## L11 Review 1 (2026-12-13): findings and decisions

A fresh agent reviewed L1–L10 against the code, both DBs and the sources
(read-only). Fixed in this spec: missing `FISHEYE` and the enum CHECK
constraint (L3.6), `findByName` and the startup failure (L7.1), NOT NULL
columns on existing tables and the merged P1 (L10.2), null-safe templates,
the complete config list and `Editable` rows (L6.2), the view order
mechanism (L6.1), test-config.sql and the seeder tests (P3), Fuji rules and
counts (L5.4, L5.6), the source YAML repair (L5.4), GraphQL not needed
(L7.1). Confirmed: dot paths in cells, templates, search fields, filters
and sorts; `Integer` handling; the producer matches; performance of paged
lists is not a risk (EAGER loading gives about 40 extra selects per page).

Decisions for the user:

- **D1 Producer names vs. config and tests.** Decided 2026-12-13 as recommended: keep the
  source names (as decided) and make config and tests independent of
  names: the views `Nikon`, `Minolta`, `chinonCameras` filter on
  `producer.id`; tests look producers up by id or `sourceKey`. "Leitz" on
  Leica cameras is a brand question for the later brand role.
- **D2 Delete.** Decided 2026-12-13: (b), on the roadmap as a high-priority bug (`specifications.md`); fixed in framework phase B (2026-12-14): a referenced row is now refused. Before: Deleting removes only direct dependents
  (`ViewDataService.deleteDependents`): deleting the mount "Barrel" would
  silently delete all its lenses; deleting a company leaves cameras and
  models pointing at deleted roles. Every `ENTITY_LIST` has a delete
  action, and no configuration switches it off (checked: no such type in
  `app_config_type`, `viewIntegration.md` V2.3). Options: (a) accept for
  step 1, document it with a test, rely on backups; (b) treat it as a bug
  of the framework (it already affects producers and cameras today) and
  fix it in its own small step before or after the lenses, e.g. "refuse
  to delete a row that others still reference". Recommendation: (b), as a
  bug on the bug list, decided separately from this spec, because the app
  becomes the master of 11,000 lens rows.
- **D3 Creating a lens (decided 2026-12-13: path B).** A `CameraLens` is
  always created inside its `CameraLensModel`: the model form shows a GRID
  of its lenses with an AddAction whose context binding sets `model`; the
  lens form asks only for mount and years, and shows the model read-only.
  The canonical path for a new lens is: create the model (view
  `lensModels`), then add one or more lenses in its form. The `lenses`
  list is for finding, viewing and editing lenses. Reason: an
  ENTITY_SELECT for the model would load all 7,789 models unpaged into a
  plain dropdown. Cost: most models have exactly one lens (about 6,060 of
  7,789; 997 have two, about 730 three or more), so the common case takes
  two steps. Open for review 2: whether the "+" of the `lenses` list can
  be switched off or redirected with existing configuration; if not, back
  to the user before any workaround. Later idea: a searchable, paged
  picker for form fields (framework extension, like the column-filter
  picker).
- **D4 Mount on the lens form.** 129 mounts in a dropdown (4 existing +
  125 new; 133 source mounts minus 5 Fuji, 3 matched onto existing rows)
  is fine (no change needed); stated for completeness.
- **D5 Admin editor entity list.** Decided 2026-12-13: yes. The frontend list `_kEntityValues` is a
  second registration place, like `DataFormEntityType`. Recommendation:
  add the five values there (registration line, no new concept).

## L12 Review 2 (2026-12-13): findings and decisions

**Superseded in part (2026-12-13, same day):** the user decided to fix the
framework gaps behind the workarounds of L12.1 and D6 first, in a
framework step before the lenses (`filteredEntitySelect.md` F8, F9,
`gridElement.md` G9, `viewIntegration.md` V5). After it, the lens form has
a normal `model` reference field (locked text when opened from the model,
searchable when opened from the `lenses` list), the model form's lens
table is `parentReference: model`, and "+" in `lenses` works. L12.1 and
D6 are kept for the record; this spec is updated once the framework step
is decided.

Second fresh-agent review (read-only), focused on D3 and the revised
phases. **D3 (path B) is feasible with existing concepts**, in the same
pattern as the producer form's mount-mapping GRID: a new model collects
lenses as pending rows that are saved after the model with its id
injected (`DataFormPersistenceService.saveWithChildren`); a saved model
saves each lens directly. Saving a new model returns to the list, so
adding lenses after the first save means reopening the model.

### L12.1 The lens form, exactly (replaced by L13)

Only writable elements are sent on save (`_writableValues` in
`form_renderer_view.dart`), and the context binding stores the model id
only under an element of the same code. So the lens form needs:

| Element | Binding | Kind | Notes |
|---|---|---|---|
| `model` | `model` | `INPUT_NUMBER`, `Editable`, `Mandatory` | hidden by a `VisibilityRule` with `setResult(false)`; hidden elements are still sent. Not an ENTITY_SELECT: even read-only selects load all 7,789 options |
| `modelName` | `model.name` | read-only text | must not have the code `model` (it would shadow the writable one) |
| `mount` | `mount` | ENTITY_SELECT | 129 options |
| `fromYear`, `toYear` | | `INPUT_NUMBER` | |

The model form's lens GRID uses a provider with an injectable filter
expression like `producerMountFilter` that returns a match-nothing filter
while the model is unsaved (otherwise the GRID would page through all
11,311 lenses).

### L12.2 Plan corrections

- **Snapshot:** refreshed after P5 (it always copies the real dev DB,
  `run.sh --refresh-snapshot`), or the migrated working copy is copied
  into `snapshot/` by hand and noted in `snapshot.txt`.
- **Backend tests in P3** run against the migrated copy with
  `-Dtest.db.source=…` (`TestDatabaseSession`), not against the
  unmigrated real test DB.
- **Schema:** Hibernate logs no DDL in this setup, so "no ALTER logged"
  proves nothing; use a `.schema` diff before and after one backend
  start. A create-script export has no ALTERs: the changes to
  `camera_producer` and `camera_lens_mount` are written by hand. New
  tables carry their NOT NULL columns from the entities (`nullable =
  false`); `Mandatory` config is enforced only through forms.
- **Unique lens per model and mount:** `@UniqueConstraint(model_id,
  mount_id)` on `camera_lens` (enforced by `checkUniqueConstraints`).
- **Counts:** 125 new mounts, 129 in total.

### L12.3 Decisions for the user

- **D6 The "+" of the `lenses` list** (closed by L13). It shows whenever the view has a
  form (`app_view.dart`, `def.dataFormRef != null`); no configuration
  switches it off or redirects it. Options with existing concepts:
  (a) keep the form: editing from the list works; "+" opens a lens form
  without a model and saving fails with "Field 'model' is mandatory" (a
  dead end, but no wrong data); (b) remove the form from the view: no
  "+", but also no editing from the list (only through the model's
  GRID), delete stays. A config switch "no add action" would be a small
  new framework concept, for later. Recommendation: (a) for step 1, and
  the switch on the to-do list.
- **D7 Names of matched mounts.** Decided 2026-12-13: source names. M42, F-Mount, K-mount: keep the app
  names or take the source names (M42, Nikon F, Pentax K)?
  Recommendation: source names, as for producers (D1); the 11 mount
  `findByName` test lookups move to id or `sourceKey`.
- **D8 Old producer columns.** Decided 2026-12-13: dropped. `camera_producer.name`,
  `foundation_year`, `shutdown_year` stay behind unused after the
  migration. Recommendation: drop them in the migration (SQLite ≥ 3.35),
  after copying, so the schema matches the entities.

## L13 Forms after the framework step (2026-12-14)

Decided by the user on 2026-12-14 (discussion "Parent–child tables",
round 4): the lens spec follows the decided framework step now. This
replaces the workarounds of L12.1 and closes D6; those sections stay for
the record.

**Lens form** (`lensForm`, entity type `CAMERA_LENS`), one form for both
ways in:

| Element | Binding | Kind | Behaviour |
|---|---|---|---|
| `model` | `model` | ENTITY_SELECT, `Mandatory` | opened from a model's lens table: locked, shown as text, set by the server (`gridElement.md` G9.6, `filteredEntitySelect.md` F8.1); opened from the `lenses` list: searchable (7,789 models, F9.1) |
| `mount` | `mount` | ENTITY_SELECT | searchable (129 mounts, above the threshold of about 50) |
| `fromYear`, `toYear` | | `INPUT_NUMBER` (`YEAR_PICKER` since L17.7) | empty in step 1; a pre-fill from the model's year is a later context-binding case (G9.6) |

No hidden number field, no `modelName` element, no `VisibilityRule`.

**Model form** (`lensModelForm`, `CAMERA_LENS_MODEL`): its lens table is a
GRID with `parentReference: model`, `dataForm: lensForm` (G9.6), and
a plain provider for the sort by mount name (no filter expression; the
sort stays in a provider, decided 2026-12-14). Unsaved models show no rows
and collect new lenses as pending children (G9.6).

**Company form**: GRIDs for names and roles with `parentReference:
company`, built the same way.

**`lenses` list**: form `lensForm`, "+" stays (default of
`viewIntegration.md` V5): a lens created there chooses its model in the
searchable field. D6 is closed.

## L14 Review 3 (2026-12-14): implementation phases and decisions

**Approved** by the user on 2026-12-14 (round 24, M7) as the phases L0–L6
in their final form after five reviews (step lists: parley Work tab).

A rubber-duck review of the phases against the framework step, the code
and all three databases (report: `parley/projects/cyrodracs/lenses/review-lens-phases.md`,
workspace) led to a new phase order, "expand, then contract", so every
phase ends with all tests green. It replaces the phase list of L10 and the
"real databases" phase; refreshing the UI snapshot from dev (L5.5, L12.2)
is withdrawn: every phase applies its scripts to dev, test and snapshot.

| Phase | Content |
|---|---|
| P0 | Branch `lenses` in all repos, backup, baseline test run |
| P1 | Expand: new entities, schema as a migration script; `CameraProducer` gains `company`, keeps its old fields |
| P2 | Repeatable data migration into all three DBs; `LensDataTest` checks the counts |
| P3 | Contract: old producer fields dropped, source names, filters by producer id, changed config rows, backend/seeder/UI tests |
| P4 | Lens views (21, 22, 35), forms with `parentReference` and labels, search fields for every select above the threshold, tests; the **UI test of the searchable reference field** (`filteredEntitySelect.md` F9.3: typing narrows a real lens select, testkit `Field.choose` learns to search) |
| P5 | Docs |
| P6 | Final check |

Review findings taken over: the company form has three GRIDs (names,
camera roles, lens roles) and needs `companyNameForm` and
`lensProducerForm`; every new form gets a `label`; with F9.1 the selects
for model, lens producer, company and mount become searchable, and the
existing mount select on `lensMountMappingForm` goes from 4 to 129
options (changes `ParentChildTest` and the FormsTest mount choice);
scripts that touch the views `Nikon`, `Minolta`, `chinonCameras` (V5 and
D1) find rows by code, not id; `LensMountViewNodeSeederTest` joins the
list in L10.2; lenses without focal length: 625 (619 NULL + 6 empty), not
619; pin checksums of the source YAML files.

Decided by the user on 2026-12-14 (discussion "Lenses", round 14):

- **Data migration**: stays a Python script (backend repo, `tools/`),
  repeatable: rows are matched by source key and only missing ones are
  added. Schema and configuration as SQL scripts in `db/migrations/`.
- **Dev database**: migrated phase by phase, on the `lenses` branch, with
  a backup before each phase; `main` is not run against it until the merge.
- **`Editable`**: the kind and the rows dev has go into the test DB and
  the snapshot in a small step before the lenses, so tests see what dev does.
- **Delete bug** (delete cascades one level without asking): fixed before
  P2, so deleting the mount "Barrel" cannot delete its lenses.
- **Seeder tests** that re-create old configuration become read-only
  checks or are deleted.
- **`waldstein`**: migrated as a company without the lens-producer role.

## L15 Review 4 (2026-12-14): the whole path, migration mechanics

A second rubber-duck review took the whole way from today to finished
lenses as one plan (report: `parley/projects/cyrodracs/lenses/review-lens-phases-2.md`,
workspace). Phase list (each started only on the user's explicit start,
in the Work tab of the discussion tool): A0 migration tooling → A1
`Editable` alignment (with the test-configuration rows in the same step,
also the kinds `EditabilityRule` and `EditabilityExpressionRef`) → T → B
delete fix (parallel to V5/F8) → V5 → F8 → G9a → G9b1 → G9b2 → G9c → F9 →
D → L0 → L1 → L2 → L3a → L3b → L3c → L4a → L4b → L5 → L6. Phases that change
a database run strictly one after another (the UI snapshot is one binary
file in git); docs are updated in every phase. Scripts find rows by code,
never by id (ids already differ between the databases).

Decided by the user on 2026-12-14 (discussion "Lenses", round 15):

- **Applying**: a small apply script, run by Claude during a started phase
  (not automatically at backend start): backup first, one transaction per
  script with its ledger entry, report of what went where.
- **Ledger**: every database records its applied scripts in a table
  `db_migration` (name, checksum, date), written in the same transaction
  as the script; a changed checksum is reported.
- **Guard**: a test fails when the test DB or the snapshot lacks a
  script; the backend logs a warning when the dev DB lags behind.
- **Backup**: `cyrodracs_db/backup.sh` also covers the test DB.
- **Delete fix**: right after T, on all three paths (list, table,
  deleting a camera producer): a record that others point to is not
  deleted; the message names what points to it. A write-up of the cause
  comes first.
- **Split**: lens P3 → L3a (lookups by id), L3b (names and display),
  L3c (drop old fields); P4 → L4a (companies and models), L4b (lenses).

Note (2026-12-14, discussion "Framework changes", round 14): the backend
tests move to the UI-test snapshot and `cyrodracs_db/test/appConfig.db`
retires in A0, so "all three databases" in L14/L15 becomes dev and the
snapshot.

## L16 Decisions on the data (2026-12-14)

Decided by the user (discussion "Lenses", round 17), after the third
review (`parley/projects/cyrodracs/lenses/review-3.md`, parley, not versioned):

- **Company name in lists**: the maker-list name without the part in
  brackets ("Agilux Ltd." instead of "Agilux Ltd. (Aeronautical & General
  Instruments, AGI)"); the full name stays in `fullName` (see the
  correction below). This also
  applies to the 12 existing camera producers. The trial run lists every
  shortened name for checking.
- **Mount names**: the 19 German source names are translated with a fixed
  table in the migration ("fest eingebaut" → "Fixed", "Fassung
  (Messing/Tubus)" → "Barrel", …; count corrected in round 20, O2). Company
  names are historical and stay as they are.
- **More fields on `CameraLensModel`**: `doubtful` (Boolean, source
  `doubt`) and `yearTo` (Integer, source `year_to`). Which further source
  details to take is asked separately (round 18, N5).
- **No second run** of the data migration on a database in use: the ledger
  blocks it; a re-run only happens on a restored backup.
- Review findings taken over: the lens form moves to L4a; an explicit
  table of the 7 maker names split at a comma; the script refuses to run
  when the source checksums differ; a unique index on `sourceKey`; lenses
  without mount get `lens:<id>@none`; the Python step has its place in the
  numbered script sequence; empty `closedYear` means "active or unknown";
  jintu and neewer get their lens-producer role; the model picker shows
  the year; every new form element gets an `Editable` row.

Corrected in round 22 (fifth review, `parley/projects/cyrodracs/lenses/review-5.md`):
the full name with the bracket part is kept in `PhotoEquipmentCompany.fullName`
(O1), not in `CompanyName`; `CompanyName` holds the source's name segments.

**The gate** (every lens phase ends with it): `./mvnw test`, `flutter
test`, `photracs_tests_ui/run.sh`, `cyrodracs_docs/build.sh check`, and
the migration ledger is equal in dev and the snapshot.

**Where the scripts live** (round 22, P1 = A): every database change of the
lens phases is a numbered script in `cyrodracs/src/main/resources/db/migrations/`
(rows found by code, applied to dev and the snapshot). The data migration
is `V<nnnn>__lenses_data.py` in the same folder; it writes its own ledger
row (hash of the script and `sources.sha256`). The source files and
`sources.sha256` stay in `tools/migrations/lenses/`.

**Mount name table** (round 22, P2 = A; checked and accepted by the user in round 23, Q1):

| Source key | Source name (German) | English name | Lenses |
|---|---|---|---|
| `fixed` | fest eingebaut | Fixed (built in) | 280 |
| `barrel` | Fassung (Messing/Tubus) | Barrel | 945 |
| `shutter` | Verschluss (Zentralverschluss) | Shutter (leaf shutter) | 683 |
| `interchangeable` | Wechselanschluss (allgemein) | Interchangeable (general) | 51 |
| `enlarger` | Vergrößerer | Enlarger | 55 |
| `m39-enlarger` | M39 Vergrößerer | M39 enlarger | 14 |
| `cine` | Kino/Schmalfilm | Cine (small gauge) | 34 |
| `projection` | Projektion/Laterne | Projection/lantern | 4 |
| `attachment` | Vorsatz/Vorderglied | Attachment/front element | 25 |
| `leica-ltm` | Leica-Schraubgewinde M39 (LTM) | Leica screw mount M39 (LTM) | 338 |
| `contax-rf` | Contax/Kiev Messsucher | Contax/Kiev rangefinder | 41 |
| `nikon-s` | Nikon S (Messsucher) | Nikon S (rangefinder) | 37 |
| `dkl` | Deckel-Bajonett (DKL) | Deckel bayonet (DKL) | 26 |
| `contaflex-front` | Contaflex Wechsel-Frontglied | Contaflex interchangeable front element | 9 |
| `retina-front` | Kodak Retina Wechsel-Vorderglied | Kodak Retina interchangeable front element | 9 |
| `sigma-ys` | Sigma YS (Adaptersystem) | Sigma YS (adapter system) | 8 |
| `canon-ex` | Canon EX (Wechselvorderglied) | Canon EX (interchangeable front element) | 4 |
| `zenit-ts` | Zenit Ц-Bajonett | Zenit TS bayonet (Ц) | 4 |
| `rollei-tlr` | Rollei-Bajonett (zweiäugige Kameras) | Rollei bayonet (twin-lens reflex) | 3 |

"Voigtländer Prominent" and all other source names are already English and
stay as they are.

Addendum (round 18, N5 = A): besides `doubtful` and `yearTo`, the
migration also takes three simple single values now:

- `CameraLensModel.elementsGroups` (String, source `design`, e.g. "4/3",
  original text; 5,200 lenses),
- `CameraLensModel.milestone` (Boolean, source `milestone`; 662 lenses),
- `CameraLens.mountCertainty` (new enum `MountCertainty`: `CERTAIN`,
  `PARTLY`, `UNCLEAR`, from `lens_mount.status` ok / teilweise / unklar;
  489 of 11,322 links are not certain).

Fourth review (round 20, report
`parley/projects/cyrodracs/lenses/review-4.md`): every step checked against
code and data; 39 steps corrected or added (the mount templates become
null-safe in L2, before the data). Decided by the user:

- **O1 = B**: `PhotoEquipmentCompany.fullName` (String) keeps the full
  source name including the bracket part (for 38 of the 64 bracketed makers
  no name entry holds it); lists show the short name.
- **O2 = A**: all 19 German mount names are translated (above).
- **O3 = A**: the doubtful mark shows on the model form and as a column
  "Doubtful" in the `lensModels` list (5,249 of 7,999 source lenses carry
  it).

Lens family (series), OEM maker, version notes and free notes (German),
maker tier and the optical designs with patents stay for later features,
where they get a real model and an English translation.

## L17 Implementation notes, phases L3–L4

### L17.1 Phase L3a (2026-12-14): lookups by id

- `V0010__camera_views_by_producer_id.sql`: the providers `nikonCameras`,
  `minoltaCameras`, `chinonCameras` (views Nikon, Minolta, Chinon
  Cameras) filter on `producer.id` instead of `producer.name`; the ids are
  looked up by the old names while they still exist. `ProducerViewsTest`
  checks that the views show the same cameras as before (351 / 1 / 2).
- Tests find producers by their company's source key
  (`CameraProducerRepository.findByCompanySourceKey("maker:fujifilm")`) and
  mounts by source key (`CameraLensMountRepository.findBySourceKey`);
  X-Mount, which has no source key (L5.6), by its id
  (`KnownRows.X_MOUNT_ID`). The insert tests (Nikon, Mamiya, Ernemann,
  Fuji) no longer create producers or mounts; they look them up.

### L17.2 Phase L3b (2026-12-14): source names and company paths

- `V0011__producer_company_paths.sql` (rows by code): the mounts F-Mount
  and K-mount take their source names Nikon F and Pentax K (found by
  source key); the producer renderers `cameraProducerName` and
  `producerCaption`, their search and sort fields, the provider sort field
  of `allLensMountMappings` and the `cameraProducers` column read
  `company.name`, `company.foundedYear`, `company.closedYear`; the mount
  templates read `producer.company.name`. Every template is guarded
  (`{{#company}}…{{/company}}`, `{{#company.foundedYear}}…`), so a producer
  without company or years renders without error: `testCP001`,
  `Ernemann (1889-1926)`, `Mamiya (1940-Now)` (`SearchableSelectTest`).
- New provider `allCompanies` and renderer `companyName` (search and sort
  on `name`; 325 companies, so the select is searchable).
- `cameraProducer` form: the element `name` became the company select
  (`company`, ENTITY_SELECT, editable); `foundationYear`/`shutdownYear`
  became `foundedYear`/`closedYear`, `INPUT_NUMBER`, bound to
  `company.foundedYear`/`company.closedYear`, `Editable` false and
  `ReloadOnChangeOf company`. Deviation from L6.2: no separate read-only
  name field, because the company select already shows the name, and new
  elements would only appear below the table.
- Test configuration `e2eProducerFounded` reads
  `producer.company.foundedYear` as `INPUT_NUMBER`. Tests use the source
  names (Fujifilm, Zeiss Ikon, Pentax K, Nikon F) and Integer years; the
  UI test for a new producer chooses a company (Agilux Ltd.); the testkit
  closes a searchable select's list after reading its value.
- The guide pages that show the producer's own name and years are
  rewritten with L3c, when those fields are dropped.

### L17.3 Phase L3c (2026-12-14): the old producer fields leave

- `V0012__drop_old_producer_fields.sql`: `camera_producer` loses `name`,
  `foundation_year`, `shutdown_year` (SQLite DROP COLUMN, 3.35+); the
  entity `CameraProducer` and `findByName` are gone. A backend start
  leaves the dev schema unchanged (Hibernate `ddl-auto=update` adds
  nothing back), the GraphQL schema lost the three fields.
- Test form `e2eParentForm`: the element `e2eProducerName` became
  `e2eProducerCompany` (ENTITY_SELECT on `company`, `allCompanies` /
  `companyName`); tests create new producers as the camera role of
  Agilux Ltd. (`PhotoEquipmentCompanyRepository.findBySourceKey`).
- Guide pages (tutorial, how-tos, concepts, workflows), the form and list
  pictures and `domain-entities.puml` show company paths, source names and
  years (`Nikon (1917-Now)`). Corrected with it: since V0008 the
  Lens Mount column of `lensMountMappings` has a filter (search field
  `name`), since V0010 `nikonCameras` filters on `producer.id`.

### L17.4 Phase L4a (2026-12-14): companies and lens models

- `V0013__lens_configuration.py` (303 rows, by parent/type/code; the view
  nodes `lensModels` and `companies` with the fixed ids 22 and 35, so the
  tree shows them before `cameraProducers`): providers `companiesByName`,
  `namesOfCompany`, `cameraRolesOfCompany`, `lensRolesOfCompany`,
  `allLensProducers`, `lensModelsByProducer` (sort
  `producer.company.name`, `name`), `allLensModels`, `lensesOfModel`
  (sort `mount.name`; a left join keeps lenses without mount); renderers
  `lensProducerName` (`{{#company}}{{company.name}}{{/company}}`),
  `lensModelCaption` (`{{name}}{{#year}} ({{year}}){{/year}}`, search
  `name` and `producer.company.name`, because many model names lack the
  maker), `lensCaption` (model and mount, both guarded).
- Forms with labels: `companyForm` (name, fullName, years; GRIDs `names`,
  `cameraRoles` with row form `cameraProducer`, `lensRoles`, all
  `parentReference: company`), `companyNameForm`, `lensProducerForm`,
  `lensForm` (model, mount, years, mountCertainty), `lensModelForm`
  (producer, name, focal, aperture, kind, years, elementsGroups,
  milestone and doubtful as CHECKBOX, GRID `lenses` with
  `parentReference: model` and row form `lensForm`). Every element has an
  `Editable` row; the script refuses to finish otherwise.
- Tests: `LensConfigurationTest` (list paging, filter and sort on a
  three-step path, searchable selects, null-safe lens rows, the server
  sets the model and ignores a forged one, a new model saved with two
  pending lenses, no configuration issues), UI `LensFormsTest`.
- **Open, reported (L6.3, no framework change made):**
  1. A `SELECT` gets its options only at runtime from a provider; nothing
     fills them from an enum binding. The enum fields `kind` and
     `mountCertainty` are therefore shown read-only (review 4 assumed a
     SELECT over the enum).
  2. A list cell shows a Boolean as its raw value (`true`/`false`), not
     ✓ or empty as L6.1 asks for the column Doubtful.

### L17.5 Phase L4b (2026-12-14): the lenses list

- `V0014__lenses_view.py`: provider `lensesByProducer` (sort
  `model.producer.company.name`, `model.name`, `mount.name`) and the view
  `lenses` (fixed id 21, first node of the tree) with the columns of
  L6.1 as plain dot paths (Producer, Lens, Mount, Focal length, Aperture,
  Kind, Year), form `lensForm`, "+" active. The model select of
  `lensForm` is searchable since V0013 (typing narrows the 7,789 models).
- Tests: backend `LensListTest` (11,311 lenses, first and last page,
  filter by producer Leitz (246) and sort by mount, the 522 lenses
  without mount have an empty mount cell, the model select narrows,
  deleting the mount Barrel is refused: 943 lenses), UI `LensListTest`
  (tree order lenses, lens models, companies; the list; a lens created
  with "+", model and mount chosen by searching, then deleted).
- `filteredEntitySelect.md` F9.3: the click/reopen effect is settled (only
  with semantics switched on; mouse users are not affected).
- **Walkthrough on dev** (a copy of the dev DB, every list with sort,
  next page and filters, every form, every searchable picker with a
  typed term, filters on three-step paths; two runs): 133 requests, the slowest
  138 ms (evaluation of the camera form); the model picker over 7,789
  models answers in 29 ms, the lens list in 43 ms. Nothing near 1 s; no
  index beyond those of V0007 is needed.

### L17.6 Topic CW51A W3 (2026-12-15): the enum fields as dropdowns

- Framework: a `SELECT` or `RADIO_GROUP` bound to an enum offers the
  enum's constants (`dataForms.md`, "Options of SELECT and RADIO_GROUP
  from an enum binding"); shown as the constants are (`PARTLY`), readable
  labels later.
- `V0015__lens_enum_selects.py` (app script, dev DB and snapshot):
  `lensModelForm.kind` and `lensForm.mountCertainty` change from
  `INPUT_STRING`, `Editable false` to `SELECT`, `Editable true` (4 rows;
  each must hold the old value, else the script stops).
- Tests: backend `LensConfigurationTest` (both fields editable selects
  with the 11 and 3 values; a chosen kind is saved), UI `LensFormsTest`
  (kind and mount certainty chosen, saved, reopened, set back); the
  walk-through no longer lists them as known gaps and fills every enum
  choice field of a new record.

### L17.7 Topic CW51A W7 (2026-12-15): year pickers with validity rules

- `V0017__year_pickers_and_rules.py` (app script, dev DB and snapshot,
  identical row ids 696–765): the 10 editable year elements
  `companyForm.foundedYear/closedYear`, `companyNameForm.fromYear/toYear`,
  `lensProducerForm.fromYear/toYear`, `lensForm.fromYear/toYear`,
  `lensModelForm.year/yearTo` change from `INPUT_NUMBER` to `YEAR_PICKER`
  (`dataForms.md`, "Year picker") and get a `ValidityRule`
  (`<element>_validity`, `validity.md` VR1) with a generated
  `INJECTABLE_CLASS` expression (`companyFoundedYearValid` …
  `lensModelYearToValid`) that has its own message:
  - every year: empty, or 1700 .. next year, the next year computed when
    the rule runs: "Year must be between 1700 and 2027." (in 2026);
  - a "to" year also: not before its "from" year of the same record:
    "Must not be before foundedYear." (the label the form shows, which is
    the element code).
- Not changed: the two locked dotted years of the `cameraProducer` form
  (`company.foundedYear/closedYear`) stay `INPUT_NUMBER` without rules,
  and `camera.releaseYear` stays a year-month. Only rows are added, so the
  element order (row id) is unchanged.
- Tests: backend `YearRulesTest` (exactly these 10 year pickers, each with
  a rule; the locked ones unchanged; **data fit**: every stored company,
  name, lens producer, lens and lens model passes every rule of its form;
  the messages and the refused save); UI `YearFieldsTest` (Leitz: ▲ steps,
  1650 and a closed year before the founded year give their messages and
  Save is refused; a lens model's year to picked in the grid before its
  year); the walk-through's value hints give every year field a year that
  passes (from 2000, to 2001).

### L17.8 Topic CW51A W8 (2026-12-15): focal kind, numbers, note, elements/groups

- Entity `CameraLensModel` (data only, no logic): `focalKind`
  (`FocalKind` UNIFOCAL, VARIOFOCAL, RANGE, UNKNOWN; column `focal_kind`
  with the CHECK constraint Hibernate writes), `note`, `elements`,
  `groups` (columns `element_count`, `group_count`), `design` (the column
  `elements_groups`, renamed in Java). `focal` and `aperture` are no
  longer mapped; their DB columns stay until "Lens model update".
- `V0018__lens_focal_kind_data.py` (app script, schema + data, PRAGMA
  guard, `--dry-run`; both DBs): focal "to" > "from" → VARIOFOCAL if kind
  ZOOM, else RANGE; one value → UNIFOCAL; no number → UNKNOWN; 17 rows
  whose numbers were sizes, inches or catalogue numbers (305, 872, 886,
  892, 898, 1125, 1131, 1138, 1145, 1146, 2123, 2793, 2851, 3385, 5701,
  5704, 7434) → UNKNOWN without focal numbers. Result VARIOFOCAL 1,615,
  RANGE 570, UNIFOCAL 4,877, UNKNOWN 727 (dev 728: test row 7790); the
  script stops without writing if a count differs. "To" (focal and
  aperture) emptied for UNIFOCAL and UNKNOWN. An old focal or aperture
  text that says more than the remaining numbers (compared after: comma
  → point, no spaces, every dash → "–", no "mm", no "f/" or "1:", "50.0"
  → "50") goes into the note as "Focal: … · Aperture: …"; a placeholder
  text ("–", "?") says nothing and is not copied: 198 notes (focal 117
  saying more, 81 text only; aperture 3 saying more). Design "n/m" →
  elements, groups, text cleared (4,796); "n/?" → elements only, text
  kept (65); 162 other texts kept.
- `V0019__lens_model_form_and_lists.py` (app script, config): parts that
  stay are **moved** to new ids as whole subtrees, never created again
  (order = row id), so the kind dropdown (V0015), the year pickers and
  rules (V0017) and the lens table keep their rows. `lensModelForm` in
  the order producer, company, name, focalKind, focalFrom, focalTo,
  apertureFrom, apertureTo, kind, year, yearTo, elements, groups, design,
  note, milestone, doubtful, lenses:
  - `company`: read-only `producer.company.name`, reloads on producer
    and focalKind; `focalTo`/`apertureTo` reload on company. This chain
    refreshes their visibility without emptying their values (the
    frontend empties only direct dependents of a changed field).
  - `focalKind`: RADIO_GROUP over the enum, mandatory, no default.
  - `focalTo` (mandatory) and `apertureTo`: visible for VARIOFOCAL and
    RANGE (snippet `lensModelHasFocalRange`); hidden = saved empty.
  - Validity rules with their messages: focal and aperture "At least
    0.5, at most 2 decimals." (exact, `BigDecimal`), focalTo "Must not be
    before focalFrom.", apertureTo "Fill in 'to' as well." when
    apertureFrom is filled, elements/groups "At least 1.".
  - `note` TEXTAREA; the text fields `focal`/`aperture` removed.
  - Lists: lens models Producer, Lens, Focal from, Focal to, Aperture
    from, Aperture to, Kind, Year, Doubtful, Note; lenses Producer, Lens,
    Mount, Focal from, Focal to, Aperture from, Aperture to, Kind, Year,
    Note. The text columns are gone.
- Not as in the mock-up (no framework concept for it yet): labels are the
  element codes (`focalFrom`, not "Focal from (mm)"), every field takes a
  full row, the radio lists its values one below the other as the enum
  constants, the note has the default 3 rows.
- Tests: backend `LensModelFormTest` (element and column order, moved
  parts keep their settings, the chain, messages, a zoom and a prime
  saved, a zoom without focal to refused; **data fit**: every stored lens
  model passes every rule and the mandatory check of its visible
  fields), `LensDataTest`, `LensEntitiesRoundTripTest`; UI
  `LensModelFocalKindTest` (model 202: focal kind to UNIFOCAL and back
  keeps 70; a zoom and a prime created and deleted).

### L17.9 Topic CW51A W9 (2026-12-15): Camera Role form, role years, dev clean-up

- `V0020__camera_role_form.py` (app script, config, both DBs; rows
  956–1030):
  - new form `cameraRoleForm` (label "Camera Role", entity
    `CAMERA_PRODUCER`), the shape of the lens role form: `company`
    (ENTITY_SELECT over `allCompanies`, mandatory; locked by the table's
    `ParentReference company`), `fromYear`, `toYear`;
  - `companyForm.cameraRoles` opens it (its `GridDataFormRef` changed
    from `cameraProducer`); the table shows the role's years as before;
  - the `cameraProducer` form gets the role's own years `roleFromYear`
    and `roleToYear` (bindings `fromYear`/`toYear`) after the company's
    locked years and before the mount table: `lensMountMappings` was
    **moved** as a whole subtree to new ids (1010–1026), never created
    again (order = row id);
  - these 4 year elements are `YEAR_PICKER` with validity rules like
    L17.7 (`cameraRoleFromYearValid`, `cameraRoleToYearValid`,
    `cameraProducerRoleFromYearValid`, `cameraProducerRoleToYearValid`):
    1700 .. next year, "to" not before "from" ("Must not be before
    fromYear." / "… roleFromYear.");
  - `lensMountMappingForm` gets the element `comment` (INPUT_STRING), so
    the table's column Comment can be filled.
- `V0021__remove_dev_test_rows.py` (app script, data): deletes the
  hand-made test rows of the dev DB, each by id **and** its values (stops
  if they differ or another row still points at them), children first:
  lens 11312, lens model 7790 "TestLens001", mount assignment 10, camera
  producer 14, company name 582 "TC01", company 326 "TestCompany". The
  snapshot has none of them (no-op there). Company 324 "testCP001" stays.
- Tests: backend `CameraRoleFormTest` (form, grid row form, element
  order, the moved table keeps its settings, messages, refused save),
  `YearRulesTest` (14 year pickers; **data fit**: the 13 camera producers
  pass the role year rules of both forms); UI `CameraRoleFormTest` ("+"
  in Leitz's camera roles opens the Camera Role form, company locked, a
  wrong "to" year refused, a role 1930–1935 saved, shown in the table and
  deleted; the producer form shows the role years above the mount
  table); the walk-through has no known gaps left.

## L18 Lens model update (decided; built 2026-12-17/18)

### L18.1 Status and how it was decided

- **Status** (2026-12-18, end of B-Run 4): built up to B10. Done: R0, P1,
  track A (A0–A4b, V0022–V0038) and track B B0–B10 (V0039–V0062): the
  importer, market prices, dating and new models, mounts and formats,
  names and texts, companies and brands, versions and lenses with their
  facts, shutter options, constructions and patents, the lens setup data
  and the lens lines; each phase has its "Done" note in L18.19. **Remains:**
  B11 (fixed lenses and cameras: after the cameras topic, CS / CM), B12
  (sources and claims: after the framework record link, L18.21 / CW51B
  I9), B13 (collection: after B3 and B12, with the camera-key step), and
  the open points of L18.20 (NX; the form key check on an edit; the empty
  relay `company` after a focal kind change; delete in the read-only lens
  overview; pending rows of a hidden table), plus the lists the B-Run
  notes leave for the user (YK, the MERGER / PARTNER pairs, the NH
  comparison, LNP). The decisions Claude took under AU are in L18.33;
  push only on the user's word.
- **Where:** parley topic `lens-model-update` (project cyrodracs),
  state of round 108, 2026-12-17. The topic started from the
  roadmap entry "Lens model update" in `specifications.md` (added
  2026-12-15 during CW51A).
- **Inputs:** the terms of the lens data-gathering project of the
  photography Claude (knowhowAi), the overall UML picture of the topic,
  rubber-duck reviews 3–11 (model, plan against the code and both
  databases, data readiness of the export request R1) and four
  data-readiness reviews; which review led to which decision is in the
  decision lists L18.22–L18.33.
- **Decision IDs.** Every part below names the decision it comes from,
  e.g. "(decision VK)". The later decision counts (decision CX):

  | Decided | IDs |
  |---|---|
  | Lens model and lens | ID, VA, KF, VK, KN, LF, OD, MK, FK, ZK, VF, AA, EK, LV, VT, AN, MV, VNO, DS, DS2 |
  | Mounts and fixed lenses | PM, FG, EC, NM, PJ, UA, UM, SM, UP (FX superseded by PM, PM refined by FG and UP; UC replaced by UA) |
  | Cameras | CS, CM: the camera side is a later topic of its own |
  | Shutters | SH (partly replaced per CX), US, SR, USP |
  | Makers and brands | MB, WM, RK, PB |
  | Construction and patents | LS, CT, SG, EG, PC, MP, NM (DE partly replaced per CX) |
  | Names, lines, dating, evidence | ND, LM, SF, ML, DC, DF, MC, YL, YI, VL, SK, UM2, MDT, LKD (YR replaced by YI; LK dropped by LKD) |
  | Collection, prices, later | IT, LF, MD, MU, MA, BY, LT (partly replaced per CX), SN, CI, IP |
  | Data and process | DP, TD, SP, OR, DD, PR, KS, UR, UF |
  | UI: how the model enters the screens (L18.25) | UV, UN, UD, UE, UL, UK, UO (and UP, above), IC, IL |
  | Implementation (L18.19) | IO, IK, IU, IR, IB, EA, MCK, XM, VN, VY, ND2, FT, BK, XU, XT, VS, CO, AP, MKN, the run layout |
  | Export format (L18.18) | XP, XI, XF, PL, LN |
  | Open (L18.20) | NX (only the start, T0), Q2, the rest of RF11 and review 7's track B points listed there (the rest of RF10 is settled by UP) |

  FK (focal kind on the lens) and US (option row to a shared unknown
  shutter) were decided after round 67; the later ones are listed by
  round in L18.22 (69), L18.23 (72–75), L18.24 (76–77), L18.26 (79–86),
  L18.27 (87–88), L18.28 (90–93), L18.29 (97–99), L18.30 (100–106),
  L18.31 (108), L18.32 (119, track B gates) and L18.33 (Claude under
  AU, and the user's BG1, AD, PX). Each is worked into the section it
  refines.

- **Contradictions resolved (decision CX):** SG wins over DE
  (constructions and patents now, not later); PM wins over SH (a barrel
  lens is its own lens on the mount Barrel, there is no "without
  shutter" option); LF wins over LT for the price when new (used-market
  prices: decision MD).
- **Order (decision OR):** the lens phases come first, the framework /
  application separation later. This accepts more registration lines per
  entity now and moving the lens scripts to `A*` later.
- **Spec home (decision SP):** this section and the ones after it in
  `lenses.md`.

### L18.2 Overview picture

The model as built (redrawn from the code of 2026-12-18: track A and
B0–B10). Green = new class, white = existed before L18, grey = not built
yet (B11–B13, later topics) or a field still planned. In white classes,
new fields are written in green. Ids, `sourceKey` columns and the join
entities' own ids are not shown.
Every `Certainty` field is required with default UNKNOWN (L18.12).

```{uml}
@startuml
hide circle
hide methods
skinparam backgroundColor #FFFFFF
skinparam classAttributeIconSize 0
skinparam packageStyle rectangle
skinparam class {
  BackgroundColor #FFFFFF
  BackgroundColor<<new>> #E8F5E9
  BackgroundColor<<later>> #EEEEEE
  BorderColor<<later>> #999999
  FontColor<<later>> #777777
}
title Lens model update - as built up to B10, L18 - green = new, white = existed before L18, grey = not built yet

package "Companies and brands - WM MB RK RDR PB" {
  class PhotoEquipmentCompany {
    name, fullName, foundedYear / closedYear
    <color:#2E7D32>note - rare relation kinds, one per line, RK NH</color>
  }
  class CompanyName {
    name, from / to
  }
  class CompanyRelation <<new>> {
    kind : TAKEOVER / MERGER / RENAME / CONTRACT\n DISTRIBUTION / SPIN_OFF / PARTNER
    directed - true: company acts on otherCompany, RDR
    from / to, certainty, note
  }
  class Brand <<new>> {
    name, note - only pure labels, PB
  }
  class BrandOwnership <<new>> {
    kind : OWNER / LICENCE
    from / to, certainty, note
  }
  class CameraLensProducer {
    from / to
  }
  class CameraProducer {
    from / to
  }
  class CameraLensShutterProducer <<new>> {
    from / to
  }
}

package "Lens model, version, lens - VA VK KF MK VF ML MU AA YL VT AN RL" {
  class CameraLensModel {
    name - holds the focal, focal texts dropped in A3c-1, FT
    kind = lens type : NORMAL / WIDE / TELE / ZOOM / MACRO\n FISHEYE / MIRROR / CONVERTER / ENLARGER / SPECIAL / OTHER - ZK
    <color:#2E7D32>fromEarliest, fromLatest, fromCirca</color>
    <color:#2E7D32>toEarliest, toLatest, toOngoing</color>
    <color:#2E7D32>datingCertainty, datingReason - MDT, L18.12</color>
    <color:#777777>years = span of its versions, later computed, not stored - YL</color>
    <color:#2E7D32>summary - one English line, DS DS2</color>
    <color:#2E7D32>description - English intro, long text, DS DS2</color>
    <color:#2E7D32>imageCircleMm - OD</color>
    <color:#2E7D32>converterFactor - lens type CONVERTER only, LF</color>
    milestone, <color:#2E7D32>milestoneReason</color>, note
    <color:#2E7D32>element and group counts only on the construction - NH</color>
  }
  class CameraLensVersion <<new>> {
    name - optional, English, e.g. "II", VN DS2
    label = model name · name - computed, not stored, VN
    dating fields as on the model - VY MDT
    note - plain text, e.g. built-in hood, VNO
    order codes = names of kind CODE - VT
    weightG, diameterMm, lengthMm
    minFocusM, maxMagnification
    apertureBlades, roundedBlades
    smallestAperture - AN
    apertureScale - optional : F_NUMBER / RELATIVE_EXPOSURE - AN
  }
  class CameraLens {
    <color:#2E7D32>nameAddition - VA</color>
    <color:#2E7D32>focalKind : UNIFOCAL / VARIOFOCAL / RANGE / UNKNOWN - FK</color>
    <color:#2E7D32>focalMin / focalMax - KF</color>
    <color:#2E7D32>largestApertureWide / largestApertureTele - AN</color>
    <color:#2E7D32>applicationArea : CAMERA / ENLARGER / CINE / PROJECTION - AA</color>
    <color:#2E7D32>  required, default CAMERA - ND2</color>
    <color:#2E7D32>dating fields as on the model - B1, MDT</color>
    <color:#2E7D32>  replace the empty fromYear / toYear</color>
    mountCertainty <color:#2E7D32>: Certainty - required, default UNKNOWN, ND2</color>
    <color:#2E7D32>apertureMechanism : MANUAL / CAMERA_CONTROLLED / PRESET</color>
    <color:#2E7D32>  AUTOMATIC / ROTATING_DISC / ELECTROMAGNETIC</color>
    <color:#2E7D32>  WATERHOUSE / IN_SHUTTER / UNKNOWN - VF RL</color>
    <color:#2E7D32>stabilised, oftenSoldAsKit - VF</color>
  }
  class FilterSystem <<new>> {
    name - unique, e.g. "Screw-in 52 mm"
    kind : SCREW_IN / DROP_IN / REAR / SLIP_ON\n FRONT / SERIES / BUILT_IN - RL
    size - mm, or the Series number
  }
  class LensHood <<new>> {
    code - HN-1 and others, note
  }
  class FocusDrive <<new>> {
    name, note
  }
  class CameraLensPrice <<new>> {
    price when new - LF
    amount, currency, year, market, note
    source : Source - optional
  }
  class CameraLensMarketPrice <<new>> {
    low, high, currency, priceDate - MU
    versionText - optional, source : Source - optional
  }
  class CameraLensNote <<new>> {
    kind : COATING / FINISH / EDITION
    from / to, text
  }
  class CameraLensModelRelation <<new>> {
    kind : LICENSED / UNLICENSED_COPY\n BRAND_ONLY / TAKEN_OVER / UNCLEAR\n SUCCESSOR - MV
    fromModel = the copy, licensee or successor
    toModel or only toCompany - one required
    certainty, note
  }
  class CameraLensModelBuilder <<new>> {
    company or text - one required, only when\n another company built it, PB
    from / to, certainty, note
  }
  class CameraLensModelName <<new>> {
    name, kind : ENGRAVED / CATALOGUE / REGIONAL / CODE / FORMER
    from / to, note
  }
  class CameraLensLine <<new>> {
    name, kind : SERIES / SYSTEM / GROUP - ML
    from / to, note
  }
}

package "Mounts, adapters, formats - PM MK LM OD EC PJ MKN" {
  class CameraLensMount {
    name
    kind : BAYONET / THREAD / BARREL / SHUTTER\n <color:#2E7D32>ATTACHMENT</color> / FIXED / <color:#2E7D32>UNKNOWN</color> / ADAPTER_SYSTEM
    <color:#2E7D32>  required, MKN</color>
    flangeMm, <color:#2E7D32>threadSize</color>
    from / to, <color:#2E7D32>note</color>
  }
  class CameraLensMountGeneration <<new>> {
    name - Pre-AI, AI, AI-S, unknown - KN
    from / to, note
  }
  class CameraLensAdapter <<new>> {
    from / to, note
  }
  class ImageFormat <<new>> {
    name, widthMm / heightMm, note
  }
}

package "Shutters - SH PM US USP" {
  class CameraLensShutter <<new>> {
    name, from / to
    shared row unknown - US
    of the company unknown - USP
  }
  class CameraLensShutterSize <<new>> {
    size, cellThread
  }
  class CameraLensShutterOption <<new>> {
    from / to, certainty
  }
}

package "Construction and lens setup - LS CT SG MD MP NH" {
  class CameraLensModelConstruction <<new>> {
    kind : OWN_DESIGN / TYPE_EXAMPLE
    certainty, note
  }
  class CameraLensConstruction <<new>> {
    name - the design id
    elementCount / groupCount - only here, NH
    typeCertainty
    designer - text as the source names him, MD
    note
  }
  class CameraLensConstructionPatent <<new>> {
    exampleNumber - MP NM
  }
  class Patent <<new>> {
    country, number, kindCode, rawNumber
    assignee, inventor
    filedDate / grantedDate, link, note
  }
  class CameraLensConstructionType <<new>> {
    name - tree, fromYear, note
  }
  class CameraLensFeature <<new>> {
    code - eight codes, VL
    name, note
  }
  class CameraLensSurface <<new>> {
    surfaceIndex, radius, thickness
    nd / vd, semiDiameter
    stop, mirror, conic, extra
  }
  class CameraLensAsphericCoefficient <<new>> {
    power, coefficient
  }
  class CameraLensZoomPosition <<new>> {
    position, focal, backFocus, fNumber
  }
  class CameraLensZoomGap <<new>> {
    surfaceIndex, distance
  }
}

package "Cameras - FG PM NM - camera side: later topic, CS CM" {
  class Camera {
    name, releaseYear, photoEquipmentMarketSegment
    <color:#777777>generic lens type, focal, aperture - FG, not built</color>
  }
  class CameraBuiltInLens <<later>> {
    factoryOption - NM, B11
  }
  class CameraLensMount2CameraProducer {
    comment
  }
}

package "Collection - IT BY MU SN CI - B13" {
  class CollectionItem <<later>> {
    status : OWNED / WISHED / SOLD
    serialNumber, engraving
    built earliest / latest, certainty, source : Source - BY
    condition, wishReason - CI
    fittedWith - text until MA, CI
  }
  class SerialNumberRange <<later>> {
    company - required, model or line - optional
    method : TABLE / LINEAR - SN
  }
  class SerialNumberReferencePoint <<later>> {
    serial, year, source : Source - SN
  }
  class User <<later>>
  class ItemPrice <<later>>
}

package "Evidence - ND DC SK RP" {
  enum Certainty <<new>> {
    SURE / PROBABLE / GUESSED / UNKNOWN
  }
  class Source <<new>> {
    title, author, link
    kind - optional : BOOK / ALMANAC / CATALOGUE / DEALER\n EXHIBITION / WEBSITE / DATABASE / OWN_OBSERVATION
  }
  class SourceKeyHistory <<new>> {
    recordType : LENS / VERSION / MODEL
    recordId - no foreign key
    oldKey / newKey - newKey empty: retired, RP
    phase, changedAt - written by the importer only
  }
  class SourceClaim <<later>> {
    any record + field
    page, note - B12
  }
}

PhotoEquipmentCompany *-- CompanyName
CompanyRelation --> PhotoEquipmentCompany : company
CompanyRelation --> PhotoEquipmentCompany : otherCompany
Brand *-- BrandOwnership
BrandOwnership --> PhotoEquipmentCompany : company
PhotoEquipmentCompany -- CameraLensProducer
PhotoEquipmentCompany -- CameraProducer
PhotoEquipmentCompany -- CameraLensShutterProducer

CameraLensModel --> Brand : soldUnder - optional
CameraLensModel --> CameraLensProducer : producer
CameraLensModel *-- CameraLensModelBuilder
CameraLensModelBuilder --> PhotoEquipmentCompany : company - optional
CameraLensModel *-- CameraLensModelName
CameraLensModel -- CameraLensModelRelation : fromModel / toModel
CameraLensModelRelation --> PhotoEquipmentCompany : toCompany - optional
CameraLensLine --> CameraLensProducer : producer
CameraLensLine --> CameraLensLine : parent - a GROUP line
CameraLensLine "*" -- "*" CameraLensModel : CameraLensLineMember
CameraLensModel --> ImageFormat : format - optional
CameraLensModel *-- CameraLensModelConstruction
CameraLensModelConstruction --> CameraLensConstruction
CameraLensModel "1" *-- "1..*" CameraLensVersion
CameraLensVersion "1" *-- "*" CameraLens
CameraLensVersion "*" -- "*" FilterSystem : CameraLensVersionFilterSystem - VT
CameraLensModelName --> CameraLensVersion : version - kind CODE, VT

CameraLens --> CameraLensMount : mount
CameraLens --> CameraLensMountGeneration : generation - required
CameraLens *-- CameraLensNote
CameraLens *-- CameraLensShutterOption : mount kind SHUTTER
CameraLensVersion --> LensHood : hood
CameraLens --> FocusDrive : focusDrive
CameraLensVersion *-- CameraLensPrice
CameraLensModel *-- CameraLensMarketPrice
CameraLensMount *-- CameraLensMountGeneration
CameraLensMount --> ImageFormat : defaultFormat
CameraLensMount --> CameraProducer : producer - role link, SF
CameraLensAdapter --> CameraLensMount : system
CameraLensAdapter --> CameraLensMount : cameraMount

CameraLensShutterProducer *-- CameraLensShutter
CameraLensShutter *-- CameraLensShutterSize
CameraLensShutterOption --> CameraLensShutterSize

CameraLensConstruction --> CameraLensConstructionType : type
CameraLensConstructionType --> CameraLensConstructionType : parent
CameraLensConstruction "*" -- "*" CameraLensFeature : CameraLensConstructionFeature
CameraLensConstruction *-- CameraLensConstructionPatent
CameraLensConstructionPatent --> Patent
CameraLensConstruction *-- CameraLensSurface
CameraLensSurface *-- CameraLensAsphericCoefficient
CameraLensConstruction *-- CameraLensZoomPosition
CameraLensZoomPosition *-- CameraLensZoomGap

Camera --> CameraProducer
Camera --> CameraLensMount2CameraProducer : mount via producer
CameraLensMount2CameraProducer --> CameraLensMount
CameraLensMount2CameraProducer --> CameraProducer
Camera *-- CameraBuiltInLens
CameraBuiltInLens --> CameraLens : on the shared mount Fixed
Camera ..> CameraLens : usuallySoldWith - optional, not built

CollectionItem --> CameraLens
CollectionItem --> Camera
CollectionItem --> CameraLensModel
CollectionItem --> CameraLensShutterSize : own shutter - optional, CI
SerialNumberRange --> PhotoEquipmentCompany : company
SerialNumberRange --> CameraLensModel : optional
SerialNumberRange --> CameraLensLine : optional
SerialNumberRange *-- SerialNumberReferencePoint
CollectionItem ..> User
CollectionItem .. ItemPrice

Source *-- SourceClaim
SourceClaim --> Patent : optional - SK
@enduml
```

### L18.3 What changes against today's tables

Today (L3, L17): `PhotoEquipmentCompany`, `CompanyName`,
`CameraLensProducer`, `CameraProducer`, `CameraLensMount`,
`CameraLensModel`, `CameraLens`, `Camera`,
`CameraLensMount2CameraProducer`. In short:

- **New level between model and lens:** `CameraLensVersion` (decision
  VK). A lens belongs to a version, the version to the model. The lens
  gets its version link in two steps (decision LV, L18.5).
- **Focal and aperture move from the model to the lens** (decision KF).
  The model's focal and aperture text columns are dropped too (decision
  FT, phase A3c-1); the model name already holds the focal.
- **Dating and certainty:** the model's `year`, `yearTo` and `doubtful`
  become year ranges with a dating reason and a certainty; the lens's
  `mountCertainty` uses the one certainty list (decisions DC, DF, MC).
  `doubtful` is dropped after the migration.
- **Mounts:** new kinds `ATTACHMENT` and `UNKNOWN`; the kinds
  `ENLARGER`, `CINE` and `OTHER` go (decisions PM, MK). The mounts
  "Enlarger", "Cine (small gauge)" and "Projection/lantern" are deleted
  (decisions EC, PJ), "M39 enlarger" stays with kind THREAD (decision
  EC). The hand-made mount "X-Mount" is deleted (decision XM). New:
  mount generations, adapters, image formats.
- **Lens:** new application area (decision MK, placed on the lens by
  AA), required with default CAMERA (decision ND2); lens types `ZOOM`
  and `ENLARGER` stay (decisions ZK, EK).
- **Version:** most lens facts and the price when new sit on the new
  version (decision VF, L18.14).
- **Camera:** links to its built-in lens(es) through `CameraBuiltInLens`
  and may store a generic lens (decisions FG, NM). The rest of the
  camera side comes later in its own cameras topic (decisions CS, CM,
  L18.7).
- **40 new entities** (recounted in the picture of L18.2, round 106,
  review 9): 37 new classes, plus the three join entities
  `CameraLensVersionFilterSystem` (version–filter system),
  `CameraLensLineMember` (line–model) and
  `CameraLensConstructionFeature` (construction–feature), as the code
  has no `@ManyToMany`; plus the enum `Certainty`. `ItemPrice` and
  `User` come later. Each needs its registration lines (L7.1), entity,
  repository, configuration rows and tests. *As built (2026-12-18):* the
  planned count of round 106; the L18.2 picture now shows the model as
  built, with the classes of B11–B13 (built-in lens, collection item,
  serial ranges, source claims) still grey, and adds `SourceKeyHistory`
  (RP).
- **Model texts** (decisions DS, DS2): the model gets an English
  `summary` and `description` from the export (L18.4).

### L18.4 The lens model

- **Lens type and application area are two fields** (decision MK). The
  lens type (`kind`, on the model) says what a lens is for: NORMAL, WIDE,
  TELE, MACRO and the other existing values. The new **application
  area** says where it is used: CAMERA, ENLARGER, CINE, PROJECTION. It
  sits on the lens, not on the model (decision AA): each lens has its
  use, and a model's areas are seen through its lenses (L18.5). `ZOOM`
  stays a lens type: a zoom is a kind of lens; the focal kind VARIOFOCAL
  on the lens stays as well (decision ZK). `ENLARGER` stays a lens type
  too, like ZOOM; the application area adds where a lens is used
  (decision EK). So the lens type list needs no CHECK change.
- **Focal text:** the numbers live on the lens (decision KF). The
  model's focal and aperture text columns (`focal`, `aperture`) are
  dropped in phase A3c-1 (decision FT): they only repeat the name and
  the numbers. Example: model 1491 "Vario-Sonnar T* 28–56 mm
  f/3.5–6.5 (Contax TVS)" has the texts "28–56" and "3.5–6.5" next to
  the numbers 28 and 56. The
  computed range from the lenses is a parked framework concept (L18.21).
- **Dating** on the model as ranges with reason and certainty; the
  field names and rules are in the table of L18.12 (decision MDT).
  The model years are the span of its versions (decision YL); stored
  for now, later a computed field (L18.21).
- **Summary and description** (decisions DS, round 103, and DS2, round
  106): the model gets `summary` (one English line, at most about 120
  characters) and `description` (English, a long text column, not
  varchar(255)). The photography Claude writes both during the export
  (`lens_model.yaml`, L18.18), pilot first. The summary is a new
  one-liner, not a translation: it leaves out the facts photracs keeps
  as fields (years, aperture, element and group counts, mount). The
  description comes from the catalogue page intro; a placeholder intro
  ("Objektiv von <Firma>.", 2,067 pages, count of the fourth
  data-readiness review) or an intro
  shared with other pages gives an empty description. Pages with
  `overview: true` (143 family pages) are skipped. The German original
  stays in knowhowAi and in the export snapshot in git. Both are free
  texts, not facts: they need no certainty or sources. The model's
  existing `note` (varchar(1000), used on 198 models) stays a short
  free note next to them.
- **Optical data** (decision OD): optional image format (master table
  `ImageFormat`, name and width × height in mm) and image circle. When
  the model has no format, it shows the mount's default format as "from
  mount". Missing means unknown, never guessed. The angle of view is
  computed (parked framework concept, L18.21).
- **Converter factor** on the model (decision LF), for converters.
- **Milestone:** the flag stays; a milestone reason is added (decision
  MD, details come as a question).
- **Same models, two apertures:** "Retina-Heligon C f/2 and f/2,8"
  becomes two models (decision VK). The existing key stays on one of
  them; the other gets a new `lens:<catalogue id>` key and
  `split_from:` the old key in the export (L18.18).

### L18.5 Versions and lenses

- **A lens is what you buy** (decision VA): model + mount + coupling
  generation + focal + years. A lens has no name of its own, only an
  optional name addition.
- **Application area on the lens** (decision AA): CAMERA, ENLARGER,
  CINE or PROJECTION per lens. A model with a barrel lens and a cine lens
  (e.g. 5476 "Kynor 1 : 3,5") has both areas, one per lens; the model
  shows its areas through its lenses.
- **Lens → version in two steps** (decision LV): first the lens gets its
  version link and keeps its model link; one phase later the model link
  goes and the stored paths `model.*` read lens → version → model
  (`version.model.*`; 13 today, fewer by then: A3c-2 lists them by
  code). This is only how it is built; the target is VK.
- **Version** (decisions VK, VF): `CameraLensVersion` sits between model
  and lens. It holds the years, the filters (a list), the order codes
  (names of kind CODE, decision VT), the weight, the smallest aperture
  (decision AN) and the other lens facts of one version (list in
  L18.14) and the price when new (L18.16). A model with one version gets one version row. Example
  (review 3): Leitz Elmarit-R 35 mm f/2.8 on Leica R had three versions,
  1964–1974 (filter Series 6, 11101), 1974–1979 (E48/Series 7, 11201) and
  1979–1996 (E55, built-in hood, 11231/11251). Version 2 has two filters
  and version 3 two order codes: both are lists on the version (decision
  VT). The built-in hood goes into the version's `note` (decisions XF,
  P4, and VNO).
- **Version note** (decision VNO, round 106): `CameraLensVersion` has a
  plain `note` text field (optional). The lens keeps its dated
  `CameraLensNote` rows (COATING / FINISH / EDITION).
- **Version name** (decisions VN, DS2): the version has an optional
  `name` (text, English). Phase A3a-1 leaves it empty; the export fills
  it from the source in English (e.g. Elmarit-R 35: "I" / "II" / "III"
  as thelensdb, for the source's "erste / zweite / dritte Fassung").
  The label shown in selects and tables is computed, not stored: the
  model name, plus " · " and the version name when the name is not
  empty.
- **Model names are not unique** (decision MV, round 106): 25 models
  share name and producer with another model, in 12 groups (dev and
  snapshot, 2026-12-17; 8 groups with 17 models are Leitz, a pilot
  maker). Examples: 6296 / 6297 / 6298 "Summilux-R 50 mm f/1,4"
  (1969–78, 1978–98, 1998–2009) and 2354 / 2355 "Elmarit-R 180 mm
  f/2,8". The catalogue often has one record per version, so photracs
  has one model per version there. A select or caption that shows only
  "name · version" is therefore not unique; it needs the year or the
  key as well.
- **Models that are really versions** (decision MV): the photography
  Claude decides per group in the export. Same optical design → one
  model: the earliest model key survives; the other models become
  versions `<surviving key>/v<n>` with `replaces:` their old model key;
  their lenses (and collection items) move to that version, and phase
  B3 deletes the extra models. A new design → it stays its own model,
  linked by a `CameraLensModelRelation` of the new kind SUCCESSOR
  (L18.11).
- **Years on model, version and lens** (decision YL): version and lens
  years are the facts; the model years are the span of its versions
  (later computed, L18.21). In phase A3a each model gets one version;
  its dating fields stay empty, and the model dating stays the one to
  edit (decision VY, replaces the copy of YL). When the export brings
  real versions with years (B3), the model years become their span
  (YL). Lens years stay empty until the export gives them.
- **Lens key** (decisions VK, KF, UA): version + mount + generation (VK),
  with the focal of KF and the application area (UA, round 86). The
  export key adds the area only when it is not CAMERA (decision XP,
  L18.18). On the lens (decision VF): mount, generation,
  the years on that mount, aperture mechanism, focus drive, stabiliser;
  also focal and the largest aperture at the short and the long end,
  `largestApertureWide` / `largestApertureTele` (decisions KF, AN). Example: a series model with separate focal
  lengths has one lens per focal length.
- **Unknown values are real rows** (decision KN): an `Unknown mount`
  and, per mount, one generation "unknown". So the key has no empty
  mount or generation. A uniqueness rule created by the migration (not
  by Hibernate) treats an empty focal as one value. Reason: SQLite treats
  NULLs as distinct in a unique index (review 4).
- **Two lenses of one model on the Unknown mount** (decision UA,
  replaces UC): the application area is part of the lens key, so the
  lenses of one model that land on the Unknown mount stay apart, one
  per application area; nothing is merged. Concerned: 2614
  "Fernbildlinse f/5" (CINE + CAMERA), 5476 "Kynor 1 : 3,5" (CINE +
  ENLARGER), 7438 "Wray Supar 1 : 3,5" (ENLARGER + PROJECTION). Of the
  666 Unknown-mount lenses no two share model and area (dev and
  snapshot). *Replaced by UA:* decision UC (rounds 72–75) had merged
  these lenses into one, to be split by the export later; the review
  of round 79 found that a merged lens keeps only one of its two
  application areas.
- **Small changes are dated notes on the lens** (decision VA):
  `CameraLensNote` with kind COATING, FINISH or EDITION, from / to,
  text. Example (data review): the Leica Noctilux-M 50 mm f/0.95 ASPH.
  special editions are notes of kind EDITION, not new lenses.
- **Focal kind on the lens** (decision FK): UNIFOCAL, VARIOFOCAL, RANGE,
  UNKNOWN. An unsplit series lens is RANGE, so it is never shown as a
  zoom; after the split by the export each lens is UNIFOCAL.
- **Series models** ("Dogmar f/4.5", stored as 80–420 mm): in the end
  one model with one lens per focal length. The split needs the list
  from the export (decision DP) and comes later.

### L18.6 Mounts, generations, adapters, formats

- **Mount kinds** (decisions PM, MK): BAYONET, THREAD, BARREL, SHUTTER,
  ATTACHMENT, FIXED, UNKNOWN, ADAPTER_SYSTEM. The mount kind only says
  how a lens is attached. `OTHER`, `ENLARGER` and `CINE` disappear as
  mount kinds; the use goes to the lens's application area (MK, AA).
- **Former Enlarger and Cine mounts** (decision EC): "M39 enlarger"
  stays a mount, kind THREAD. The lenses on "Enlarger" (55) and "Cine
  (small gauge)" (34) go to the Unknown mount with application area
  ENLARGER or CINE until the export gives the real mount; the two old
  mounts are deleted.
- **Enlarger lenses on other mounts** (decision EA): the application
  area is ENLARGER also when the model's lens type is ENLARGER, and for
  every lens on "M39 enlarger" (67); this rule only touches lenses that
  are still CAMERA (review 10). The mount alone cannot tell camera
  from enlarger: lens 3433 "EL-Nikkor 50 mm f/2.8 N" sits on the Leica
  screw mount (LTM). The lenses on Cine and Projection keep CINE and
  PROJECTION; one lens of lens type ENLARGER on Projection stays
  PROJECTION.
- **Former mount "Projection/lantern"** (decision PJ): treated like
  Enlarger and Cine: its 4 lenses go to the Unknown mount with
  application area PROJECTION, the mount is deleted.
- **Certainty after a move to the Unknown mount** (decisions UM, IU):
  all 666 lenses on the Unknown mount get mount certainty UNKNOWN, the
  51 that are already on "Interchangeable (general)" included (IU);
  what was known stays in the application area. A1a can only leave the
  value empty, because UNKNOWN exists from A2a on; A2a maps empty to
  UNKNOWN (review 8). Two lenses of one model that land
  there stay apart by their application area (decision UA, L18.5;
  replaces the merge of UC).
- **Barrel and Shutter stay real mount kinds** (decision PM). A barrel
  version and a shutter version are two lenses. The lens on Shutter has
  shutter options (L18.8).
- **Attachment** becomes kind ATTACHMENT (decision PM). Canon EX is
  ATTACHMENT (decision MK). The front-element mounts of Contaflex-type
  cameras are ATTACHMENT mounts (decision FG).
- **Interchangeable (general)** is renamed **Unknown mount**, kind
  UNKNOWN; its lenses move to their real mount where it is found
  (decision PM). Lenses without a mount go to the Unknown mount too
  (decision MK). Its source key becomes `mount:unknown`, set once in
  A1a (decision XU).
- **Former OTHER mounts:** Visoflex, Mamiya C and Ricoh GXR each get
  their own mount of the right kind (decision MK); review 6 found they
  already have their own mount rows, so only the kind changes. The
  photography Claude sets the kind of Visoflex, Mamiya C and Ricoh GXR
  in the mounts file of the export (decision SM, L18.18). Until then
  Visoflex, Ricoh GXR and Mamiya C (75, 8 lenses, decision MCK) stay
  **without a kind**: the new CHECK on the mount kind allows NULL
  (decision IK, phase A1a). After B2 the kind is **NOT NULL**
  (decision MKN, round 108): B2's script first asserts that no mount
  is left without a kind and stops otherwise. Projection lenses get the application area
  PROJECTION (decisions MK, PJ).
- **X-Mount is deleted** (decision XM): mount 3 "X-Mount" was made by
  hand; it has no source key, no lenses and no cameras. A1a deletes it
  and its two mount–producer rows (6 → Fujifilm, 9 → the test producer
  "testCP001"). The tests that use X-Mount as a fixture move to Pentax
  in phase P1, before A1a (decision XT, L18.19). The source has two
  Fuji X mounts, `fujica-x` (Fujica X)
  and `fujifilm-x` (Fujifilm X, flange 17.7); they come with the export
  (B2), together with the Fuji lenses (L5.6).
- **Thread** stays a mount, with an optional thread size (decision SH;
  this part is not replaced).
- **Generations** (decision VA): a list per mount (e.g. Nikon F: Pre-AI,
  AI, AI-S), always with one "unknown" (decision KN).
- **Adapter systems** (decision LM): a lens keeps its mount = the
  adapter system (e.g. T2). An adapter table links adapter system and
  camera mount with years.
- **Default image format** per mount (decision OD).
- **Mount producer** (decision SF): the mount's producer is a producer
  role link, like the other producers (today `CameraProducer`, L3).

### L18.7 Fixed lenses and cameras

Decision FG (round 66) refines PM and replaces FX. The camera side
beyond this (which lens fits which body: a mount link with the accepted
generations, image format, dated years, a generic built-in lens as
factory alternative) and the question which cameras come into photracs
are a later topic of its own (decisions CS, CM); the built-in lenses
(track B11, L18.19) wait for it. Until then the camera part of the
picture in L18.2 stays as it is.

- **One shared mount Fixed (built in)**, kind FIXED. There is no mount
  row per camera and no `CameraLensFitting`. Nothing is hidden in the
  mount drop-down: Fixed (built in) and the Unknown mount are offered
  like every other mount (decision UP, round 86; replaces the "FIXED
  hidden in the pickers" part of PM, no framework change).
- **The camera points to its built-in lens(es)**: normal `CameraLens`
  rows on the shared Fixed mount, linked by `CameraBuiltInLens` (camera
  → built-in lens, with factory option yes/no, decision NM). A factory
  alternative is linked the same way and marked as option.
- **Generic lenses:** a camera with only a generic lens (e.g. a
  "Meniskus") stores lens type, focal and aperture itself; no
  `CameraLens` is created.
- **Contaflex-type cameras:** the built-in lens via the camera link,
  the interchangeable front elements as lenses on their ATTACHMENT
  mount.
- **Kit lens** (decision PM): the camera has an optional link "usually
  sold with" to a `CameraLens`; a `CameraLens` has a tick "often sold
  as kit lens".

### L18.8 Shutters

- **Normalised** (decision SH): `CameraLensShutterProducer` (a company
  role, like the camera and lens producer roles, decision WM) →
  `CameraLensShutter` (Compur, Copal …) → `CameraLensShutterSize`
  (size, cell thread).
- **Shutter options** on a lens on the mount Shutter
  (`CameraLensShutterOption`: shutter size, years, certainty).
- **No "without shutter" option** (decision CX: PM over SH). A barrel
  lens is its own lens on the mount Barrel.
- **Unknown shutter** (decision US): one shared shutter row "unknown"
  with one size "unknown"; a lens that has a shutter we do not know gets
  one option row pointing to it. No option row means no shutter
  information at all.
- **Producer of the unknown shutter** (decision USP, round 106): a
  shutter always belongs to a shutter producer, so phase A4a creates a
  company "unknown" (`PhotoEquipmentCompany` with one company name)
  with the shutter-producer role. It owns the shutter "unknown" with the
  size "unknown" (unknown values are real rows, KN). The producer stays
  required on `CameraLensShutter`. photracs then has 326 companies (325
  today in dev and snapshot, re-checked 2026-12-17; R0 keeps company
  324).
- **Option rows for the unknown shutter** (decision SR, confirms US):
  every lens on the mount Shutter without a named shutter gets one
  option row pointing to the shared unknown shutter. No shutter is
  named today, so phase A4a writes **625** rows (one per lens on the
  mount Shutter, L18.18); "about 400" holds only after the export's
  shutters (B4). The 625 rows get certainty UNKNOWN and empty years
  (USP). *Corrected by B4* (SHO, L18.33): the export names a shutter for
  only 99 of the 826 Shutter lenses; 731 options stay on the unknown
  size.

### L18.9 Makers, brands, companies

- **One rule for producer, brand and builder** (decision PB):
  - **producer** = the company whose name is on the lens;
  - **builder** only when someone else made it (Voigtländer is the
    producer, Cosina the builder);
  - **brand** only for pure labels, not for a company of its own;
  - name periods of the form "brand at …" in the source (e.g.
    Voigtländer "Marke bei Rollei und anderen" 1972–1999, "Marke bei
    Cosina" 1999–) map to brand ownership (decision MB, L18.18).
- **Who made a lens: one clear set** (decision WM, read with PB):
  - the **lens producer role** stays (same role pattern as cameras and
    shutters);
  - a **Brand** is added and filled only for pure labels (decision PB);
    the model points to it as "sold under", the brand has owners and
    licensees over time (`BrandOwnership`, kind OWNER / LICENCE,
    decision MB);
  - the **builder** per lens model (`CameraLensModelBuilder`): company
    or text, years, certainty (decisions MB, WM), only when it differs
    from the producer (decision PB);
  - **licence** only as brand licence (BrandOwnership) and design
    licence (model relation, L18.11); company relations have no licence
    kind.
- **Company relations** (decisions MB, RK): `CompanyRelation` with kind,
  years and certainty; since B6b (RDR, L18.33) with its direction: the
  company acts on the other company when `directed` is set (TAKEOVER,
  SPIN_OFF, CONTRACT, DISTRIBUTION), MERGER and PARTNER have none. Kinds: TAKEOVER, MERGER, RENAME, CONTRACT,
  DISTRIBUTION, plus SPIN_OFF and PARTNER (new in RK). Mapping of the
  source kinds: L18.18.
- Decision MB also asked for "maker vs trade brand" to be computed (a
  20 % rule); WM does not repeat it. It needs the parked computed field
  (L18.21).

### L18.10 Constructions and patents

- **Construction apart from the model** (decision LS):
  `CameraLensConstruction`, shared by many models. It holds element and
  group counts, construction type with certainty, features, designer,
  patents, and the lens setup: surfaces (radius, thickness, glass nd/vd,
  semi-diameter, stop, mirror, conic), aspheric coefficients, zoom
  positions and gaps. No calculation results.
- **The shared construction is the truth for "same glass"** (decision
  SG). Model to construction is a link table
  (`CameraLensModelConstruction`, kind OWN_DESIGN / TYPE_EXAMPLE,
  certainty).
- **Patent** is its own entity (decisions SG, MP): number, country,
  assignee, inventor, filed and granted dates, PDF link. A construction
  can have several patents (decision MD): the link table
  `CameraLensConstructionPatent` (decisions MP, NM) holds construction,
  patent and the example number in the patent (such as "Fig. 9").
  Example: the Cooke triplet with GB 22607/1893 and US 540,122.
  The patent key and number rules are in L18.18 (decision XF, P5).
  A patent is not a source of kind PATENT: a source claim can point to
  the `Patent` (decision SK, L18.13).
- **Designer** as person or company (decision MD; details come as a
  question).
- **Construction type** (decision CT): one self-referencing tree table
  (no parent = main type, any depth), master data with list and form.
- **Features** (decision CT): symmetric, air-spaced/dialytic, cemented,
  convertible set, soft focus, aspherical, ED, internal focusing, with
  the codes `SYMMETRIC`, `AIR_SPACED`, `CEMENTED`, `CONVERTIBLE_SET`,
  `SOFT_FOCUS`, `ASPHERICAL`, `ED`, `INTERNAL_FOCUSING` (decision VL);
  many-to-many with the construction (the join entity
  `CameraLensConstructionFeature`, as the code has no `@ManyToMany`).
- **Bare constructions** (decision EG): the migration creates a
  construction with only element and group counts for every model that
  has counts and no construction.
- **Link certainty from the source** (decision PC): table in L18.18;
  refuted links become a note on the model with their source.

### L18.11 Names, lines and model relations

- **Name list per model** (decision ND): `CameraLensModelName`, kind
  ENGRAVED / CATALOGUE / REGIONAL / CODE / FORMER, with years. The order
  codes of a version are a list on the version: names of kind CODE that
  point to their version (decisions VK, VT).
- **Lens line** (decisions LM, SF, ML): a product line of one producer
  (name, producer, years, note) with stored membership of lens models.
  Line kinds SERIES and SYSTEM (decision ML). A group (such as "F
  Autofokus") is a line of kind GROUP, the parent of its lines (decision
  ML). Construction-type lines of the source ("bauart") become the
  construction type (decision CT) of their models, not lines (decision
  ML). Review 3 found three kinds of "line" in the source (series 219,
  bauart 212, system 143; L18.18 says series 218, see L18.20).
- **Source lines of kind `system`** (decision XF, P3): the photography
  Claude sorts each of the 143 into exactly one of: a mount, a mount
  generation, or a line of kind SYSTEM. When it is unclear, it becomes a
  line with a note. The export lists each with the target it chose
  (the 25 of the pilot makers first, all 143 with the full run).
- **Line rule kinds are not data** (decision LKD, round 108; drops
  LK). In knowhowAi `lines/*.yaml` the kinds tele (20), enlarger (11),
  special (7), converter (6), wide (1) and macro (1) appear only under
  `rules:` (46 rules, e.g. `cooke.yaml:17 {line: Tele, kind: tele}`);
  the `lines:` entries have only the kinds series, system and bauart.
  Such a rule *selects* lenses whose kind already is tele
  (`lens_lines.py:102`), and photracs' model lens type equals the
  source kind on all 7,789 models (checked on both DBs, 2026-12-17).
  So a rule kind can never give or change a lens type. LK and its
  request row are dropped; B10 imports only lines (review 11 F2).
  *Superseded:* LK's "their members get the matching lens type where
  they have none" (review 9 had already found it never applies).
- **Model to model relation** (decisions SG, WM, MV):
  `CameraLensModelRelation`, kind LICENSED / UNLICENSED_COPY / BRAND_ONLY
  / TAKEN_OVER / UNCLEAR / SUCCESSOR, with certainty. Only for rebadge,
  licence, copy or succession, or when no construction is known
  (otherwise the shared construction says "same glass"). SUCCESSOR
  (decision MV, round 106) links a model to the earlier model with the
  same name and producer that it follows with a new optical design
  (L18.5).
- **Direction and partner** (review 9): "from" is the copy, the
  licensee, the rebadge or the successor; "to" is the original. The
  source often names only the partner's maker (B7: `copy_kind` 125,
  `design_from` 121), so the "to" side is a model **or** only a
  company (`toCompany`); one of the two is required.
- **Small rules** (decision SF):
  - The app shows the model's name. Other names (catalogue, engraved,
    codes) are in the name list; edition words ("Gold FM") are the
    lens's name addition.
  - A collection item has exactly one of lens / camera / model set,
    never none and never two.
  - Serial number ranges belong to a company, optionally narrowed to a
    model or a line (decision SN replaces this rule of SF; L18.15).
  - "Producer" stays the word for roles everywhere; the mount's producer
    is such a role link too (L18.6).
  - A lens line is not a mount system, not a coupling generation (AI,
    AI-S are mount generations) and not a construction type.

### L18.12 Dating and certainty

- **One certainty list for the app** (decision DC): `Certainty` with
  SURE, PROBABLE, GUESSED, UNKNOWN. It replaces `MountCertainty`
  (decision MC) and the source's other scales.
- **Every `Certainty` field is required** (review 9, as ND2 for the
  lens): NOT NULL with default UNKNOWN, on every entity that has one
  (model dating, lens, company relation, model builder, model
  relation, model construction, shutter option, collection item, and
  the others of L18.2). Free texts such as the model `summary` and
  `description` have no certainty.
- **Years as ranges** (decisions DC, ND): "from" as earliest / latest
  plus circa; "to" as earliest / latest plus ongoing; a dating reason;
  on the model and on the lens. The version has its own years (VK, VF),
  the lens the years on its mount (VF). The fields are the same on all
  three levels (decision MDT, table below). **Rule between the three
  levels** (decision YL): version and lens years are the facts; the
  model years are the span of its versions (later a computed field,
  L18.21). In phase A3a-1 each model gets one version whose dating
  fields stay empty; the model dating stays the one to edit (decision
  VY). When the export brings real versions with years (B3), the model
  years become their span. Lens years stay empty until the export, and
  the lens dating fields themselves come in phase B1 (decision IB); B1
  replaces the lens's existing, always empty `from_year` / `to_year`
  columns by them (review 9).
  The source's `year_min` / `year_max` map to from earliest / from
  latest (IB, to be confirmed in the export request R1). The built year of a collection item is a
  range in the same way (decision BY, L18.15).
- **Dating fields** (decision MDT, round 106): the same eight fields on
  the model (phase A2b), the version (A3a-1) and the lens (B1):

  | Field | Column | Type | Null | Default | Meaning |
  |---|---|---|---|---|---|
  | `fromEarliest` | `from_earliest` | integer (year) | yes | – | earliest year of first appearance |
  | `fromLatest` | `from_latest` | integer (year) | yes | – | latest year of first appearance |
  | `fromCirca` | `from_circa` | boolean | no | false | the from years are approximate |
  | `toEarliest` | `to_earliest` | integer (year) | yes | – | earliest end year |
  | `toLatest` | `to_latest` | integer (year) | yes | – | latest end year |
  | `toOngoing` | `to_ongoing` | boolean | no | false | still made or sold |
  | `datingCertainty` | `dating_certainty` | `Certainty` | no | UNKNOWN | how sure the dating is (L18.12 meaning) |
  | `datingReason` | `dating_reason` | text, up to 255 characters | yes | – | why these years (free text) |

  Rules on save: fromEarliest ≤ fromLatest; toEarliest ≤ toLatest;
  fromEarliest ≤ toLatest; toOngoing = true needs empty to years. An
  exact year is earliest = latest. Example, model 2361 "Elmarit-R 35 mm
  f/2,8" (year 1964, year_to 1996, not doubtful in both DBs): 1964 /
  1964 / false / 1996 / 1996 / false / SURE / empty reason. A model
  without `year_to` gets empty to years and toOngoing false.
- **`doubtful` is removed** after the migration (decisions DC, DF),
  together with the model's old `year` and `year_to`, in phase A2d
  (decision IB). Mapping tables: L18.18.
- **The 1,691 year ranges** are imported now, in track A (phase A2b),
  with dating certainty GUESSED; the export later adds circa, reason and
  a better certainty (decision YI, replaces YR; L18.18).
- **What the certainty levels mean** (decision VL, as in the export
  brief A5), the same everywhere (records, fields, links):

  | Certainty | When |
  |---|---|
  | SURE | a primary source (maker catalogue, maker website, patent, price list of the time), or two independent secondary sources, or the source catalogue marks the entry as confirmed (UM2) |
  | PROBABLE | one good secondary source (Wikipedia, camera-wiki, thelensdb, a collector site), or a primary source that does not quite fit (another version, another market) |
  | GUESSED | an inference (from neighbouring models, serial prefixes, name tokens) |
  | UNKNOWN | the thing exists, but nothing is known about the value |
- **Migrated certainties** (decision UM2): "not doubtful" in the
  source catalogue becomes SURE without an extra field (mapping in
  L18.18); the last clause of SURE above covers it.
- **Sources remain the evidence** (decision DC, L18.13).

### L18.13 Sources and evidence

- **Sources as master data** (decision ND): `Source` (title, author,
  link, kind).
- **Source kinds** (decision SK): BOOK, ALMANAC, CATALOGUE, DEALER,
  EXHIBITION, WEBSITE, DATABASE, OWN_OBSERVATION. There is no kind
  PATENT: a source claim can point to a `Patent` (L18.10) instead.
- **Every source field is a link to `Source`** (decision SK): e.g. the
  source of a used-market price (L18.16), of an item's built year
  (L18.15) and of a serial reference point (L18.15).
- **Source claims** (decision ND): `SourceClaim` points to any record,
  optionally a field, with page and note. A generic record link is the
  preferred way; it is a parked framework concept (L18.21).
- **`Source` comes before the claims** (review 9): the `Source` entity
  itself (without claims) is built in B0, so that the source links of
  B5 (market prices) and later phases can be filled; only
  `SourceClaim` waits for B12. A web source is one `Source` per URL,
  key `url:<URL>` (KS): each of the market price entries keeps its own
  thelensdb page.

### L18.14 Lens facts

Decision LF (all now), placed by VF (round 69, replaces LF's "on the
lens"), with VK and MD:

- **On the version** (decision VF): years, filters (a list, decision
  VT), lens hood, weight, dimensions, minimum focus, maximum
  magnification, aperture blades and rounded blades, order codes (names
  of kind CODE, decision VT), price when new (L18.16); the smallest
  aperture `smallestAperture` next to the blades, and an optional
  aperture scale `apertureScale`: F_NUMBER, RELATIVE_EXPOSURE or another
  old scale (decision AN; review 5 example: the Goerz Dagor ring with
  relative exposure numbers 3 6 12 24 48 96 192).
- **On the lens** (decision VF): mount, generation, the years on that
  mount, aperture mechanism, focus drive, stabiliser; with KF and AN
  also focal and the largest apertures `largestApertureWide` /
  `largestApertureTele` (e.g. "1 Nikkor 11–27.5 mm f/3.5–5.6": 3.5 and
  5.6).
- Plain numbers as fields grouped in the form; own tables for what
  repeats (form N1): filter system, lens hood (code, e.g. HN-1), focus
  drive, prices (L18.16).
- On the model: converter factor.
- **Built-in lens hood** (decisions XF, P4, and VNO): text in the
  version's `note`, not a hood code. The source mentions it 4 times.
- **Model-wide values from the source** (decision UF, round 88): the
  source sometimes gives one value for the whole model, with no version
  named. It fills the version only when the model has one version; with
  several versions it is not placed on any of them but stays in the
  import review list (L18.18). The Elmarit-R 35 mm f/2.8 is **not** such
  a case (fourth data-readiness review): the page's 310 g,
  0.3 m and 6 blades come from thelensdb [I], so they belong to version
  1; version 3 has 305 g and 1:6 (0.17). thelensdb [I] also gives 7/5
  elements and groups against 7/6 on the page, a real conflict.
- Smallest aperture (decision MD; review 3 example: f/16, f/22): on the
  version (decision AN, above).

### L18.15 Collection items

- **Collection item** (decision IT): one physical piece (a lens, a
  camera or only a model), status OWNED / WISHED / SOLD, serial number,
  engraving, wish reason. The wear field is called `condition`
  (decision CI).
- **Inventory as it really is** (decision CI):
  - an inventory row with a count n becomes n items (e.g. "Mamiya
    M645" count 3), with the source keys `item:<inventory page
    path>#1` … `#n` (decision XI); photracs gets no page field, the path
    lives only in the source key;
  - optional link to the piece's own shutter (`CameraLensShutterSize`,
    L18.8);
  - free text "fitted with" (`fittedWith`) until the "fitted on" links
    of decision MA come (e.g. a camera with a non-original lens);
  - no `usedOn` for now: the inventory's usage values A / D / DAdapted
    stay in the inventory file.
- **Built year** (decision BY): a range (earliest / latest) with
  certainty and source (a link to `Source`, decision SK), like decision
  DC. The source can be "serial number" (decision SN).
- **Serial number ranges** (decisions IT, SN): a serial table
  (`SerialNumberRange`) belongs to a company (required), optionally
  narrowed to a model or a line. It holds reference points
  (`SerialNumberReferencePoint`: serial, year, source) and a method
  TABLE or LINEAR (interpolation between the points). Example (review
  5): Goerz reference points 30,000 = 1896 and 100,000 = 1900, linear.
  This replaces the per-model-or-line rule of SF (L18.11).
- **Accessories** in the collection: later, with "fitted on" links
  between items (decision MA, replaces "now" of MD). Review 3 example: a
  loose Copal 3 shutter among the 19 accessories of the user's
  inventory.
- **Value of an own piece:** `ItemPrice` on the collection item
  (decisions IT, MU), **later, in its own topic** (decision IP, round
  108): the values are in the private inventory folder, and the
  snapshot DB is versioned in git. Owner/login later, as a separate table pointing to
  the item (decision IT).

### L18.16 Prices

- **Price when new** as a list on the version (`CameraLensPrice`,
  decision VF; LF had it on the lens; LF wins over LT per CX). Fields
  (review 9): amount, currency, year, market (country), source (a link
  to `Source`).
- **Used-market prices** (decisions MD, MU): `CameraLensMarketPrice` on
  the model: low, high, currency, date, source, optional version text.
  The source has 3,877 used-market price ranges from thelensdb, keyed by
  model (data review). The source of each entry is its own thelensdb
  page, one `Source` per URL (L18.13).
- **Prices are read directly** (decision XF, P6): phase B5 reads
  knowhowAi `_tools/maps/lens-prices/*.yaml` itself; there is no export
  file for prices. All 3,877 entries come from thelensdb and have the
  same fields (date, name, url, used_usd, variant) and one price
  format. 110 entries whose model is not in photracs are listed and
  skipped. The 278 entries with `variant: true` keep their name text as
  a note (the price's optional `versionText`).
- Value of the user's own pieces: `ItemPrice` on the collection item
  (decisions IT, MU; L18.15), later in its own topic (decision IP,
  round 108).

### L18.17 Scope: decided now, details later, still later

- **Decided "all now", details as single questions** (decision MD C):
  line kind and group, several patents with filed / granted, designer as
  person or company, smallest aperture, milestone reason, used-market
  prices, collection accessories. Settled in round 69: line kind and
  group (ML, L18.11), patents (MP, L18.10), used-market prices (MU,
  L18.16), accessories moved to later (MA, L18.15). *Superseded
  (review 11):* "still to come as a question: designer as person or
  company, milestone reason"; the export request asks for both (the
  construction's `designer` as a person or a company, the model's
  `milestone_reason`). The smallest aperture is settled by AN (L18.14).
- **Model texts now, in English** (decisions DS, DS2): the model's
  `summary` and `description` come with the export, in English (L18.4).
  This replaces the "German/English texts" part of LT for these two
  fields. Texts in more than one language stay later.
- **Still later** (decision LT, the parts not replaced by CX, DS and
  DS2): images (first), adaptation chains, computed optics results,
  texts in more than one language; plus collection accessories with
  "fitted on" links (decision MA). Each is its own topic when the core
  model stands.

### L18.18 Data sources and migration

Counts from the rubber-duck reviews 3 and 4 and the data review of
2026-12-16 (dev DB unless marked; the snapshot has one row less where
the dev test rows of decision DD sit).

**Where the data comes from.** The lens data in photracs is not an
independent source: it is a lossy copy of the photography Claude's lens
catalogue (knowhowAi), imported on 2026-12-14 by V0009 from a snapshot
of 12.12. The losses: 210 newer lenses (178 Fuji held back by L5.6, 32
added since), the 1,691 year ranges, the source notes of 2,316 models
(2,404 in the source; they come with the export, LN), 7 duplicate ids
in the source. Real conflicts are inside knowhowAi (lens YAML against
thelensdb, pages, inventory) and between photracs' own `camera` table
and the knowhowAi camera catalogue (78 of 439 matched cameras differ in
the year, e.g. Mamiya 645E 1994 against 2000). Those are checked, not
overwritten ("check, don't sync").

| Source | What it holds | Size |
|---|---|---|
| photracs lens tables | copy of the catalogue (V0009) | 7,790 models, 11,312 lenses, 129 mounts, 325 companies, 581 company names, 322 lens producers |
| photracs `camera` | the user's own older list | 503 cameras (500 with a year, 2 with a mount) |
| knowhowAi lens YAML | master catalogue, one record per model, German free text mixed with fields | 323 makers, 8,006 records |
| knowhowAi patents DB | patents, designs, surfaces, aspherics, zoom data, model–design links | 1,637 patents, 1,755 designs, 37,105 surfaces, 11,561 aspheric coefficients, 2,906 zoom positions, 11,541 zoom gaps |
| knowhowAi catalogue pages | one page per lens, a fact list (blades, min focus, filter, weight …) | 8,169 pages |
| thelensdb scrape | specs with a match file | 8,759 records, 4,376 matched safely |
| knowhowAi camera YAML | cameras with `fixed_lens` | 2,597 makers, 30,741 cameras, 9,589 fixed-lens entries |
| knowhowAi maker YAML (gantt) | name segments, relations, trade-brand flag | 2,781 makers, 3,303 segments, 486 relations |
| knowhowAi lines | lens lines with assignment rules | 104 makers, 573 lines (series 218, system 143, bauart 212); plus 46 assignment rules with kind tele 20, enlarger 11, special 7, converter 6, wide 1, macro 1, which only filter by the lens type a member already has: not lines, not data (LKD) |
| knowhowAi inventory | the user's pieces and prices | 156 items (72 lenses, 65 cameras, 19 accessories) |
| knowhowAi lens prices | used-market ranges from thelensdb | 3,877 lenses |

**How the data gets in** (decision DP): a structured English export
(YAML) from the photography Claude, one row per model + mount +
generation (now also + version), with years, specs, shutter options,
certainty and source. photracs imports it by source key in numbered
migrations into both databases, each area once (decision UR, below).
The pilot export came on 2026-12-17, the full export on 2026-12-18
(L18.19 B0, B1). The
export brief (parley topic lens-model-update, section Data readiness 2)
proposes what to ask for, in this order (rules: our value lists, not German words; every
fact row with `certainty` and `sources`; missing = absent key, never
guessed; the existing source keys as ids):

1. `lens_model_dating.yaml` (the dating fields of MDT) and
   `lens_model.yaml` (the rest): year and year-to as ranges with
   reason, certainty, names, builder, brand, model relations (with
   SUCCESSOR, MV), format, image circle, converter factor, and the
   English `summary` and `description` (DS, DS2, L18.4); the merge of
   models that are really versions (MV, L18.5); the source `note` of
   2,316 models (decision LN, round 108): each part goes into its field
   (`dating_reason`, `dating_certainty`, `sources`, relations such as
   SUCCESSOR, version facts), the rest becomes the English model
   `note`, pure editorial history ("Einzelmodell aus dem früheren
   Sammeleintrag …"; 289 notes mention "Einzelmodell") is dropped;
   example `apo-summicron-r-90mm-f2-2002`: "ersetzt das Summicron-R
   90 mm f/2 (1969); Jahr 2002 nach en/de Wikipedia" is a SUCCESSOR
   relation plus a dating reason;
2. `lens.yaml`, one row per model × mount × generation (and version):
   focal, aperture, years as ranges, name addition, the lens facts of
   L18.14, filter systems and order codes as lists (VT), smallest
   aperture and aperture scale (AN), hood code, price when new, notes,
   shutter options; replaces the free-text `variants`. Since VF most facts, the
   filter, the hood and the price when new belong to the version, which
   gets the version key of decision KS (Keys, below); the version has
   an English `name` (VN, DS2) and a plain `note` (VNO);
3. `mounts.yaml` (kind, flange, thread size, years, default format,
   generations with years; also the kinds of Visoflex, Mamiya C and
   Ricoh GXR, decision SM; `fujica-x` and `fujifilm-x` with their kinds,
   decision XM) and `adapters.yaml` (only if the source has adapter
   data; it has no adapter table today); `image_formats.yaml` comes
   with `mounts.yaml`, which names `format:<slug>` as default format
   (review 11 F6);
4. `companies.yaml` (relations with our kinds, years, certainty) and
   `brands.yaml` (the 36 trade brands with ownerships; "brand at …"
   name periods as brand ownerships, PB); producer, brand and builder
   by the rule of PB (L18.9);
5. `constructions.yaml` (one per real design, shared ones merged), model
   links with kind and certainty, `construction_types.yaml` (also after
   1900), `patents.yaml` with filed and granted dates, construction–patent
   links with example number (MP, NM);
6. `shutters.yaml` (producer → shutter → sizes);
7. `fixed_lenses.yaml` per fixed-lens camera, plus camera mounts and kit
   lenses; waits for the cameras topic (CS, CM);
8. `lines.yaml` (lines of kind SERIES / SYSTEM / GROUP with the parent
   group, stored members and years, ML); the rule kinds tele, wide,
   macro, enlarger, converter and special are rule filters, not lines,
   and give nothing (LKD); the 143 `system` lines sorted into
   mount, mount generation or SYSTEM line (XF, P3, L18.11);
9. `sources.yaml` (one row per distinct source with the kinds of SK,
   claims per record, a claim may point to a patent);
10. collection: inventory and wishlist with catalogue ids, serial,
    engraving, status, condition; a row with count n as n items, own
    shutter, "fitted with" text (CI); serial tables per company with
    reference points and method (SN).

Used-market prices are not exported: phase B5 reads
`lens-prices/*.yaml` directly (decision XF, P6, L18.16). **Every
import prints "in = stored + listed as skipped"** (decision XF), so no
row is lost without a trace.

The brief's own file list and order are in "Keys and file order"
below (decision KS); the list above is the content view.

**One import per area** (decision UR, round 88; replaces the earlier
idea of repeated merges with a review list of conflicts):

- Each area (one export file, or one file part in the file order below)
  is imported **once**. Afterwards photracs is the master for that
  area and everything is editable in photracs; nothing is read-only
  because it was imported.
- A later update from knowhowAi is not a routine re-run: it is a new,
  deliberate decision (what to take over, how to treat what was edited
  in photracs since).
- Every export file is kept as a snapshot in git next to the importer
  (the importer, phase B0, former R7, L18.19), so the import can be traced and
  repeated on a fresh database copy.
- The **review list** stays, for the one import itself: rows that match
  nothing by source key, conflicts with photracs' own data ("check,
  don't sync", e.g. the camera years), and model-wide values that cannot
  be placed on one version (decision UF, L18.14).
- The **source keys** stay: they match the export rows on the one
  import and keep every row traceable to its source afterwards.

**Keys and file order** (decision KS, as in the export brief A3 and
A9). The keys photracs already stores stay unchanged:

| Thing | Column | Format | Example |
|---|---|---|---|
| Company / maker | `photo_equipment_company.source_key` | `maker:<maker id>` | `maker:leitz` |
| Mount | `camera_lens_mount.source_key` | `mount:<id>`; the Unknown mount (53) gets `mount:unknown` once in A1a (XU) | `mount:leica-r`, `mount:shutter` |
| Lens model | `camera_lens_model.source_key` | `lens:<catalogue id>` | `lens:elmarit-r-35mm-f2-8-1964` |
| Lens (today model × mount) | `camera_lens.source_key` | `lens:<catalogue id>@<mount id>`, `@none` without a mount; A1a does not change these keys (XP), so `…@interchangeable`, `@none`, `@cine`, `@enlarger` and `@projection` stay and are used only in `replaces:` | `lens:zoom-nikkor-28-45mm-f4.5-1975@nikon-f` |

New keys:

| Thing | Format | Example |
|---|---|---|
| Version | `<model key>/v<n>`, n = 1, 2, 3 in time order, never renumbered; a version found later gets the next free number; one version = `/v1`; a model merged into another (MV) becomes `<surviving model key>/v<n>` with `replaces: <its old model key>` | `lens:elmarit-r-35mm-f2-8-1964/v3`, `lens:summilux-r-50mm-f1-4-1969/v2` replaces `lens:summilux-r-50mm-f1-4-1978` (example of the form; the export decides) |
| Lens (new) | `<version key>@<mount id>#<slug of the generation key>`, plus `~<focal>` only when a series is split, plus `+cine`, `+enlarger` or `+projection` only when the application area is not CAMERA (decision XP); the old lens key is kept as "replaces" (to match on the one import and for traceability, UR) | `lens:elmarit-r-35mm-f2-8-1964/v3@leica-r#3-cam`, `lens:el-nikkor-150mm-f5.6-1972/v1@unknown#unknown+enlarger` |
| Mount generation | `<mount id>#<slug>`; every mount has `#unknown` | `nikon-f#ai-s`, `leica-r#unknown` |
| Construction | `construction:<design id>`; `construction:bare:<catalogue id>` for counts only | `construction:fr1471493_example01p` |
| Patent | `patent:<country><number>`, number without leading zeros; the kind code is a separate field (XF, P5, below) | `patent:DE74437` |
| Construction type | `ctype:<slug>` | `ctype:cooke-triplet` |
| Lens line | `line:<maker id>:<line slug>` | `line:nikon:series-e` |
| Brand | `brand:<maker id>` or `brand:<slug>` | `brand:voigtlaender` |
| Shutter / size | `shutter:<slug>`, `shutter:<slug>:<size>` | `shutter:copal:3` |
| Image format | `format:<slug>` | `format:24x36` |
| Source | `source:<id>`, or `url:<URL>` for web sources | `source:gb-1893-22607` |
| Collection item | `item:<inventory page path>`; a row with count n gives `#1` … `#n` (XI; e.g. "Mamiya M645", count 3) | `item:lenses/nikon-nikkor-28-45mm-f4.5/index.md` |
| Camera | `camera:<camera id>` | `camera:agfa-silette-1953` |

- **`replaces` on lens rows** (fourth data-readiness review): exactly
  one new lens row per old lens key carries `replaces: <old key>`: the
  lens of the earliest version **that continues that old model** on
  that mount, with the earliest generation (review 11 F5: for a merged
  model, MV, that is its own version `/v<n>`, not `/v1`). All other
  lens rows of the model have no `replaces`, and neither have the
  lenses of new models.
- **New models** (fourth data-readiness review): a model photracs does
  not have yet (e.g. the 4 newer Voigtländer lenses on `fujifilm-x` in
  the pilot) comes as a full record (name, producer, kind and dating)
  in `lens_model_dating.yaml`, marked `new: true`; its lenses have no
  `replaces`.
- **Split models** (fourth data-readiness review; two-aperture models
  of VK): the existing key stays on one of the two models; the other
  gets a new `lens:<catalogue id>` key with `split_from: <old key>`.
  Its model record comes in `lens_model_dating.yaml` (review 11 F5, as
  for `new: true`). Its lenses carry `replaces:` only where they
  continue an old lens key.
- **Merged models** (MV; review 11 F4): an extra model that becomes a
  version of another gets no record of its own in
  `lens_model_dating.yaml` / `lens_model.yaml`. Its years become the
  `from` / `to` of its version; its names, constructions and line
  memberships go on the surviving model. B3 moves **all** its children
  (L18.19).
- **Patent numbers** (decision XF, P5): the key is the country plus the
  number without leading zeros (`patent:DE74437`). The kind code is a
  separate field, given only where the source has it: 862 of the 1,166
  real numbers have none, and it is never guessed. The raw number is
  kept. Japanese era numbers (JPS…, JPH…; 11, plus
  `jp2016-045314_ml`) stay as written. The 92 pairs written twice (e.g.
  DE00074437 and DE74437C) are merged. The 471 design-id rows
  (`…_example…p`, e.g. `jp1950-003066_example01p`) hold a Japanese
  publication number (year and serial); the proposed key is
  `patent:JP1950-003066` with an empty kind code. If the photography
  Claude finds the number unreliable, there is no patent record and the
  example number goes into the construction's `note` (question Q7 of
  the request).
- **Camera key** (decision KS): the `camera` table gets a source key,
  filled once by a name match against the knowhowAi cameras (about 439
  of 503 match). Year conflicts (78 of the matched cameras) are checked
  and listed, not overwritten.
- **File order:** one file at a time, mounts first: `mounts.yaml` (with
  generations) together with `image_formats.yaml` (review 11 F6),
  `lens_model_dating.yaml` (dating fields only),
  `lens.yaml`, `lens_model.yaml` (the rest), `companies.yaml` and
  `brands.yaml`,
  `constructions.yaml` / `construction_types.yaml` / `patents.yaml`,
  `shutters.yaml`, `cameras.yaml`, `lines.yaml`,
  `sources.yaml`, `collection.yaml`.
- **Pilot** (decision PL, round 106): five makers first (leitz, nikon,
  voigtlaender, goerz, agfa; 927 source records). The pilot import is a
  **test** on a copy of the database only. The full export contains all
  makers, the pilot makers included, and is imported once (UR).
- **Hand-back:** each file is written into the export folder; the reply
  names its path, the number of records, and the source records left
  out, each with the reason (so "in = stored + skipped", XF, can be
  checked).
- Details not fixed here are settled in this spec as the export phases
  come (decision KS).

**Value lists for the export** (decision VL, as in the export brief
A4): the export uses our values, never the source's German words. Model
names, line names and the name list stay as written in the source;
version names, `summary`, `description`, notes and reasons are English
(DS2).
Certainty SURE / PROBABLE / GUESSED / UNKNOWN with the meaning of
L18.12; lens type the existing list (ZOOM and ENLARGER stay, ZK, EK);
application area CAMERA / ENLARGER / CINE / PROJECTION on the lens
(AA); focal kind UNIFOCAL / VARIOFOCAL / RANGE / UNKNOWN; mount kinds
of L18.6; lens note kinds COATING / FINISH / EDITION; name kinds
ENGRAVED / CATALOGUE / REGIONAL / CODE / FORMER; model relation kinds
LICENSED / UNLICENSED_COPY / BRAND_ONLY / TAKEN_OVER / UNCLEAR /
SUCCESSOR (MV); company
relation kinds as in the mapping below; brand ownership OWNER /
LICENCE; construction link kind OWN_DESIGN / TYPE_EXAMPLE; construction
features `SYMMETRIC`, `AIR_SPACED`, `CEMENTED`, `CONVERTIBLE_SET`,
`SOFT_FOCUS`, `ASPHERICAL`, `ED`, `INTERNAL_FOCUSING` (L18.10); line
kinds SERIES / SYSTEM / GROUP; source kinds BOOK / ALMANAC / CATALOGUE /
DEALER / EXHIBITION / WEBSITE / DATABASE / OWN_OBSERVATION (SK);
aperture scale F_NUMBER / RELATIVE_EXPOSURE / other old scales (AN);
serial method TABLE / LINEAR (SN); collection status OWNED / WISHED /
SOLD. The lists for aperture
mechanism, focus drive and filter system, and the names of the other
old aperture scales, come with the first export sample.

photracs can do itself: copy surfaces, aspherics and zoom data 1:1; map
the value lists below; parse name tokens (ED, IF, ASPH, VR, AF-S) and
the thelensdb numbers.

**Not in any source** (data review): per-lens years (0 of 11,312), image
circle, mount default format and thread size, adapter table, shutter
master data and sizes per lens, lens dimensions (except 263 pages) and
rounded blades (except 96), price when new (except about 220), names of
kind ENGRAVED / REGIONAL / FORMER, certainty of relations, builders and
model dates, patent filed / granted dates (343 of 1,755 designs have a
year), construction
type for modern lenses, serial number ranges, the partner model of
licence/copy relations (the source names only the maker), end-year
ranges.

**Facts of today that the migrations must respect** (review 4):

- Both databases have the ledger at V0021.
- `camera_lens_mount.kind`, `camera_lens.mount_certainty`,
  `camera_lens_model.kind` and `camera_lens_model.focal_kind` have
  column CHECK constraints; no foreign keys are declared. Review 4
  assumed new values need a table rebuild. Review 6 tested on a snapshot
  copy that a column swap is enough (ADD COLUMN with the new CHECK →
  UPDATE → DROP COLUMN → RENAME COLUMN; V0012 already used DROP COLUMN);
  no migration so far has rebuilt a table.
- `spring.jpa.hibernate.ddl-auto=update` creates tables and columns on
  start: every script is PRAGMA-guarded, as V0018 is.
- Stored configuration names fields that move: focal / aperture 67
  objects, `fromYear` 57, `yearTo` 8, `doubtful` 6, `mountCertainty` 4.
  Some are Janino sources that call `getFocalMin()`, `getFocalMax()`,
  `getFocalKind()` on the model (`lensModelFocalFromValid`,
  `lensModelFocalToValid`, `lensModelHasFocalRange`); a moved getter
  breaks only when the form is opened.
- Tests pin counts (`LensDataTest`, `LensListTest`,
  `LensConfigurationTest`, `YearRulesTest`,
  `LockedSelectEvaluationTest`; UI tests `LensModelFocalKindTest`,
  `LensFormsTest`, `YearPickerTest`, `ValidityRulesTest`, review 6);
  phases that add or remove rows update them on purpose.

**Mapping: `doubtful` → dating certainty** (decision DF). Then the flag
is dropped. `doubtful` is set on 5,128 models.

| Today | Dating certainty | Models (review 4) |
|---|---|---|
| doubtful, with a year | PROBABLE | 3,401 |
| doubtful, with a range | GUESSED | 1,691 (ranges imported now, YI) |
| doubtful, no year | UNKNOWN | 36 |
| not doubtful | SURE (UM2: the catalogue marks it as confirmed) | the rest |

**Mapping: mount certainty → certainty** (decision MC). The field
keeps its name `mountCertainty` (IB). Phase A2a runs after A1a, so the
script maps the counts after A1a (after R0, the same in both DBs): A1a
deletes 15 CERTAIN Rollei duplicates and sets the mount certainty of
all 666 lenses on the Unknown mount to empty, among them all 72 UNCLEAR
lenses (they had no mount). UNKNOWN cannot be stored before A2a (the
CHECK and `MountCertainty` have no such value, review 8), so A2a maps
empty → UNKNOWN (IU). Checked with sqlite3 on the dev DB, 2026-12-16,
and again on both DBs on 2026-12-17 (same counts):

| Today | Certainty | Lenses today (dev) | Lenses after R0 and A1a |
|---|---|---|---|
| CERTAIN | SURE | 10,401 | 10,255 |
| PARTLY | PROBABLE | 389 | 375 |
| UNCLEAR | GUESSED | 72 | 0 |
| empty | UNKNOWN | 450 | 666 |

**Year ranges** (decision YI, replaces YR): the 1,691 models whose
source has only `year_min` / `year_max` (never imported) get them now,
in track A (phase A2), with dating certainty GUESSED; they are already
structured in the source, so they do not wait for the export. The
export later adds circa, the dating reason and a better certainty where
it can justify one. The models split cleanly: exact year 6,062, range
only 1,691, nothing 36. (YR had said: the ranges come with the export.)

**Mapping: construction links** (decision PC), source certainty of
`lens_design` links (relation "eigen"; "bauart" links are all
"unbekannt", 209):

| Source | Certainty | Links |
|---|---|---|
| sicher | SURE | 742 |
| wahrscheinlich | PROBABLE | 338 |
| zweifel | GUESSED | 165 |
| unbekannt | UNKNOWN | 116 |
| widerlegt (refuted) | not imported as a link: a note on the model with its source | 56 |

**Bare constructions** (decision EG): element/group counts exist on
4,861 models, a design only on 1,309; every model with counts and no
construction gets a bare construction.

**Mapping: company relation kinds** (decision RK), 43 German kinds in
the maker YAML (counts from the data review):

| Source kind | Target |
|---|---|
| Übernahme (74) | TAKEOVER |
| Fusion (49) | MERGER |
| Zulieferung (67), Lieferant (43), Zulieferer (30), Auftragsfertigung (34) | CONTRACT |
| Vertrieb (20) | DISTRIBUTION |
| Lizenz (36), Handelsmarke (10) | Brand (decision WM), not a relation |
| Ausgründung (13) | SPIN_OFF (new) |
| Partner (57), Kooperation | PARTNER (new) |
| rare kinds (e.g. "Heirat", "Patentstreit") | a note on the company, with a review list |
| name segments "Marke bei …" (brand at …, e.g. Voigtländer at Rollei 1972–1999, at Cosina 1999–) | brand ownership (decisions PB, MB), not a company name |

**Unknown values** (decision KN): an Unknown mount (the renamed
Interchangeable (general)) and one generation "unknown" per mount are
real rows; the 522 lenses without a mount go to the Unknown mount
(decision MK). The uniqueness rule is created by the migration and
treats an empty focal as one value (889 lenses have focal kind
UNKNOWN after R0; 890 on dev before R0).

**Mount moves** (decisions PM, MK, FG, EC, PJ, UA, UM), lenses per mount from reviews 4 and 6 (identical in both databases):

| Mount today | Lenses | Target |
|---|---|---|
| Barrel | 943 | stays, kind BARREL |
| Shutter (leaf shutter) | 625 | stays, kind SHUTTER, shutter options |
| Fixed (built in) | 258 | stays as the one shared Fixed mount (FG); 15 of them are a parser artefact (Rollei SLX/6000, duplicates of lenses on mount 112) |
| Interchangeable (general) | 51 | renamed Unknown mount, kind UNKNOWN, source key `mount:unknown` (XU); its 51 lenses (44 CERTAIN, 7 PARTLY today) get mount certainty UNKNOWN too (IU; empty in A1a, UNKNOWN from A2a); lenses move where the real mount is found |
| (no mount) | 522 | Unknown mount |
| Enlarger | 55 | Unknown mount, lens application area ENLARGER, mount certainty UNKNOWN (UM); mount deleted (EC) |
| Cine (small gauge) | 34 | Unknown mount, lens application area CINE, mount certainty UNKNOWN (UM); mount deleted (EC) |
| M39 enlarger | 14 | stays, kind THREAD (EC); its 14 lenses get application area ENLARGER (EA) |
| Attachment/front element | 25 | kind ATTACHMENT |
| Canon EX, Contaflex front, Retina front | 4, 9, 9 | kind ATTACHMENT |
| Visoflex, Mamiya C (TLR), Ricoh GXR | 11, 8, 5 | own mount of the right kind (they already have own mount rows; only the kind changes, review 6); the kind comes from the export's mounts file (SM); until then without a kind (IK; Mamiya C too, MCK) |
| Projection/lantern | 4 | Unknown mount, lens application area PROJECTION, mount certainty UNKNOWN (UM); mount deleted (PJ) |
| X-Mount | 0 | deleted in A1a with its 2 mount–producer rows (XM); no source key, no lenses, no cameras; the export brings `fujica-x` and `fujifilm-x` (B2) |
| any other mount | – | lenses of lens type ENLARGER get application area ENLARGER (EA): 39 lenses (Leica screw mount 18, Barrel 12, no mount 7, Exakta 2) |

Two lenses of one model that land on the Unknown mount stay two
lenses, kept apart by their application area (decision UA, replaces the
merge of UC): 2614 "Fernbildlinse f/5" (Cine + Interchangeable), 5476
"Kynor 1 : 3,5" (Cine + Enlarger), 7438 "Wray Supar 1 : 3,5" (Enlarger
+ Projection). The Unknown mount then holds 666 lenses. All 666 get
mount certainty UNKNOWN, the 51 already there included (decisions UM,
IU); A1a leaves it empty, A2a writes UNKNOWN.

**Application areas after A1a** (decision EA; checked with sqlite3 on
a simulation of A1a over both DBs, 2026-12-17, same counts; no two
lenses share model, mount and area). Rule in this order: mount 31 →
CINE, 104 → PROJECTION, 41 → ENLARGER; then, only on lenses that are
still CAMERA, ENLARGER where the model's lens type is ENLARGER or the
mount is 67 (review 10); all others CAMERA.

| Area | All lenses | Of them on the Unknown mount |
|---|---|---|
| CAMERA | 11,150 | 566 |
| ENLARGER | 108 (55 from Enlarger, 14 on M39 enlarger, 39 by lens type) | 62 (55 + 7 without a mount) |
| CINE | 34 | 34 |
| PROJECTION | 4 (one of them has lens type ENLARGER) | 4 |
| Total | 11,296 | 666 |

**Dev test rows** (decision DD): the dev DB holds four rows made by the
user after V0021: model 7790 "TestLensModel", lens 11312, lens
producer 322 and camera producer 14 (both on company 324 "testCP001",
years 2026–2026). Phase R0 (V0022) removes them first (decision IR,
reverses DD's "later todo"); company 324 stays. After R0 the frozen
counts are the same in both DBs. Done 2026-12-17 (R0 below).

### L18.19 Phase plan (decided order IO; built 2026-12-17/18 up to B10)

**Decided order** (decision IO, round 93), from the implementation
review of 2026-12-16 (rubber duck on the real code and both databases;
it replaces the track A plan of review 6). Refined by rounds 97–99
(reviews 7 and 8, L18.29), round 106 (reviews 9 and 10, L18.30), round
108 (run layout and review 11, L18.31) and round 119 (track B gates,
L18.32). **State:** track A (R0, P1, A0–A4b and the review fix V0038)
done 2026-12-17; track B B0–B10 (V0039–V0062) done 2026-12-17 / 18; the
fixes BG1 and AD (V0063, V0064) done 2026-12-18 (L18.33). Remaining:
B11–B13 (L18.1). Each phase below keeps its "Done" note: what was
built, deviations from the plan and what was found.

**Order** (IO): R1 (export request) in parallel; then P1, A0, A1a,
A1b, A2a–A2d, A3a-1, A3a-2, A3b-1, A3b-2, A3c-1, A3c-2, A4a, A4b. A4
needs only A1a, A2a and A0; it ran at the end of Run 5 (decision AP,
round 108), so V0036 / V0037 stay in number order. Mock-ups first
before A2c (dating block) and A3a-2 (model form with two tables). R0
goes first (IR). A5 is dropped: UN says no empty lists. The plan
estimated about 29–30 h for track A; it was built in Runs 1–5 on
2026-12-17.

| # | Phase | Script | Visible result | Depends on |
|---|---|---|---|---|
| R0 | Dev test rows removed (IR) | V0022 | – | – |
| R1 | Export request sent (text only) | – | – | – |
| P1 | Safety net: compile guard, rule run, schema-drift test, pinned-test list, count pattern; X-Mount tests move to Pentax (XT) | – | – | – |
| A0 | Menu groups for today's 10 lists (UN, IC) | V0023 | grouped menu | P1 |
| A1a | Mount kinds and application area: schema and data | V0024 | Unknown mount with 666 lenses, 125 mounts, 11,296 lenses | P1 |
| A1b | Mount and lens screens for A1 | V0025 | kind on the mount form and list; area on the lens form and list | A1a |
| A2a | One certainty list (`Certainty`) on the lens | V0026 | SURE / PROBABLE / GUESSED / UNKNOWN drop-down | A1a |
| A2b | Model dating: new fields and data (expand) | V0027 | – (data only) | A2a |
| A2c | Model dating on the form, list and rules | V0028 | dating group on the model form | A2b, mock-up |
| A2d | Contract: drop model `year`, `year_to`, `doubtful` | V0029 | Doubtful column gone | A2c |
| A3a-1 | Versions and generations: schema and data | V0030 | – | A1a, A2d |
| A3a-2 | Versions and generations on the screens (UV, UE) | V0031 | versions table, version form, generation select | A3a-1, mock-up |
| A3b-1 | Focal and aperture on the lens: data and key index | V0032 | – | A3a-1, P1 |
| A3b-2 | Focal and aperture: screens and rules move to the lens | V0033 | focal fields on the lens form and list | A3b-1 |
| A3c-1 | Contract: drop the model focal fields and focal / aperture text (FT) | V0034 | model form without focal | A3b-2 |
| A3c-2 | Contract: drop `lens.model_id` (IL) | V0035 | lenses read-only on the model form; no "+" on the `lenses` list (VS) | A3c-1, A3a-2 |
| A4a | Shutter tables, company "unknown", unknown shutter, 625 option rows (USP) | V0036 | – | A1a, A2a |
| A4b | Shutter screens: option table, shutters list | V0037 | option table on Shutter lenses | A4a, A0 |

**Every phase** also does these steps (not repeated below). **Step 0
(decision BK):** stop the dev backend on port 8090 first (check the
port: `cyrodracs/photracs/dev-app.sh status` (before separation phase
S4c1 `cyrodracs/dev-app.sh`), or `ss -ltnp 'sport = :8090'`; never
`pgrep -f PhotracsApplication`, formerly `CyrodracsApplication`). It used to run with `spring-boot:run`
and devtools, so `./mvnw test` recompiling `target/classes` would restart
it, and old code would re-add dropped columns (review 8). Since separation
phase S0c it runs from a jar copy (`dev-app.sh`), which builds no longer
touch; it is still stopped before a migration so it does not write the DB
while the script runs. Start it again
only at the end, after both DBs are migrated. Then: run the
script with `--dry-run`, then for real on **both** DBs (dev and
snapshot, `tools/apply-migrations.sh`); `./mvnw test`, `flutter test`
(only when Flutter changes), `photracs_tests_ui/run.sh`; the spec
status here and `cyrodracs_docs/build.sh check`; the `snapshot.txt`
line; a findings file. **One commit per phase and repo**, framework
and app apart, the snapshot in `photracs_tests_ui`, only on command
(IB): pressing Start for a run is the command for the commits of
exactly that run's phases, and each phase commits only when all its
checks are green; push is a separate word (decision CO, round 108;
run layout below). Each script copies V0019's `Db` helper (with `Db.move`, because
row id sets the order of elements, columns and menu nodes) instead of
importing a shared helper, so the ledger checksum covers it. Scripts
find config rows by code and parent, never by a fixed id: the ids of
some rows differ between dev and snapshot (review 8). Java
change, both DBs and the snapshot go together in one phase; the
backend is never started in between (with `ddl-auto=update` old code
re-adds dropped columns, and a removed enum constant still in a DB
stops Hibernate). Backend and UI tests both run on a snapshot copy
**plus `photracs_tests_ui/snapshot/test-config.sql`**, so every phase
that moves a field also edits test-config. **Rollback** (review 10):
`apply-migrations.sh` backs up each DB before its first pending script
(`cyrodracs_db/backups/…_pre_V00NN.db`); a rollback restores both
backups, runs `git restore` in each repo and keeps the backend
stopped. A1a (deletes) and A2d, A3c-1, A3c-2 (drops) can be undone only
this way. **No data edits in dev during track A**: the frozen dev counts
fail otherwise (it happened once after V0021); each script prints the
difference when a count does not match. Every script below ran as a
dry run first and then on both DBs with the same output on both; the
Done notes do not repeat that, nor the backup file names.

**Preparation.**

- **R0 Dev test rows removed — V0022** (decision IR; reverses DD's
  "later todo"). Goal: dev and snapshot hold the same rows, so no
  script needs a "+1 on dev" offset; the user sees nothing.
  - **Done 2026-12-17** (Run 1). `V0022__remove_dev_test_rows_2.py`
    copies V0021 (each row checked by id and values, children first,
    a still-pointing row stops it; it also checks
    `camera_lens_mount.producer_id`, which V0021 did not) and removes
    lens 11312, model 7790 "TestLensModel", lens producer 322 and camera
    producer 14 from dev; the snapshot only got its ledger row. Company
    324 "testCP001" stays (used by tests). Both DBs now hold 7,789
    models, 11,311 lenses, 321 lens producers, 13 camera producers and
    325 companies.
- **R1 Export request (no code).** Goal: start the longest lead time
  first, in parallel to track A; sent at T0, before Run 1.
  - Content: the brief (five-maker pilot, file order KS, L18.18) with
    the questions: what `year_min` / `year_max` mean (IB); the kinds of
    Visoflex, Ricoh GXR and Mamiya C (IK, SM, MCK); `fujica-x` and
    `fujifilm-x` with their kinds (XM). The key spelling (area suffix,
    Unknown mount key, item keys, patent keys) is settled by us and only
    stated (XP, XU, XI, XF); prices are not requested (XF, P6). Round
    106 added: the English `summary` and `description` with their skip
    rules (DS, DS2); English version names (DS2) and the version `note`
    (VNO); the merge-or-SUCCESSOR rule (MV); the MDT fields; the pilot
    as a test import (PL); the `replaces` rule, new and split models,
    the file names `lens_model_dating.yaml` / `lens_model.yaml` and the
    hand-back format (L18.18). Round 108 added the source notes (LN) and
    what merged and split models' records hold (review 11 F4, F5); it
    dropped `focal_text` (F1, FT) and the line-kind row (LKD).
  - Answers: answer 1 (Q1 `year_min` / `year_max`, Q5 generation keys)
    on 2026-12-17 (used in A2b, A3a-1); the pilot export 2026-12-17
    (B0); the full export 2026-12-18 (B1); the corrected
    `companies.yaml` / `brands.yaml` (v2) 2026-12-18 (B6b).
- **P1 Safety net** (former R3, R5, R6; no script). Goal: a moved getter
  or binding fails a test, not a form the user opens. A compile check
  alone does not catch a wrong entity cast (`(CameraLensModel)
  …getEditorEntity()` left on `lensForm` compiles, then fails at
  runtime), and Hibernate does not add unique constraints to existing
  SQLite tables (`DataFormPersistenceService:607`), so a file compare
  alone sees no missing index (review 10). Frozen counts: a fixed dict
  per DB in each script (V0018 `EXPECTED`); with R0 there is no dev
  offset.
  - **X-Mount test move** (decision XT, round 106): the tests that use
    mount 3 "X-Mount" move to Pentax here, before A1a, as a tests-only
    step that is green on today's data; A1a stays a pure data phase.
    Pentax has the same shape as Fujifilm: mapping 5 → its own Pentax K
    (`mount:pentax-k`) and mapping 2 → M42 (invented by Zeiss Ikon).
    Where a test used Pentax K as the "foreign" mount, it takes Nikon F
    (mount 4). About 70 references in 7 classes (review 10).
  - **Done 2026-12-17** (Run 1, tests only, no script, no data change).
    Three new backend tests: `StoredExpressionsCompileTest` (all 33
    injectable bodies through `CompileCheckService.check`, 21 + 2 of the
    app, 10 of `test-config.sql`; the store's issues equal the allow-list
    of one, LIST_VIEW_EXPRESSION_FILTER on node 100170
    `e2eExpressionProvider`), `FormRulesRunTest` (every validity,
    visibility and editability rule of every app form runs on the first
    stored record of its entity and must decide), `SchemaDriftTest`
    ((a) tables and columns of the snapshot file = test copy after the
    start; (b) every `@Index`, `@UniqueConstraint` and
    `@Column(unique = true)` of the entities exists with its columns in
    the **snapshot file's** `sqlite_master`, not the copy's: Hibernate
    re-creates a dropped `@Index` in the copy on start, found by the
    hand check; allow-list: the unnamed mapping constraint
    `camera_lens_mount_2_camera_producer (camera_lens_mount_id,
    camera_producer_id)` and `uk_camera_lens_key` for A3b-1, review 11
    F7). Hand check with a broken copy (`-Dtest.db.source`,
    `-Dtest.config.sql`): an unknown getter, a wrong `(CameraLensModel)`
    cast, a dropped column and a dropped index each turned the matching
    test red. XT: the X-Mount tests moved to Pentax (M42 + Pentax K,
    inventors Zeiss Ikon + Pentax; Nikon F as the excluded mount),
    `KnownRows` deleted (it held only `X_MOUNT_ID`); tests that use
    Fujifilm without X-Mount stay. UI `ParentChildTest` picks "Pentax K
    (Pentax)".
- **R2, R4, R7.** R2 (decide the open points) is done by rounds 72–93.
  R4 (shared column-swap helper) is replaced by a copy of the helper in
  each script (ledger checksum, above). R7 (export importer) moves to
  track B as **B0** (IB): it cannot be tested without the real sample.

**Track A: today's data.**

- **A0 Menu groups — V0023** (UN, IC). Goal: the menu shows groups
  before new lists arrive: today's 10 lists in Lenses (lenses,
  lensModels), Mounts and shutters (cameraLensMounts,
  lensMountMappings), Companies (companies, cameraProducers) and the 8th
  group **Cameras** (cameras, Nikon, Minolta, Chinon Cameras; IC).
  - **Done 2026-12-17** (Run 1). `V0023__menu_groups.py` (V0019's `Db`
    helper without `move`) finds the root and the ten list views by
    code, stops unless the root holds exactly these ten and no `grp*`
    view exists, adds four GROUP view nodes `grpLenses`, `grpMounts`,
    `grpCompanies`, `grpCameras` with ViewNodeType and ViewNodeLabel
    (ids 1031, 1034, 1037, 1040 in both DBs; labels "Lenses", "Mounts
    and shutters", "Companies", "Cameras") and only changes the lists'
    parent. No `Db.move` (the order inside each group follows the ids),
    no production Java or Flutter change (GROUP already works). Tests:
    `LensModelFormTest.view` searches the tree recursively; UI
    `AppLoadsTest` walks the children (5 levels); UI `LensListTest`
    pins the first 14 menu codes. Docs: `concepts/screens-and-navigation.md`
    and the two schematic menus show the groups; the docs extension
    `configmap.py` now also takes the views inside a GROUP (else the
    build fails on `:focus: ViewNode:Nikon`). Seen once: a timeout of
    the walk-through's grid row test on `e2eVPModels`, green on the
    reruns, not related to the menu.
- **A1a Mount kinds and application area: schema and data — V0024**
  (PM, MK, EC, FG, PJ, AA, UA, UM, IU, IK, EA, MCK, XM, XU, XP, ND2).
  Goal: every lens has a mount and an application area; the mount kind
  only says how a lens attaches.
  - **Done 2026-12-17** (Run 2). `V0024__mount_kinds_and_application_area.py`
    (no config rows, so no `Db` helper), one transaction:
    - checks the frozen state first (lenses 11,311, mounts 129 with 128
      source keys, mappings 9, 522 without a mount; the 15 touched
      mounts by id, name, kind, source key and lens count; the mapping
      rows 6 and 9 and that no camera uses them);
    - `camera_lens.application_area` **NOT NULL DEFAULT 'CAMERA'** with
      CHECK (CAMERA, ENLARGER, CINE, PROJECTION) (ND2); areas in this
      order: mount 31 → CINE (34), 104 → PROJECTION (4), 41 → ENLARGER
      (55); then, only `WHERE application_area = 'CAMERA'`, ENLARGER for
      every lens on mount 67 "M39 enlarger" (14) and every lens whose
      model has lens type ENLARGER (39; EA; the one ENLARGER-type lens on
      Projection stays PROJECTION, review 10);
    - deletes the 15 lenses on Fixed (43) whose model also has a lens on
      Rollei SLX/6000 (112), all CERTAIN; the script holds the frozen
      list of the 15 ids, checks before that exactly these match and
      after that every other id is still there (review 10);
    - drops `uk_camera_lens_model_mount`; moves the 522 mountless lenses
      and those of 31 / 41 / 104 to mount 53 (51 + 522 + 55 + 34 + 4 =
      666) and sets the mount certainty of all 666 to empty (UNKNOWN
      exists only from A2a, IU); creates `uk_camera_lens_model_mount_area`;
    - swaps `camera_lens_mount.kind` (add `kind_new` with the new CHECK,
      copy, `DROP COLUMN`, `RENAME COLUMN`) to BAYONET, THREAD, BARREL,
      SHUTTER, ATTACHMENT, FIXED, UNKNOWN, ADAPTER_SYSTEM, NULL allowed
      (IK); 13 / 25 / 33 / 107 → ATTACHMENT, 67 → THREAD, 53 → UNKNOWN;
      Visoflex (124), Ricoh GXR (108), Mamiya C (75, MCK) stay without a
      kind (IK, SM); 53 renamed "Unknown mount" with key `mount:unknown`
      (XU); the two mapping rows of mount 3 (6 → Fujifilm, 9 →
      "testCP001") and mount 3 "X-Mount" deleted (XM); mounts 31, 41,
      104 deleted. Lens source keys unchanged (XP).
    - Result checked: lenses 11,296, mounts 125 all with a source key,
      mappings 7, Fixed 243, none without a mount, 666 on "Unknown
      mount", areas 11,150 / 108 / 34 / 4 (566 / 62 / 34 / 4 on the
      Unknown mount); kinds BAYONET 97, THREAD 11, ADAPTER_SYSTEM 6,
      ATTACHMENT 4, BARREL, SHUTTER, FIXED, UNKNOWN 1 each, none 3.
  - Java: `CameraLensMountKind` (+ ATTACHMENT, UNKNOWN; − ENLARGER,
    CINE, OTHER), new `ApplicationArea`, `CameraLens.applicationArea`
    (`nullable = false`, default CAMERA), `@UniqueConstraint
    uk_camera_lens_model_mount_area`. Tests: pinned counts rewritten
    (e.g. `aLensOnTheUnknownMountRendersWithoutError`, caption
    "7Artisans MF 12 mm f/2,8 II (Unknown mount)"); new in
    `LensDataTest`: every lens has an area, the areas, the Rollei
    duplicates gone, the Unknown mount holds the lenses without a known
    mount (no X-Mount, Cine, Enlarger, Projection; 7 mappings), the
    mount kinds. Docs: `domainEntities.md`, `domain-entities.puml`,
    `framework-vs-app.md`, the GraphQL schema snapshot.
- **A1b Mount and lens screens — V0025.** Goal: what A1a changed can be
  seen and edited: kind, flange and years on the mount form and list;
  application area on the lens form and list; mount required on the
  lens form (else a UI-made lens without a mount slips past the unique
  index, NULLs are distinct in SQLite).
  - **Done 2026-12-17** (Run 2). `V0025__mount_and_lens_screens.py`
    (`Db` helper with `move`) adds on `cameraLensMount` after producer
    the SELECT `kind` (not mandatory, IK), INPUT_NUMBER `flangeMm`,
    YEAR_PICKER `fromYear` / `toYear` with V0017's year rules as
    `mountFromYearValid` / `mountToYearValid`; on `cameraLensMounts` the
    columns Kind, Flange (mm), From year, To year; on `lensForm` a
    `Mandatory` row on `mount` and the mandatory SELECT
    `applicationArea` right after `mount`; on `lenses` the column
    "Application area" after Mount. 51 rows inserted, 37 moved. No Java
    or Flutter change. Tests: new `MountAndLensScreensTest`; UI
    `LensFormsTest` picks an area and a kind. **Seen:** a new lens form
    starts with the area empty ("(none)"), not CAMERA: the form does not
    show the entity default, so the user picks the area (the mandatory
    row asks for it); rows saved without the area (model's lens table,
    GraphQL) still get CAMERA.
- **A2a One certainty list on the lens — V0026** (MC, UD). Goal:
  `Certainty` (SURE, PROBABLE, GUESSED, UNKNOWN) replaces
  `MountCertainty`; the field keeps its name `mountCertainty` (IB).
  - **Done 2026-12-17** (Run 2). `V0026__one_certainty_list.py` checks
    the frozen state (11,296 lenses; CERTAIN 10,255, PARTLY 375, UNCLEAR
    0, empty 666, all of them on mount 53), then swaps the column: NOT
    NULL DEFAULT 'UNKNOWN' (ND2) with the CHECK over the four values,
    CERTAIN → SURE, PARTLY → PROBABLE, UNCLEAR → GUESSED, empty →
    UNKNOWN. Result SURE 10,255, PROBABLE 375, UNKNOWN 666 (= the
    Unknown mount); NULL and old values refused. A `Mandatory` row on
    `lensForm`'s `mountCertainty` SELECT (row 1131). Java: new enum
    `Certainty`, `CameraLens.mountCertainty` of type `Certainty`
    (`nullable = false`, default UNKNOWN), `MountCertainty.java`
    deleted. Tests: new `LensCertaintyTest`; option tests read
    SURE…UNKNOWN. Docs: `domainEntities.md`, `domain-entities.puml`,
    `framework-vs-app.md`, `dev/workflows/forms.md`.
- **A2b Model dating: expand and data — V0027** (DC, DF, YI, UM2).
  Goal: model years become ranges with reason and certainty (the MDT
  columns, L18.12); the old fields stay for one phase. The user sees
  nothing yet. No lens dating fields here: they come in B1 (IB, UL).
  - **Done 2026-12-17** (Run 3). **R1 answer applied** (knowhowAi
    answer 1, Q1): `year_min` / `year_max` bound the year of first
    appearance → from earliest / from latest (IB confirmed); with a
    sourced `to` (the 13 models with a `year_to`), from latest =
    min(`year_max`, `to`). This changed **2 models**, the Rikenon-P
    zooms 5273 and 5279: from 1984–1987, to 1987 (the plan had from
    latest 1999 after to latest 1987); the other 11 already had
    `year_max` ≤ `year_to`, so the planned fallback script was not
    needed. **No rule fromLatest ≤ toLatest** is added (review 11 F9).
    The answer's certainty rule (GUESSED when the upper bound is only
    the end of a firm, brand, mount or line, PROBABLE for dated
    evidence) is not applied: the pinned source cannot tell the kind of
    bound, so all 1,691 ranges stay GUESSED as YI says; the export
    brings the better certainty (B1).
    `V0027__model_dating.py` checks the frozen state (7,789 models; year
    6,062, year_to 1,639, doubtful 5,128; every model's year / year_to
    equal to the source's), adds the eight MDT columns PRAGMA-guarded
    (`from_circa`, `to_ongoing` NOT NULL DEFAULT 0, `dating_certainty`
    NOT NULL DEFAULT 'UNKNOWN' with CHECK, `dating_reason`
    varchar(255)) and fills them: exact year → earliest = latest
    (6,062); `year_to` → `to_earliest` = `to_latest` (1,639); the 1,691
    ranges from `tools/migrations/lenses/lenses.sqlite` (sha-pinned; 5
    with `year_min` only, 11 with `year_min` = `year_max`); circa and
    ongoing false. Certainty SURE 2,661, PROBABLE 3,401, GUESSED 1,691,
    UNKNOWN 36 (DF). The MDT save rules hold on every model; model 2361
    is the L18.12 example. Java: the eight fields on `CameraLensModel`.
    Tests: new `LensModelDatingTest`. Docs: `domainEntities.md`,
    `domain-entities.puml`.
- **A2c Model dating on the form — V0028.** Goal: the model form edits
  ranges, not `year` / `yearTo` / `doubtful`. Mock-up chosen 2026-12-17
  (parley MA2C = A, pictures `lens-model-update/blocks/ma2c-a-*.png`):
  field order from earliest, from latest, circa, to earliest, to latest,
  still made, certainty, reason; each tick right after its two years.
  - **Done 2026-12-17** (Run 3). `V0028__model_dating_on_the_form.py`
    (`Db` helper with a subtree delete) deletes `lensModelForm`'s
    `year`, `yearTo`, `doubtful` and the expressions
    `lensModelYearValid` / `lensModelYearToValid`; inserts after `kind`
    the dating block in MA2C = A order (`fromEarliest`, `fromLatest`
    YEAR_PICKER, `fromCirca` CHECKBOX, `toEarliest`, `toLatest`,
    `toOngoing`, `datingCertainty` SELECT **mandatory**, `datingReason`
    INPUT_STRING). The MDT rules are five validity expressions with
    V0017's year range (1700 .. next year): `lensModelFromEarliestValid`,
    `lensModelFromLatestValid`, `lensModelToEarliestValid`,
    `lensModelToLatestValid`, `lensModelToOngoingValid` ("Only with
    empty toEarliest and toLatest."); no rule fromLatest ≤ toLatest
    (F9). Lists: `lensModels` Year → **From** (`fromEarliest`), Doubtful
    → **Dating certainty**; `lenses` Year (`model.year`) → **From**
    (`model.fromEarliest`). Caption `lensModelCaption` (gap 7):
    `{{name}}{{#fromEarliest}} ({{fromEarliest}}){{/fromEarliest}}`,
    sorted by name, fromEarliest. The script asserts that no binding,
    list key, caption part or expression body names the model's `year`,
    `yearTo` or `doubtful`. No Java or Flutter change (the block is plain
    form fields with code labels; form layout is CW51B).
    `test-config.sql`: `e2eValidity` and `e2eYearPicker` bind
    `fromEarliest` / `toLatest`; `e2eYearPickerList` gets a Milestone
    column for `BooleanCellsTest` (the app has no yes/no column any
    more). Tests: new `LensModelDatingFormTest`; the pinned tests of
    review 10 rewritten. Docs: `gridElement.md` G1.6.11,
    `concepts/showing-data.md`, `dev/testing.md`.
- **A2d Contract: drop model `year`, `year_to`, `doubtful` — V0029**
  (IB).
  - **Done 2026-12-17** (Run 3). `V0029__drop_model_year_and_doubtful.py`
    first checks that nothing is lost (the 6,062 exact years are
    `from_earliest` = `from_latest` = `year`, the 1,639 `year_to` are
    the to years; not doubtful (2,661) is exactly SURE; all 1,727 models
    without an exact year are doubtful; no index, view, trigger or config
    row names the columns), then drops the three columns. Java:
    `CameraLensModel` loses `year`, `yearTo`, `doubtful`. Tests:
    `LensModelDatingTest` counts on the dating fields alone and checks
    that the columns are gone (the schema-drift test also fails if
    Hibernate re-adds them). Docs: `domainEntities.md`,
    `domain-entities.puml`.
- **A3a-1 Versions and generations: schema and data — V0030** (VK, VA,
  KN, YL, LV). The user sees nothing yet.
  - **Done 2026-12-17** (Run 4). `V0030__versions_and_generations.py`
    creates `camera_lens_version` (`model_id` NOT NULL, optional `name`
    (VN) and `note` varchar(1000) (VNO), the eight MDT columns as V0027,
    `source_key`) and `camera_lens_mount_generation` (`mount_id` NOT
    NULL, `name`, `from_year`, `to_year`, `source_key`), each with a
    parent index and a unique source-key index (`IF NOT EXISTS`, the
    V0007 way); PRAGMA-guarded `camera_lens.version_id`,
    `generation_id`, `name_addition` with indexes. Data: 7,789 versions
    `<model key>/v1` (name, note and dating empty, VY); 125 generations
    "unknown" with the key `<mount id>#unknown` (the Unknown mount gives
    `unknown#unknown`); every lens → its model's version and its mount's
    generation; `model_id` kept (LV). Java: `CameraLensVersion`,
    `CameraLensMountGeneration` and repositories; `CameraLens.version`,
    `generation` (optional in Java until A3a-2, review 10) and
    `nameAddition`; `DataFormEntityType` +2, `_kEntityValues` +2,
    `descriptions.yaml` +2, GraphQL schema regenerated. Tests: new
    `LensVersionsAndGenerationsTest`. The knowhowAi answer Q5 names
    generations such as `nikon-f#pre-ai`, `#ai`, `#ai-s`, `#af`, `#af-d`,
    `nikon-f#e` and `leica-r#1-cam` / `#2-cam` / `#3-cam` / `#r-only` /
    `#rom`: they fit the key format; they came in B2.
- **A3a-2 Versions and generations on the screens — V0031** (UV, UE).
  Mock-up chosen 2026-12-17 (parley MA3A = A, pictures
  `lens-model-update/blocks/ma3a-*.png`): the versions table, then the
  lens table, at the end of the model form; versions table columns
  Name, From, To, Certainty, Note; lens table Version, Mount,
  Generation, From, To, Certainty; version form: model (locked), name,
  the 8 dating fields in the A2c order, note; generations table on the
  mount form: name, from, to. No automatic "unknown" rows for new models
  or mounts (UK): the user adds them in the tables.
  - **Done 2026-12-17** (Run 4). `V0031__versions_and_generations_on_the_screens.py`
    builds: the version form `lensVersionForm` (`model` locked when
    opened from the table, `name` optional, the dating block with the
    five MDT rules copied, `note` as TEXTAREA) and the generation form
    `lensGenerationForm` (`mount`, `name` mandatory, years with the year
    rules); on `lensModelForm` the GRID `versions` (parent reference
    `model`) right before `lenses`, whose columns become Version, Mount,
    Generation, From, To, Certainty; on `cameraLensMount` the GRID
    `generations`; on `lensForm` the mandatory ENTITY_SELECTs `version`
    and `generation` (IB) with providers `versionsForLens` /
    `generationsForLens`, FILTERs `lensVersionFilter` /
    `lensGenerationFilter` (pattern of ids 251 / 261; without a model or
    mount they offer nothing), `ReloadOnChangeOf` model / mount, and the
    rule `lensVersionOfModel` ("The version must belong to the lens's
    model."). Renderers: `lensVersionCaption` `{{model.name}}{{#name}} ·
    {{name}}{{/name}}` (VN), `lensGenerationCaption`. 231 rows
    inserted, 61 moved. Java: `CameraLens.version` and `generation`
    required (`optional = false`, `nullable = false`). Tests: new
    `LensVersionScreensTest`; `LensConfigurationTest`'s pending-lens
    test became "a new model is saved with its pending versions" plus "a
    pending lens without version is refused" (a new model has no version
    a pending lens could name). UI: `LensListTest` picks Version and
    Generation; the walk-through adds and deletes rows in the two new
    tables.
- **A3b-1 Focal and aperture on the lens: data and key — V0032** (KF,
  FK, AN). The riskiest data step; the user sees nothing yet. Mapping
  (review 9): model `focal_min` / `focal_max` → lens `focal_min` /
  `focal_max`, `aperture_min` → `largest_aperture_wide`,
  `aperture_max` → `largest_aperture_tele`, `focal_kind` →
  `focal_kind`; for UNIFOCAL the lens's `focal_max` and
  `largest_aperture_tele` stay empty (not copied from the min values).
  The generation needs no `ifnull` in the key: every lens has one (KN).
  - **FK2 — generated `focal_key` column** (decided 2026-12-17 by
    Claude under AU; reason: SQLite reports expression index columns
    without a name, Hibernate's schema update then fails). The planned
    index on `ifnull(focal_min,-1)` stopped every Spring start
    (`ddl-auto=update` reads the indexes of `camera_lens`: "null was
    passed as an object name", `TableInformationImpl.getColumn`), the
    dev backend included. Instead `camera_lens.focal_key` is a VIRTUAL
    generated column `ifnull(focal_min,-1)` (not mapped in Java), and
    `uk_camera_lens_key` is on (version_id, mount_id, generation_id,
    focal_key, application_area): the same rule, an empty focal counts
    as one value. The entity's `@UniqueConstraint` names `focal_min`,
    so it stays on the schema-drift allow-list.
  - **Done 2026-12-17** (Run 4). `V0032__lens_focal_and_aperture.py`
    checks the frozen state (focal kinds UNIFOCAL 6,793 / VARIOFOCAL
    2,767 / RANGE 847 / UNKNOWN 889, no UNIFOCAL model with a long end,
    no two lenses on the new key), adds `focal_kind` (CHECK as on the
    model), `focal_min`, `focal_max`, `largest_aperture_wide`,
    `largest_aperture_tele` and the generated `focal_key` (FK2), copies
    by the mapping, drops `uk_camera_lens_model_mount_area` and creates
    `uk_camera_lens_key`. The first try with the expression index was
    rolled back (FK2). Java: `CameraLens.focalKind`, `focalMin`,
    `focalMax`, `largestApertureWide`, `largestApertureTele`;
    `@UniqueConstraint uk_camera_lens_key` (version_id, mount_id,
    generation_id, focal_min, application_area), so a form save checks
    the key (`DataFormPersistenceService:609–668`); with an empty focal
    the app check is skipped (`allResolved`) and the user gets the raw
    SQLite error. Tests: new `LensFocalOnTheLensTest` (also: an edit
    onto another lens's key is refused only by the database, open point
    in L18.20).
- **A3b-2 Focal and aperture: screens and rules — V0033.** Goal: focal
  kind, focal from / to and apertures on the lens form and list; the
  model form loses them.
  - **Done 2026-12-17** (Run 5). `V0033__lens_focal_on_the_screens.py`
    rewrites the five focal expressions (bodies 769–789) for
    `CameraLens` as `lensHasFocalRange`, `lensFocalFromValid`,
    `lensFocalToValid`, `lensApertureFromValid`, `lensApertureToValid`
    (same rules and messages); re-parents the elements focalKind …
    apertureTo to `lensForm` as whole subtrees, the aperture bindings
    become `largestApertureWide` / `largestApertureTele` (AN). The chain
    needs a read-only relay on the lens form too (the frontend empties
    only direct dependents of a changed field), so `lensForm` gets
    `company` (`model.producer.company.name`, reloads on model and
    focalKind). Lens form order (chosen by Claude, no mock-up; form
    layout is CW51B): model, company, version, mount, generation,
    focalKind, focalFrom, focalTo, apertureFrom, apertureTo,
    applicationArea, fromYear, toYear, mountCertainty. The focal kind
    stays **mandatory**. `lensModels` loses the four focal columns;
    `lenses` gets a **Focal kind** column and reads the lens's own
    fields. The script asserts that no model form binding, list column,
    dotted path, caption, sort or search field names a model focal
    field and no expression calls a focal getter of `CameraLensModel`.
    No Java (comments only) or Flutter change. `test-config.sql`: the
    focal part of `e2eValidity` moves to the new CAMERA_LENS test form
    `e2eLensValidity` (ids 100860–100892) and list `e2eLensValidityList`
    (100900–100908). Tests: new `LensFocalFormTest`
    (`LensModelFormTest:114–259` moved here); UI `LensModelFocalKindTest`
    → `LensFocalKindTest`. Testkit: `Field` waits for a select's closing
    animation and clicks a radio again when it did not become checked;
    the walk-through finds a new record by the chosen model's name, not
    by a number column (a number filter is a range; `testing.md` T10).
    **Found:** the relay `company` shows empty after a focal kind change
    (open point in L18.20, not fixed here).
- **A3c-1 Contract: model focal fields — V0034** (KF, FT). Split from
  the former A3c (review 8: too big for one phase). Model 1491
  "Vario-Sonnar T* 28–56 mm f/3.5–6.5 (Contax TVS)" shows why the text
  columns go: "28–56" repeats the numbers 28 / 56 and the name.
  - **Done 2026-12-17** (Run 5). `V0034__drop_model_focal_fields.py`
    first checks that nothing is lost (every lens holds its model's five
    values by the review 9 mapping; texts counted: focal 7,165, aperture
    7,338; no index, view, trigger or config names the columns), then
    drops `focal_kind`, `focal_min`, `focal_max`, `aperture_min`,
    `aperture_max`, `focal`, `aperture` (18 columns left). Lens values
    unchanged: focal kinds 6,793 / 2,767 / 847 / 889; filled focal_min
    10,407, focal_max 3,614, largest_aperture_wide 10,781,
    largest_aperture_tele 3,569. Java: the five focal fields leave
    `CameraLensModel`. Tests: `LensFocalOnTheLensTest` pins the lens
    counts and that the columns and fields are gone. Docs:
    `domainEntities.md`, `domain-entities.puml`.
- **A3c-2 Contract: `lens.model_id` — V0035** (LV, IL). Goal: the model
  form shows its **versions (editable)** and a **read-only overview of
  its lenses**; lenses are added and edited in the **version form**
  (IL, UE); the `lenses` list has no "+" (VS).
  - **Done 2026-12-17** (Run 5). `V0035__drop_lens_model_link.py`:
    `lensForm.model` becomes read-only text (INPUT_STRING,
    `version.model.name`, reloads on version); the relay `company` reads
    `version.model.producer.company.name` and reloads on version and
    focalKind; `version` no longer reloads on model, its rule
    `lensVersionOfModel` and that expression are deleted (the lens has no
    model to compare with), and `lensVersionFilter` offers the versions
    of the model of the lens's version: opened from the list the version
    is a select among its own model's versions; opened from a version's
    lens table it is the locked parent (VS). `lensVersionForm` gets the
    GRID `lenses` (parent reference `version`, row form `lensForm`, "+";
    columns Mount, Generation, Focal from, Focal to, From, To,
    Certainty; chosen by Claude, no mock-up). `lensModelForm.lenses`
    becomes the read-only overview (IL): parent reference
    `version.model`, no row form (a dotted reference is allowed only
    without "+", `gridElement.md` G9.6), provider `lensesOfModel` kept.
    List `lenses`: `ViewNodeAllowAdd` false (VS), its `model.*` column
    keys, provider `lensesByProducer` and renderer `lensCaption` read
    `version.model.*`. The script asserts no lens binding, reload, key,
    template or expression names `model`, then drops
    `idx_camera_lens_model` and `camera_lens.model_id` (16 columns).
    Java: field `model` and its index leave `CameraLens`.
    `test-config.sql`: keys 100427 and 100907 read `version.model.name`.
    Tests: the lens tests use the version form; `LensDataTest:71` JPQL
    `l.version.model.sourceKey` (F8); testkit `FormGrid.edit`.
    **Found:** the model's lens overview still shows the delete icon per
    row (no read-only GRID in the framework), open point in L18.20.
- **A4a Shutters: schema and data — V0036** (SH, US, SR, USP).
  - **Done 2026-12-17** (Run 5). `V0036__shutters.py` creates
    `camera_lens_shutter_producer` (`company_id` NOT NULL, role years as
    the camera and lens producer roles, WM), `camera_lens_shutter`
    (`producer_id` NOT NULL, `name`, years, `source_key`),
    `camera_lens_shutter_size` (`shutter_id` NOT NULL, `size`,
    `cell_thread`, `source_key`) and `camera_lens_shutter_option`
    (`lens_id`, `size_id` NOT NULL, years, `certainty` NOT NULL DEFAULT
    'UNKNOWN'), with parent indexes and unique source keys on shutter
    and size. Data: the company "unknown" (name and full name "unknown",
    key `maker:unknown` like `mount:unknown`; the key chosen by Claude),
    its one company name and the shutter-producer role, all without
    years (USP); the shutter "unknown" (`shutter:unknown`) with the size
    "unknown" (`shutter:unknown:unknown`); **625** options, one per lens
    on the mount `mount:shutter` (id 116), certainty UNKNOWN, years
    empty. 326 companies, 582 company names (company id 326). Java: the
    four entities and repositories; `DataFormEntityType` +4,
    `_kEntityValues` +4, `descriptions.yaml` +4, GraphQL schema
    regenerated. Tests: pinned company counts; new `LensShuttersTest`.
    Docs: `domainEntities.md`, `domain-entities.puml`.
- **A4b Shutter screens — V0037.** Goal: an option table on the lens
  form, only for mount kind SHUTTER; a Shutters list under "Mounts and
  shutters" with a sizes table; the shutter-producer role on the
  company form.
  - **Done 2026-12-17** (Run 5, last phase of track A).
    `V0037__shutter_screens.py` inserts 251 config rows: on `lensForm`
    the GRID `shutterOptions` at the end (Shutter `size.shutter.name`,
    Size, From, To, Certainty; row form `lensShutterOptionForm`) with the
    visibility snippet `lensHasShutterMount` (`mount.kind == SHUTTER`;
    since BG1 also "or rows > 0", L18.33) and a reload on `mount`; the
    option form (`lens` locked, `size` over every size, caption "shutter
    · size", years, `certainty` mandatory); the list `lensShutters`
    "Shutters" (Producer, Name, From year, To year) with `lensShutterForm`
    (`producer` over the shutter-producer roles, mandatory, USP; `name`
    mandatory; years; GRID `sizes`, row form `lensShutterSizeForm`); on
    `companyForm` the GRID `shutterRoles` ("Shutters from", To; row form
    `shutterProducerForm`). Six year rules (V0017). No Java, Flutter or
    `test-config.sql` change. Tests: new `LensShutterScreensTest`, UI
    `ShutterScreensTest`; `LensListTest`'s new lens waits for the
    mount's evaluation (it failed twice without: focal kind ended as
    RANGE and the save hung; cause not traced further). **Seen in the
    code** (not tried in the app): options added as pending rows on a
    new lens are still saved when the mount is switched away from
    Shutter before the save; noted in L18.20.
- **Review fixes 2026-12-17** (after Run 5; Claude's own read-only
  review of track A plus a visual walk through the screens, fixes agreed
  in round 117 / 126):
  - F2 (risk): `V0038__lens_key_not_null.py` makes `camera_lens.version_id`,
    `generation_id` and `focal_kind` NOT NULL in the database (before only
    in Java; an empty version or generation is distinct in
    `uk_camera_lens_key`, so a row written outside Hibernate could pass
    the key). SQLite cannot add NOT NULL to a column, so the table is
    rebuilt with the same DDL plus NOT NULL (CHECKs, defaults and the
    VIRTUAL `focal_key` kept; no foreign key, view or trigger), and its
    five indexes are created again with their stored SQL. The script
    asserts 0 NULLs before and the same count and md5 over all rows
    after. Java: `CameraLens.focalKind` `nullable = false`. Tests:
    `LensFocalOnTheLensTest` pins the three NOT NULLs and the five
    indexes.
  - Table header test IDs (frontend, all tables): on the versions table
    `grid.lensModelForm.versions.add` appeared twice and
    `versions.clearFilters` not at all. Cause: the header buttons "+",
    clear filters and reload had no key; when the row count badge and
    clear filters appear after the first fetch, Flutter reuses the "+"
    element, and Flutter 3.41 sends no semantics update when only the
    `identifier` changes (`_isDifferentFromCurrentSemanticAnnotation`).
    `testId(…, keyed: true)` keys the three buttons. Test
    `grid_header_test.dart`; the testkit's `FormGrid` finds "+" by its
    test ID alone again (`testing.md` T10.4).
  - Table height (frontend, all form tables, G1.6.8): a table of four
    lenses cut off its fourth row. `computeGridBodyHeight` counted
    44 px per row, but Trina draws a 1 px line under each row and keeps
    8 px for the horizontal scrollbar. The height now counts both
    (`kTrinaCellBorderWidth`, `kTrinaScrollbarThickness`, also set in
    `trinaGridConfigForApp`). Test `grid_height_test.dart`.
  - Version form helper text ("optional; empty until the export gives
    I, II, …" under `name`, mock-up MA3A): **not done**; the framework
    has no helper text for form fields.

**Track B: waits for the export** (gate: R1 + export received and
reviewed). The table is the plan; the Done notes below say what was
built and where it differs. Each phase imports its area once; afterwards photracs is
the master and the data is edited there; a later update from knowhowAi
is a new decision (UR, L18.18). Source counts from L18.18.

| # | Phase (decisions) | Data | Depends on | Risk |
|---|---|---|---|---|
| B0 | Export importer (former R7, IB): YAML → match by source key → one import per area (UR) → review list of unmatched rows, conflicts with photracs' own data and model-wide values that fit no single version (UF); each export file kept as a snapshot in git next to the importer; every import prints "in = stored + listed as skipped" (XF); the `Source` entity without claims (review 9) | built and tested on the real pilot sample; the pilot import runs only on a DB copy (PL) | export sample | medium |
| B1 | Dating details and new models (YI, YL, DC, IB, MDT, LN) | `fromCirca`, `toOngoing`, dating reasons (with the dating parts of the source notes, LN), better certainty from `lens_model_dating.yaml`; the new models (`new: true`) and split models (`split_from`) from that file; the **lens dating columns** of MDT (moved here from A2, IB), replacing the empty `from_year` / `to_year`; the lens years themselves come with the lens rows in B3 (review 11 F6) | B0, A2d, A3a-1 | low |
| B2 | Real mounts, generations, adapters, formats (PM, VA, LM, OD, SM, IK, MKN) | the kinds of the small mounts (IK, MCK); the Fuji X mounts `fujica-x` and `fujifilm-x` (XM, L5.6); real generation lists; `mounts.yaml` with `image_formats.yaml`, `adapters.yaml`; ImageFormat and mount defaults; model format, image circle; check GraphQL for new mount fields; at the end `camera_lens_mount.kind` becomes NOT NULL by column swap, after the script asserts 0 mounts without a kind (MKN; after A1a only Mamiya C, Visoflex and Ricoh GXR, plus any mount made in the UI) | B0, A1a, A3a-1 | medium |
| B3 | Versions, lenses, lens facts, series split (VK, VF, LF, FK, MD, VT, AN, LN) | real versions; the lens rows per version, mount and generation from `lens.yaml`, with the lens years (G10) and the real mounts of the 666 Unknown-mount lenses (review list for collisions; review 11 F6), the Fuji lenses on the new X mounts; facts per VF, also those from the source notes (LN); FilterSystem, LensHood, FocusDrive, `CameraLensNote`; smallest aperture and aperture scale on the version; converter factor; RANGE split (570 models / 847 lenses); two-aperture models split (`split_from`); models that are really versions merged by MV: the extra models become versions of the surviving model (`replaces:` their old model key), and **all** their children move (review 11 F4): lenses and collection items to that version; market prices of B5 to the surviving model, keeping the old name as `versionText` (23 of the 25 MV models have their own price entry); dating, names, model relations, construction links and line members of earlier B phases to the surviving model; then the extra models are deleted; version names in English (VN, DS2, e.g. thelensdb I / II / III); version years, and the model years become their span (VY, YL); "built-in lens hood" in the version `note` (XF P4, VNO) | B0, B1, B2, A3c-2 | high |
| B4 | Shutter options (SH) | `shutters.yaml`; options replace "unknown" where known | A4a, B3 | low |
| B5 | Market prices (MU, XF P6) | read directly from knowhowAi `lens-prices/*.yaml`, no export file: 3,877 entries, 110 whose model is not in photracs listed and skipped, 3,767 `CameraLensMarketPrice` on the model, each with its own `Source` per thelensdb URL (L18.13); 278 with `variant: true` keep their name text as note | B0, A2d | low; soonest visible after the export |
| B6 | Companies, brands, builders (WM, MB, RK, PB) | 489 relations, 43 kinds (RK); 36 brands with ownerships | B0, A2d | medium |
| B7 | Names, model texts and model relations (ND, SF, DS, DS2, MV, LN) | names; the model `summary` and `description` (English, from `lens_model.yaml`); the English model `note` from the rest of the source notes (LN); `copy_kind` 125, `design_from` 121, with a partner model or only a company; SUCCESSOR relations (MV, also from the source notes) | B0, A2d | low |
| B8 | Constructions, types, features, patents (LS, SG, CT, PC, MP, NM, EG, XF P5) | 1,637 patents, 1,755 designs, links by PC, then bare constructions; patent keys by the rule of XF P5 (L18.18) | B0, A2d | medium |
| B9 | Lens setup data (LS) | surfaces, aspherics, zoom data copied 1:1 | B8 | low |
| B10 | Lens lines (LM, ML, LKD, XF P3) | 573 lines; bauart lines → construction types; only lines: the 46 rule kinds tele etc. give nothing (LKD); the 143 `system` lines as sorted by the export: mount, mount generation or SYSTEM line | B8 | low to medium |
| B11 | Fixed lenses and cameras (FG, NM) | `CameraBuiltInLens` for the 243 fixed lenses | the later cameras topic (CS, CM) | high |
| B12 | Sources and claims (ND, SK) | source entries, kinds of SK | framework generic record link (L18.21, CW51B I9) | medium |
| B13 | Collection (IT, BY, MU, CI, SN, XI) | 156 inventory items, serial tables; item keys `item:<page path>#1 … #n` for a row with count n (XI); the 65 camera items need the camera source key of KS (name match, about 439 of 503), filled by a camera-key step in B13 or before B11 (review 11 F6); no `ItemPrice` (IP) | A3a-1, A4a, B3, B12, camera-key step | low |


Track B ran under AU = B (L18.32): Claude decided the open details of
each phase by its recommendation, recorded in the phase's Done note and
in L18.33; the user can overrule them. Every B phase also ran a dry run
on copies of the dev DB and the snapshot (the same output on both,
`--baseline` end of track A, report in the B-Run findings) before its
scripts; the counts below are those of the real run.

- **B0 Done 2026-12-17** (B-Run 1).
  - **Language and place:** Python 3 under `cyrodracs/tools/importer/`
    (`lens_import.py`, package `lensimport/`, tests `tests/`, run with
    `python3 -m unittest discover -s tools/importer/tests`). Why: the
    migration scripts that carry each phase's writes are Python, PyYAML
    with libyaml is installed, and the importer works on SQLite files
    without the backend, on a copy as well as on both DBs.
  - **Export snapshots** (UR): every delivered export is copied into
    `tools/importer/exports/<name>/` with `SHA256SUMS`; the pilot is
    `exports/pilot-2026-12-17/` (14 files plus the delivery note,
    byte-identical to knowhowAi's folder). The importer prints the
    sha256 of every file it reads and warns when the folder is not under
    `exports/`.
  - **Field → phase map** (IA, `lensimport/fieldmap.py`): every field of
    every file and nested level belongs to exactly one phase; `key`
    matches for all; `sources` and `claims` go to B12; `conflicts` (G6)
    goes on the review list of the phase that owns the named field;
    `unknown`, `check_status`, `merged_design_ids` stay only in the
    snapshot; the record `certainty` belongs to the file's main phase.
    Examples: `lens_model.yaml` → B2 (`format`, `image_circle_mm`), B3
    (`converter_factor`, `model_wide`), B6 (`producer`, `brand`,
    `builders`), B7 (names, texts, `kind`, relations), B8
    (`construction_type`, `refuted_constructions`); `lens.yaml` → B3,
    with `shutter_options` → B4. A field the map does not know is listed
    ("field with no phase").
  - **Counting** (XF): per phase and file part, "in" = the records that
    carry at least one field of that phase; each is either stored (or
    "would store" for a phase not built yet) or skipped with its reason;
    a run whose counts do not balance stops with nothing written. The
    exporter's own `skipped` lists go on the review list, not into "in".
  - **One import per phase:** `--phase` picks phases, `--write` the ones
    that store; the others run as a plan (matching, value lists, dating
    rules, references across files, uniqueness of `uk_camera_lens_key`,
    `replaces` used once, coverage). Each later phase adds its writer to
    `lensimport/` and its data change as a numbered migration that calls
    the importer, so both DBs get it the usual way.
  - **Review list** (UR, UF, IA): skipped rows, unmatched keys and
    references, conflicts with photracs' own data (model name, kind and
    producer; mount name, kind, flange, years; company name and years;
    a model from range that does not overlap the export's; a `replaces`
    whose old lens is on another mount), the exporter's conflicts,
    model-wide values with more than one version (UF), photracs records
    the export does not cover, hand edits. Output: Markdown (`--review`)
    and TSV (`--tsv`).
  - **Hand edits** (IA): `--baseline` attaches the end-of-track-A backup
    `cyrodracs_db/backups/appConfig_20261217_064011_end_of_track_A.db`
    (dev DB after V0038) read-only; before a phase writes a column of an
    existing row it compares the row with the baseline and lists changed
    columns (and rows added since) instead of overwriting them. Columns
    per phase: `store.PHASE_COLUMNS`.
  - **`SourceKeyHistory`** (RP): `store.change_key()` gives a lens,
    version or model row its new key (or retires it with an empty new
    key, MV), keeps the id and writes the history row;
    `history_lookup()` follows old keys to the current one.
  - **Company relation years:** the pilot wrote the start year as `from`
    (and `to` as the target); the full export uses `from_year` /
    `to_year`; the importer reads both.
  - **V0039** `V0039__sources_and_key_history.py` (schema only):
    `source` (title, author, link varchar(1000), kind with the SK CHECK,
    nullable, `source_key` unique) and `source_key_history`
    (`record_type` LENS / VERSION / MODEL with CHECK, `record_id`,
    `old_key`, `new_key` (empty = retired), `phase`, `changed_at`;
    indexes on `old_key` and record type + id; no foreign key: one
    column for three tables). **Applied to both DBs by the user** after
    B0 (B0 itself did not touch them, PL). Java: `Source`, `SourceKind`,
    `SourceKeyHistory`, `SourceKeyRecordType`, repositories;
    `DataFormEntityType` `SOURCE` (no screen yet; `SourceKeyHistory` is
    not a form entity); GraphQL schema regenerated. Test
    `LensSourcesTest`. Docs: `domainEntities.md`, `domain-entities.puml`,
    `framework-vs-app.md`.
  - **Pilot import** (PL): on a copy of the dev DB with V0039, all 14
    files, `--write B0`: clean. Sources 1,622 stored; `lens.yaml` 1,088
    versions and 1,524 lenses would store; the only skips were the 44
    model-wide value sets (models with 2–4 versions, UF); all 923
    photracs models of the five makers covered, 1,106 of their 1,110
    lenses replaced and 4 in the exporter's `skipped` list; 8 mount
    name conflicts, 678 exporter conflicts, 23 unmatched references (7
    Fuji X `replaces` of keys photracs never had, 13 patents cited as
    sources but not in `patents.yaml`, 3 refuted design links). The
    report (six pilot weaknesses, 12 corrections for the full run) went
    to the parley topic; the corrections were asked of knowhowAi before
    the full export. Importer tests: 19.
- **B5 Done 2026-12-17** (B-Run 1).
  - **Read directly, from a snapshot** (XF P6, UR): knowhowAi
    `_tools/maps/lens-prices/*.yaml` (174 files, 81 of them empty) is
    copied byte-identical into
    `cyrodracs/tools/importer/exports/lens-prices-2026-12-17/` with
    `SHA256SUMS` and a delivery note: knowhowAi is not a git repository,
    so without the copy nothing records what was imported; V0040 pins
    the sha256 of `SHA256SUMS`, so the ledger checksum covers the data.
  - **Importer:** writer B5 (`phase_B5`, `store.write_market_price`),
    CLI `lens_import.py <db> --prices <folder> --phase B5 --write B5`.
    Match by the model key `lens:<id>`, old keys through
    `source_key_history` (RP); one `Source` per page (`url:<URL>`, title
    = the thelensdb name, kind DATABASE; an existing source is reused,
    never overwritten); a second run stores nothing (UR). Price format
    `$low–$high` or a single `$price` (low = high), whole dollars, USD.
  - **Numbers against the spec** (3,877 / 110 / 3,767 / 278): in 3,877 =
    stored **3,766** + skipped **111**: the 110 models not in photracs
    plus **one entry whose price is not a price**:
    `mc-rf-rokkor-1600mm-f11-1974` has `used_usd: $3,9955` (never
    guessed, listed; see PX in L18.33). Of the 278 `variant: true`
    entries 6 are among the skipped, so **272** prices carry a version
    text. **3,765 sources** for 3,766 prices: the page
    `kaleinar-5n-100mm-f28-mc` serves two photracs models (677, 3225).
  - **Field types** (decided here): `low` / `high` Integer, `currency`
    text (ISO code), the spec's "date" is `priceDate`, an ISO date as
    text `YYYY-MM-DD` (the SQLite driver would store a `LocalDate` as
    epoch milliseconds; a rule checks it on the form), `versionText`
    varchar(1000), `source` optional (a price typed by hand may have
    none). Model, low, high and currency are NOT NULL.
  - **V0040** `V0040__market_prices.py`: the table
    `camera_lens_market_price` (indexes on model and source) and the
    import through the B5 writer, in one transaction with the ledger
    row; it asserts the counts and skip reasons above.
  - **V0041** `V0041__market_price_screens.py`: `lensModelForm` ends
    with the table `marketPrices` (Date, Low, High, Currency, Version,
    Source; row form `lensMarketPriceForm` with the rules
    `marketPriceLowValid` (0 or more), `marketPriceHighValid` (not below
    low), `marketPriceDateValid`; source an optional select). **Sources
    list** (UN: a list comes with the phase that fills it): menu group
    `grpSources` "Sources" with the list `sources` (Title, Kind, Link)
    and `sourceForm`, before Cameras (only the group row `grpCameras`
    gets a new id). 141 rows inserted.
  - Java: `CameraLensMarketPrice` and repository,
    `DataFormEntityType.CAMERA_LENS_MARKET_PRICE`. Tests: importer 26
    (new `test_prices.py`); backend `LensMarketPricesTest`; UI
    `MarketPricesTest`. Docs: `domainEntities.md`,
    `domain-entities.puml`, the tutorial and framework-vs-app lists.
- **B1 Done 2026-12-18** (B-Run 2).
  - **Full export snapshot** (UR): knowhowAi's full export of 2026-12-18
    (all 323 makers, 14 files and the delivery note, 22 MB) is copied
    byte-identical into `cyrodracs/tools/importer/exports/full-2026-12-18/`
    with `SHA256SUMS`; it supersedes the pilot. The importer takes the
    export folder as its argument, so B2–B10 read the same snapshot; each
    phase's migration pins the sha256 of its `SHA256SUMS` and checks every
    file.
  - **Dry run:** `lens_model_dating.yaml` in 7,999 = stored 7,999 +
    skipped 0; no hand edit since the end of track A, no non-overlapping
    range. `lens_model.yaml` carries no B1 field. The full export has
    **no split model** (`split_from` in no record); the writer handles
    one like a new model whose old model must exist.
  - **Importer:** writer B1 (`phase_B1`, `store.write_model_dating`,
    `create_model`, `lens_producer_of_company`, `DATING_COLUMNS`). A
    photracs model gets the export's eight dating fields, replacing track
    A's values (IA); a model whose dating differs from the baseline is
    skipped as a hand edit and listed; a second run stores nothing (UR).
    A new model gets name, kind, producer, milestone false and its
    dating, and one version `<model key>/v1` with empty dating (VY).
    **Decided here:** a new model's producer must be a photracs company
    (else skipped: B6 brings new companies); a company without a
    lens-producer role gets one with empty years: once, **Fujifilm**
    (company 87, 178 of the 210 new models). A photracs model that knew
    only a lower bound and gets an exact year from the export is listed
    as INFO: 5 models (4 Nittoh Kominar, ZOMZ Mir-1) whose export reason
    says "only a lower bound is known" while the export gives earliest =
    latest; imported as the export says (UR), to be checked by hand or
    in knowhowAi.
  - **Numbers** (both DBs): reasons on all 7,999 models (with the dating
    parts of the source notes, LN); circa 320, ongoing 636; certainty
    SURE 2,585, PROBABLE 3,311, GUESSED 2,067, UNKNOWN 36 (track A:
    2,661 / 3,401 / 1,691 / 36; on the old models PROBABLE → GUESSED
    362, SURE → PROBABLE 162, SURE → GUESSED 3: the export rates its
    bounds by the R1 answer's rule); years changed only on the 5
    lower-bound models; model 2361 keeps 1964 / 1964 / 1996 / 1996 SURE,
    now with a reason. 7,999 models, 7,999 versions, 322 lens-producer
    roles.
  - **V0042** `V0042__model_dating_and_new_models.py` (data only):
    checks the snapshot and the state before (the sha256 of all model
    dating columns equal to the end of track A, so no hand edit can be
    overwritten), runs the B1 writer on `lens_model_dating.yaml` and
    asserts the counts above and the MDT save rules on every model.
  - **V0043** `V0043__lens_dating_fields.py`: the eight MDT columns on
    `camera_lens` and DROP COLUMN `from_year`, `to_year` after checking
    they are empty and unindexed (review 9 F8). `lensForm`: `fromYear` /
    `toYear` and their rules are replaced, after `applicationArea`, by
    the dating block in the MA2C = A order with five MDT rules
    `lensFromEarliestValid` … `lensToOngoingValid`; the lens tables of
    the model and version forms read From = `fromEarliest`, To =
    `toLatest`.
  - Java: the eight dating fields on `CameraLens` instead of `fromYear`
    / `toYear`. `test-config.sql`: `e2eVFromYear` binds `fromEarliest`.
    Tests: importer 27; backend new `LensDatingTest`; UI new
    `LensDatingTest` (model 118 "SMC Pentax-A 135 mm f/2,8" and the new
    model 7790 "Zonlai Discover 35 mm f/1,8"; `B1_SCREENSHOTS=<folder>`
    saves both forms). Docs: `domainEntities.md`, `domain-entities.puml`.
  - **Found:** 109 of the 110 price entries B5 skipped belong to new B1
    models; **done 2026-12-18 as V0044** (decided by Claude under AU =
    B; B2 note).
- **B2 Done 2026-12-18** (B-Run 2).
  - **Prices of the new models first — V0044**
    `V0044__market_prices_of_new_models.py` (data only): the B5 writer
    runs again on the price snapshot (sha256 pinned, as V0040); it is
    idempotent (UR): in 3,877 = stored **109** + skipped 3,768 (3,766
    already there, the one model still not in photracs
    `lens:handevision-handevision-ibelux-40mm-f0.85-2013`, and the entry
    `$3,9955`). Prices 3,766 → 3,875 (6 new ones with a version text),
    sources 3,765 → 3,874. Numbered before B2's scripts so the B5 data
    stays together.
  - **Dry run:** `image_formats.yaml` in 34 = stored 34; `mounts.yaml`
    in 129 = stored 42 (5 new, 37 with empty columns filled) + skipped 87
    ("the same"); generations in 140 = stored 16 + skipped 124.
    `lens_model.yaml` carries **no** `format` or `image_circle_mm`, and
    the export has **no** `adapters.yaml` (no source has adapter data,
    F12).
  - **Names:** the exporter used photracs' mount names, so none differs.
    New from the export: `fuji-gx680`, `fujica-g690`, `fujica-x`,
    `fujifilm-gfx`, `fujifilm-x` (XM, L5.6). C-Mount (photracs 20, no
    lens) is not in the export: listed, kept.
  - **Decided here:**
    - only **empty** photracs columns are filled; a differing value is
      listed and never overwritten (IA, UR). This keeps the ATTACHMENT
      kind of Canon EX, Contaflex front and Retina front (MK, FG) where
      the export says UNKNOWN, and photracs' own years (e.g. Minolta SR
      to 1985, T2 from 1957) and producers (M42 Zeiss Ikon, Pentax K);
    - the small mounts get the export's kinds (SM, IK, MCK): Visoflex
      ADAPTER_SYSTEM, Mamiya C (TLR) BAYONET, Ricoh GXR FIXED (FIXED for
      GXR follows SM, although FG has one shared Fixed mount: the GXR
      lenses sit on their units);
    - `to: ongoing` on a mount (11) or generation leaves the year empty
      (a mount has no ongoing flag);
    - the mount producer is a camera-producer role (SF): a company
      without one gets a role with empty years: **Agfa** (Ambi-Silette)
      and **Voigtländer** (DKL, Icarex, Prominent); 13 → 15
      camera-producer roles;
    - the record `certainty` of mounts, generations and formats is not
      stored (no field; it stays in the snapshot); `sources` / `claims`
      are B12;
    - the mount `note` and generation `note` get columns; the image
      format keeps its `note` too;
    - **adapters** (LM): the table and screen are built although the
      export has none, so adapters (e.g. T2 → camera mounts) can be
      entered by hand: `camera_lens_adapter` (system, camera mount,
      years, note; unique system + camera mount), shown on the mount form
      only for kind ADAPTER_SYSTEM (since AD also while it has rows,
      L18.33). No adapters list in the menu (UN: a list comes with data);
    - `kind` NOT NULL (MKN) by column swap as V0026: SQLite needs a
      default to add a NOT NULL column, so the column is `NOT NULL DEFAULT
      'UNKNOWN'`, and `CameraLensMount.kind` defaults to UNKNOWN in Java;
      the mount form makes the kind mandatory.
  - **Numbers** (both DBs): 130 mounts (BAYONET 103, THREAD 11,
    ADAPTER_SYSTEM 7, ATTACHMENT 4, FIXED 2, BARREL 1, SHUTTER 1, UNKNOWN
    1; none without a kind), 141 generations (Leica R: 1-cam, 2-cam,
    3-cam, R-only, ROM; Nikon F: Pre-AI, AI, AI-S, AF, D, E; all lenses
    stay on `#unknown` until B3), 34 image formats, 33 mounts with a
    default format; filled: from year 15, to year 2, producer 15, thread
    size 2, note 23, kind 3; 15 camera-producer roles; 0 adapters; model
    format and image circle empty.
  - **V0045** `V0045__mounts_formats_generations.py`: schema (tables
    `image_format`, `camera_lens_adapter`; mount `thread_size`, `note`,
    `default_format_id`; generation `note`; model `format_id`,
    `image_circle_mm`), the B2 writer on `image_formats.yaml` and
    `mounts.yaml`, then MKN: asserts 0 mounts without a kind and swaps
    the column. Lenses per mount and generation unchanged.
  - **V0046** `V0046__mount_format_adapter_screens.py`: mount form name,
    producer, kind (mandatory), flangeMm, `threadSize` (only for THREAD,
    snippet `mountIsThread`), `defaultFormat`, years, `note`,
    generations (with Note), `adapters` (row form `lensAdapterForm` with
    `adapterFromYearValid` / `adapterToYearValid`; snippet
    `mountIsAdapterSystem`, reloaded on kind); `lensGenerationForm` +
    `note`; `lensModelForm` + `format` and `imageCircleMm`; list
    `imageFormats` "Image Formats" in "Mounts and shutters". 153 rows
    inserted, 104 moved. The "from mount" display of a model without
    format (OD) needs a computed field (L18.21) and is not built.
  - **GraphQL** (gap 13): `CameraLensMount` gains `threadSize`, `note`,
    `defaultFormat` (type `ImageFormat`); the model `format` and
    `imageCircleMm`.
  - Java: `ImageFormat`, `CameraLensAdapter`, repositories,
    `DataFormEntityType` `IMAGE_FORMAT`, `CAMERA_LENS_ADAPTER`, the new
    fields, `kind` not nullable. Importer: writer B2. Tests: importer 28;
    backend new `LensMountsAndFormatsTest`; UI new `MountsAndFormatsTest`;
    `FormRulesRunTest` runs the rules of a form whose table is empty on a
    new record; testkit `FlutterUi.scrollIntoWindow` (Flutter clips a
    node cut by the window's edge). **Found:** saving a mount as
    non-THREAD empties its thread size (hidden by `mountIsThread`, VR5),
    as intended. The export names no maker for the five Fuji mounts, so
    they have no producer. Docs: `domainEntities.md`,
    `domain-entities.puml`, tutorial, framework-vs-app, `dev/testing.md`.
- **B7 Done 2026-12-18** (B-Run 2).
  - **Dry run:** `lens_model.yaml` in 7,999 = stored 7,999 + skipped 0;
    no hand edit (the B7 columns of the 7,789 old models pinned by
    sha256 in V0047). **Names (ND):** the export uses photracs' model
    names and kinds; none differs. The exporter's 389 conflicts of
    `lens_model.yaml` are all element / group counts: they go to B8's
    review list (`fieldmap.CONFLICT_FIELDS`).
  - **Decided here:**
    - the export `note` (LN) fills an empty model note; where photracs
      has one (28 models, all the old focal text of V0018, "Focal: …")
      it is **appended** after " · ";
    - `milestone: true` sets the flag (9 new models); `milestone_reason`
      gets a column (MD);
    - a name whose `from` is a range or circa (6) keeps its earliest
      year; the rest goes into the name's `note` ("from c. 1976");
    - a relation with `to_model` and `to_maker` stores only the model
      when the maker is the model's producer (29); a relation without
      certainty gets UNKNOWN (29); relation `sources` (147) are B12's;
      the record `certainty` is not stored;
    - summary varchar(255) (11 summaries are 121–130 characters),
      description varchar(4000) (longest 554), relation and name notes
      varchar(1000);
    - no menu list for names or relations (L18.25 names none); relations
      pointing **to** a model (its successors) are not shown on that
      model yet (a second table with parent `toModel` is left for later).
  - **Numbers** (both DBs): summary 7,999, description 2,701, note 1,510
    models (1,312 set, 28 appended), milestones 662, milestone reasons
    611; 579 names (CATALOGUE 351, ENGRAVED 129, REGIONAL 57, FORMER 42);
    419 relations (SUCCESSOR 295, LICENSED 67, BRAND_ONLY 34, UNCLEAR 14,
    UNLICENSED_COPY 7, TAKEN_OVER 2; 313 to a model, 106 to only a
    company).
  - **Found:** the delivery note calls the 4 same-name groups (Meike
    50/1.7, Tamron 85–210 and 80–250, Yashica ML 50/2) SUCCESSOR
    "GUESSED", but their relations in the file are PROBABLE (imported as
    the file says); 13 SUCCESSORs link two models of the same name (these
    4 and 9 Leica R lenses, e.g. Summicron-R 50 1976 → 1964). LN's
    example `apo-summicron-r-90mm-f2-2002` came without a SUCCESSOR
    relation, only with the note "… replacing the Summicron-R 90 mm f/2
    of 1969"; to be added by hand or asked of knowhowAi.
  - **V0047** `V0047__model_texts_names_relations.py`: schema (model
    `summary`, `description`, `milestone_reason`; tables
    `camera_lens_model_name` (kind CHECK) and `camera_lens_model_relation`
    (kind and certainty CHECKs, certainty NOT NULL DEFAULT 'UNKNOWN',
    table CHECK "to model or to company")) and the B7 writer.
  - **V0048** `V0048__model_texts_names_relations_screens.py`:
    `lensModelForm` gets `summary`, `description` (TEXTAREA),
    `milestoneReason`, and the tables `names` (row form
    `lensModelNameForm`, year rules) and `relations` (row form
    `lensModelRelationForm` with the rule `modelRelationTargetValid`: a
    model or at least a company, never the model itself). 157 rows
    inserted, 147 moved.
  - Java: `CameraLensModelName`, `CameraLensModelRelation`, enums
    `CameraLensModelNameKind`, `CameraLensModelRelationKind`,
    repositories, `DataFormEntityType` entries, the model's new fields.
    Importer: writer B7. Tests: importer 29; backend new
    `LensModelTextsAndRelationsTest`; UI new `ModelTextsAndRelationsTest`.
    Docs: `domainEntities.md`, `domain-entities.puml`, tutorial,
    framework-vs-app.
- **B6 Done 2026-12-18** (B-Run 2, its last phase).
  - **Dry run:** `companies.yaml` in 211 = stored 211; `brands.yaml` in 1
    = stored 1 (the 36 trade brands are the exporter's skipped list,
    BR); `lens_model.yaml` (producer, brand, builders) in 7,999 = stored
    318 + skipped 7,681 (producer the same, no builder); no hand edit
    (companies and names pinned by sha256 in V0049). Every export
    producer equals photracs' producer; no model names a brand.
  - **Relations: 489 / 43 kinds against the file** (RK, L18.32
    finding): `companies.yaml` holds 312 relations in the 6 target kinds,
    58 rare kinds as `notes` and 11 brand licences in its skipped list,
    381 in all. The gantt files hold 489 relations in 40 German kinds;
    the other 108 link two companies outside the 323 lens makers (e.g.
    Graflex – Century) and were not exported; 2 more are the lerebours
    alias and a relation whose target is a year.
  - **Decided here:**
    - a relation is stored as `company` and `otherCompany`, not as from /
      to: the export's direction was not consistent (Vivitar → Hanimex
      "Hanimex Group buys Vivitar"); the note says who did what; the
      company form shows both tables `relations` and `relationsTo`
      (direction added in B6b, RDR);
    - a new company gets the export name without the bracketed part as
      `name` and the whole as `fullName` (L16, as V0009), its years and
      name history; Polaroid (`new: true`) is in photracs already and
      identical (not made twice); look-alike keys (busch / emil-busch,
      kodak-ag, kodak-pathe, canadian-kodak / kodak, century /
      century-precision-optics, graflex / graf, king / digital-king,
      nitto / nittoh, t-cooke-sons / cooke) were checked: different
      companies. A photracs company's name, full name and years are never
      overwritten;
    - the rare kinds (NH) become lines of a new company `note`
      (varchar(4000)): "<text> (<kind>, <other company>, <year>)"; each
      is also on the review list (RK);
    - brand ownerships keep their certainty and note;
    - builders: a text equal to the company's name is not repeated (56);
      a text-only builder whose text is exactly the name or full name of
      one photracs company is linked to it (49: Fujifilm 14, Mamiya 12,
      Tokina 11, Tomioka 5, Kiron 2, Sigma 2, Schneider-Kreuznach 2,
      Rodenstock 1); the rest stays text (52);
    - "sold under" (`soldUnder`, a brand) is built on the model and its
      form (L18.25), empty: no model in the export names a brand;
    - the Brands list goes into the menu group Companies; company
      relations and builders get no list of their own;
    - relation, ownership and builder `sources` are B12's.
  - **Found:** 10 of the 11 brand licences the exporter left "in
    brands.yaml" were not there; fixed by export v2 (B6b).
  - **Numbers** (both DBs): 449 companies (+123), 861 company names
    (+279); 312 company relations (CONTRACT 134, TAKEOVER 61, PARTNER
    52, MERGER 38, DISTRIBUTION 16, SPIN_OFF 11; PROBABLE 310, GUESSED
    2); 43 companies with a note (60 lines); 1 brand (Voigtländer) with 3
    ownerships (Voigtländer OWNER 1756–1972, Rollei OWNER 1972–1999,
    Cosina LICENCE 1999–); 321 builders on 318 models (company 194,
    company with own text 75, text only 52; 113 Cosina); 0 models sold
    under a brand.
  - **V0049** `V0049__companies_brands_builders.py`: schema (company
    `note`, model `sold_under_id`; tables `company_relation` (kind and
    certainty CHECKs, certainty NOT NULL DEFAULT 'UNKNOWN', table CHECK
    company ≠ other company), `brand` (unique source key),
    `brand_ownership` (kind OWNER / LICENCE), `camera_lens_model_builder`
    (table CHECK company or text)) and the B6 writer.
  - **V0050** `V0050__companies_brands_builders_screens.py`:
    `companyForm` gets `note`, the tables `relations`, `relationsTo` (row
    form `companyRelationForm` with `companyRelationOtherValid`) and
    `brandOwnerships`; list `brands` "Brands" in Companies with
    `brandForm` and `brandOwnershipForm`; `lensModelForm` gets
    `soldUnder` and the table `builders` (row form
    `lensModelBuilderForm` with `modelBuilderCompanyOrTextValid`). 367
    rows inserted, 262 moved.
  - Java: `CompanyRelation`, `Brand`, `BrandOwnership`,
    `CameraLensModelBuilder`, enums `CompanyRelationKind`,
    `BrandOwnershipKind`, repositories, `DataFormEntityType` entries, the
    company `note`, the model `soldUnder`. Importer: writer B6. Tests:
    importer 30; backend new `LensCompaniesAndBrandsTest`; UI new
    `CompaniesAndBrandsTest`. The first UI run failed 34 tests: since the
    Brands list the E2E views reach below the window, and a forced click
    on such a menu node scrolled the semantics DOM; `EntityList.open`
    now wheels the tree first (`FlutterUi.scrollMenuIntoWindow`). Docs:
    `domainEntities.md`, `domain-entities.puml`, tutorial,
    framework-vs-app.
  - **B-Run 2 end** (B1, B2, B7, B6, all 2026-12-18; V0042–V0050):
    dating, mounts, formats and generations, names, texts and model
    relations, companies, relations, the Voigtländer brand and the
    builders are in.
- **B3 Done 2026-12-18** (B-Run 3).
  - **Dry run:** `lens.yaml` versions in 9,252 = stored 9,252 (1,253
    new, 7,999 `/v1` updated); lenses in 14,044 = stored 14,034 +
    skipped 10; `model_wide` in 56 = stored 0 + skipped 56 (all with 2–5
    versions, UF: review list); `converter_factor` in 49 = stored 42 +
    skipped 7. No hand edit (lens and version rows pinned by sha256 in
    V0051), no key collision (the unique lens key is checked over all
    export lenses and the kept old ones, and created again after the
    moves).
  - **Merges and splits against the spec:** **no MV merge** (MV0; spec:
    25 models in 12 groups): the export decided "new design" for all
    twelve groups and links them by SUCCESSOR (B7); nothing is moved or
    deleted. **No `split_from`.** **RANGE** (spec 570 models / 847
    lenses; RG): the export split 113 models (179 old RANGE lenses
    continue as `~<focal>` UNIFOCAL lenses; 747 split lenses in all,
    plus 91 in 9 non-RANGE models such as the Tri-Elmar); 457 models stay
    RANGE (686 lenses, `unknown: [focal_list]`); 39 old RANGE lenses
    become UNKNOWN. **Unknown mount:** the export finds no real mount for
    any of the 666; all stay, 135 new ones join them (801). The 15 old
    lenses of the exporter's skipped list (Hasselblad F, Rollei SLX / PQ
    on Shutter, Hologon on Contarex, IX-Nikkor) keep their old key and
    version.
  - **Decided here** (details in L18.33: MV0, RG, YK, TC, CVF, AS, OC,
    PN, RD, SO, LE, MDG):
    - a lens with `replaces` is that photracs row, updated in place with
      its new key and a `source_key_history` row (RP; 11,281); no lens is
      deleted;
    - the 10 export lenses on Fixed of a version that also has a Rollei
      SLX / 6000 lens are V0024's deleted duplicates: skipped (RD);
    - the 201 new lenses on the Shutter mount get the one UNKNOWN
      shutter option (SO); B4 replaces it;
    - the long end is stored only for VARIOFOCAL and RANGE (LE); 30
      UNIFOCAL / UNKNOWN export lenses with a second aperture are listed;
    - 141 lenses lose their old photracs focal because the export gives
      UNKNOWN without a focal (listed, INFO);
    - the model dating is not changed to the span of the versions (YK);
      the 682 models where the two differ are listed;
    - a version `to` with circa (32) keeps its years, "End year c.
      <year>." goes into the dating reason (TC);
    - converter factors above 10 (7) are focal lengths, not stored; the
      factor only on lens type CONVERTER (CVF);
    - the Goerz "Stolze system" scale is RELATIVE_EXPOSURE (AS);
    - an order code is a name of kind CODE with its version (OC, VT);
      the price when new takes `country` as `market`, its source waits
      for B12 (PN); the record certainty of a version or lens is not
      stored;
    - filter systems, lens hoods and focus drives get the menu group
      "Master data" before Cameras (MDG);
    - G10: the export has no lens years: the lens dating stays empty.
  - **Numbers** (both DBs): 7,999 models, 9,252 versions (910 models
    with more than one; 1,746 version names, 5,565 notes), 14,049 lenses
    (UNIFOCAL 8,985, VARIOFOCAL 3,272, RANGE 686, UNKNOWN 1,106; 363 on
    the new Fuji mounts; 626 on a real generation; mount certainty SURE
    12,342, PROBABLE 906, UNKNOWN 801); 81 filter systems on 4,170
    version rows (SCREW_IN 4,037 incl. 89 "filter kind not given",
    DROP_IN 75, REAR 33, SLIP_ON 10, FRONT 6, SERIES 5, BUILT_IN 4; 37
    unreadable values listed); 1,125 lens hoods on 1,719 versions; 8
    focus drives; aperture mechanisms on 3,221 lenses; 1,214 lens notes
    (COATING 561, FINISH 387, EDITION 266); 568 order codes; 62 prices
    when new; 42 converter factors; 826 shutter options; 11,281 key
    history rows.
  - **V0051** `V0051__versions_lenses_facts.py`: schema (version facts
    and `hood_id`; lens `aperture_mechanism` NOT NULL DEFAULT 'UNKNOWN'
    with CHECK, `focus_drive_id`, `stabilised`, `often_sold_as_kit` NOT
    NULL DEFAULT 0; model `converter_factor`; name `version_id`; tables
    `filter_system`, `camera_lens_version_filter_system`, `lens_hood`,
    `focus_drive`, `camera_lens_note`, `camera_lens_price`) and the B3
    writer on `lens.yaml` and `lens_model.yaml`.
  - **V0052** `V0052__version_lens_fact_screens.py`: `lensVersionForm`
    gets the facts (weightG … smallestAperture, apertureScale, hood) and
    the tables `filters`, `orderCodes` and `pricesNew` (with
    `lensPriceYearValid`); `lensForm` gets apertureMechanism (mandatory),
    focusDrive, stabilised, oftenSoldAsKit and the table `notes`;
    `lensModelForm` gets `converterFactor`, shown only for lens type
    CONVERTER (snippet `modelIsConverter`); group `grpMasterData`
    "Master data" with `filterSystems`, `lensHoods`, `focusDrives`. 409
    rows inserted, 205 moved.
  - Java: `FilterSystem`, `CameraLensVersionFilterSystem`, `LensHood`,
    `FocusDrive`, `CameraLensNote`, `CameraLensPrice`, enums
    `FilterSystemKind`, `ApertureMechanism`, `ApertureScale`,
    `CameraLensNoteKind`, repositories, `DataFormEntityType` entries; the
    version and lens facts, the model `converterFactor`, the name
    `version` (model and kind CODE set from the version on save).
    Importer: writer B3 (the RL maps; the lens key index dropped and
    restored around the moves). Tests: importer 31; backend new
    `LensVersionsAndFactsTest`; UI new `LensVersionsAndFactsTest`;
    `EntityForm.save` wheels the save button into the window first. Docs:
    `domainEntities.md`, `domain-entities.puml`, tutorial,
    framework-vs-app.
- **B4 Done 2026-12-18** (B-Run 3).
  - **Dry run:** `shutters.yaml` in 6 = stored 6, sizes 25 = stored 25;
    `lens.yaml` lenses with `shutter_options` in 816 = stored 212 +
    skipped 604 (they already hold what the export gives: the unknown
    size, UNKNOWN). No hand edit (the 625 options of track A unchanged,
    the 201 of B3 the SO placeholder).
  - **Decided here** (SHO in L18.33): a lens whose options are still the
    one UNKNOWN option gets the export's options in their order, the
    first **in place of** that row (its id stays); any other state is a
    hand edit, listed (IA); `size: unknown` is the shared size
    `shutter:unknown:unknown` (US) with the export's certainty (113
    lenses PROBABLE); every export shutter's size "unknown"
    (`shutter:<slug>:unknown`) is imported (the collection names them,
    B13); the three producers get the shutter-producer role without
    years; the shutter record certainty and note are not stored; the 10
    Shutter lenses of the exporter's skipped list keep their unknown
    option.
  - **Against the spec:** SR's "about 400 after B4" does not hold: the
    export names a shutter for only 99 of the 826 Shutter lenses; 731
    options stay on the unknown size (614 UNKNOWN, 117 PROBABLE).
  - **Numbers** (both DBs): 7 shutters (Compound 1902, Compur 1912,
    Synchro-Compur 1951 of Friedrich Deckel; Copal of Copal; Ibso 1912,
    Prontor-S 1951 of Alfred Gauthier; unknown), 4 shutter-producer
    roles, 26 sizes (3 Copal sizes with cell thread, 7 "unknown"); 833
    options on the 826 Shutter lenses (822 with one, 1 with two, 3 with
    three): Copal 0 45, Copal 3 27, Copal 1 23, Compound III 3,
    Synchro-Compur 1 3, Synchro-Compur 0 1, unknown 731; no years.
  - **V0053** `V0053__shutter_options.py` (data only, no screen change:
    A4b's screens show the rows): the B4 writer on `shutters.yaml` and
    `lens.yaml`. Importer: writer B4. No Java, Flutter or
    `test-config.sql` change. Tests: importer 32; backend
    `LensShuttersTest`, `LensShutterScreensTest`; UI `ShutterScreensTest`
    (lens 2061 "Color-Heliar 105 mm f/3.5"; it chooses "Compur · 1", as
    "unknown · unknown" is below the window in the list of 26 sizes).
- **B6b Done 2026-12-18** (B-Run 3, after B4; corrected export files v2
  of `companies.yaml` and `brands.yaml`).
  - **Export v2** (knowhowAi, 2026-12-18; DELIVERY-v2.md): only the two
    files change. Copied into
    `cyrodracs/tools/importer/exports/full-2026-12-18-v2/` with its own
    `SHA256SUMS`; `full-2026-12-18/` keeps the v1 files, so V0049's
    checksum check stays valid. New in v2: the field
    `relation_direction` (the record holding a relation is the acting
    party: TAKEOVER buyer → bought, SPIN_OFF parent → new firm, CONTRACT
    client → builder, DISTRIBUTION distributor → maker; MERGER and
    PARTNER without direction), 85 relations turned round, identical
    duplicates dropped, the 6 rebadging relations as CONTRACT client →
    builder, the four brands v1 left out.
  - **Dry run:** `companies.yaml` in 215 = stored 99 + skipped 116,
    `brands.yaml` in 5 = stored 4 + skipped 1 (Voigtländer the same). No
    hand edit: companies, names, relations, brands and ownerships exactly
    as V0049 left them (pinned by sha256 in V0054).
  - **Decided here** (RDR in L18.33): the direction is the order of the
    two companies plus the flag `company_relation.directed`; a relation
    v2 holds the other way round is turned round in place; 5 relations
    v1 held from both sides (Agfa / Franka 1965, Agfa / Chinon 1980,
    Gundlach / Manhattan 1902, Ricoh / Pentax 2011, Rollei / Voigtländer
    1972) keep one row, the other's different note (3) appended with "
    · "; 10 MERGER / PARTNER relations v2 still holds from both sides
    (e.g. Konica / Minolta 2003, Olympus / Panasonic 2008) are stored as
    given, to merge by hand or in knowhowAi; the brand note (Miranda) goes
    into `brand.note`; `maker:emil-busch` has no v2 record (its relation
    is now held by Carl Zeiss Jena, turned round) and stays (a photracs
    company from before B6, id 76).
  - **Numbers** (both DBs): 454 companies (+5: Bell International Corp.,
    JK Imaging, MiNT Camera, Pho-Tak Corp. / United States Camera Corp.
    (`maker:usc`), Wittnauer), 867 company names (+6); 313 relations
    (CONTRACT 138, TAKEOVER 58, PARTNER 52, MERGER 38, DISTRIBUTION 16,
    SPIN_OFF 11): 227 the same way round, 80 turned round, 6 new
    (Wittnauer → Braun 1957, Sears → USC 1957, Kmart → Ricoh 1967, Kmart
    → Petri 1974, Bell International → Kowa 1959, Promaster → Chinon
    1978), 5 removed; 223 directed; 5 brands with 10 ownerships:
    Voigtländer (3), Contax (Carl Zeiss OWNER 1974–, Yashica LICENCE
    1974–1983), Kodak (Kodak OWNER 1892–, JK Imaging LICENCE 2013–),
    Miranda (Orion / Miranda OWNER 1957–1976, the Dixons / Cosina use as
    note), Rollei (Rollei OWNER 1920–, MiNT LICENCE 2024–). The 10 brand
    licences B6 listed as missing are now in: 4 as brands, 6 as
    rebadging relations.
  - **V0054** `V0054__company_relation_direction_and_brands.py`: schema
    (`company_relation.directed`) and the B6 writer on the two v2 files.
  - **V0055** `V0055__company_relation_direction_screens.py`:
    `companyRelationForm` gets `directed` (CHECKBOX) after
    `otherCompany`; both relation tables of `companyForm` get the column
    Directed. 10 rows inserted, 45 moved.
  - Java: `CompanyRelation.directed`. Importer: B6 writer in export v2
    mode (`store.place_company_relation`, `DIRECTED_RELATION_KINDS`,
    `_relations_not_in_v2`); field map: `relation_direction` and the
    brand `note` to B6. Tests: importer 33; backend
    `LensCompaniesAndBrandsTest`; UI `CompaniesAndBrandsTest`. Docs:
    `domainEntities.md`, `domain-entities.puml`.
  - **B-Run 3 end** (B3, B4, B6b, all 2026-12-18; V0051–V0055):
    versions, lenses, lens facts, shutters and shutter options, and the
    corrected companies and brands with directed relations are in.
- **B8 Done 2026-12-18** (B-Run 4, its first phase).
  - **Dry run:** `construction_types.yaml` 53 = stored 53,
    `patents.yaml` 1,244 = 1,244, `constructions.yaml` 5,276 = 5,276,
    `lens_model.yaml` (`construction_type`) 53 = 53, `refuted_links` 56
    = 56, photracs models (EG / NH) 4,960 = 4,960; no hand edit (model
    counts and notes pinned by sha256 in V0056). The 212 `bauart_lines`
    are B10's. **Spec numbers against the export:** the spec's 1,637
    patents and 1,755 designs were counted in the sources before the
    export merged them: the export gives 1,244 patents (69 written twice
    merged, XF P5; 56 added because a source cites them) and 1,347
    designs (43 merged several design ids) plus 3,929 bare constructions
    it made from the catalogue counts; imported as the files give them.
  - **Decided here** (CN, CTY, DSG, EVD, DTX, NHD, RFN in L18.33): a
    construction's `name` is its design id; the model-level
    `construction_type` types the model's own construction where it has
    none (GUESSED, 36), or a bare construction for it (6); the designer
    is the export's person text; the link `evidence` (1,445) waits for
    B12; a model with counts, a type or a real design text but no own
    construction gets `construction:bare:<catalogue id>` (EG: 60 with
    counts, 79 with only a design text, 6 with only a type); the 93 real
    design texts go into the note of the model's own construction(s) as
    "Old photracs design text: …" (85 constructions), "n/?" (65) and
    "unknown" (69) go; the 22 models whose counts differ from all their
    own constructions keep their old numbers in the note of their links
    ("Old photracs counts of the model: 6/5", 24 links); refuted links
    (PC) become "Refuted construction <name> (<evidence>)" in the model
    note (41 models).
  - **NH comparison** (the 22, on the review list with the 389 exporter
    conflicts of `lens_model.yaml` and the 828 of `constructions.yaml`):
    e.g. AF Nikkor 50 mm f/1.8 6/5 against the patent example 5/5; Canon
    EF 400 mm f/2.8L IS III 17/13 against `us20180095255_example02p` 7/3
    (a partial example, to check in knowhowAi); Nikkor-H Auto 300 mm
    f/2.8 6/5 against 11/8; 5 models had no group count (Orestegor 200 /
    300 / 500, Tele-Iscaron 135, Lithagon 35). The spec's example 2361
    Elmarit-R 35 mm is 7/6 on both sides now (`fr1471493_example01p`).
  - **Numbers** (both DBs): 53 construction types (47 with a parent), 8
    features, 1,244 patents (261 with a kind code), 5,421 constructions
    (1,347 designs, 3,929 bare of the export, 145 bare for photracs
    models; type PROBABLE 1,141, GUESSED 243 + 36 + 6; 115 with a
    designer), 737 feature links (ASPHERICAL 503, ED 169,
    INTERNAL_FOCUSING 65), 1,276 patent links (289 with an example
    number), 5,633 model links (OWN_DESIGN 5,424, TYPE_EXAMPLE 209).
  - **V0056** `V0056__constructions_types_patents.py`: schema (seven
    tables with the type-certainty, kind and certainty CHECKs, unique
    source keys and pairs, the eight features of VL seeded) and the B8
    writer on the four files.
  - **V0057** `V0057__construction_screens.py`: `lensModelForm` loses
    `elements`, `groups`, `design` and gets the GRID `constructions`
    (counts as read-only columns of the construction, NH); the rules
    lensModelElementsValid / lensModelGroupsValid become
    constructionElementsValid / constructionGroupsValid; forms
    `constructionForm` (tables features, patents with example, models
    read-only), `constructionTypeForm` (parent, fromYear with
    constructionTypeFromYearValid), `patentForm`, `lensFeatureForm`;
    menu group Construction after Companies (Constructions, Construction
    Types, Patents; UN) and Lens Features in Master data. 417 rows
    inserted, 16 deleted, 73 moved.
  - **V0058** `V0058__drop_model_counts_and_design.py` (NH contract, as
    V0034): asserts that nothing is lost (every model with counts has an
    own construction, 4,839 hold its counts, the 22 others keep theirs
    in every own link note; the 227 design texts are 65 "n/?", 69
    "unknown" and 93 in a construction note), then drops
    `element_count`, `group_count`, `elements_groups` (22 columns left).
  - Java: `CameraLensConstruction`, `CameraLensConstructionType`,
    `CameraLensFeature`, `CameraLensConstructionFeature`, `Patent`,
    `CameraLensConstructionPatent`, `CameraLensModelConstruction`, enum
    `CameraLensModelConstructionKind`, repositories,
    `DataFormEntityType` entries; `CameraLensModel` without `elements`,
    `groups`, `design`. Importer: writer B8; the CLI refuses `--write
    B8` before V0056. test-config: `e2eVDesign` binds `datingReason`.
    Tests: importer 34; backend new `LensConstructionsTest`; UI new
    `ConstructionsTest`; the menu grew past the window, so testkit
    `FlutterUi.menuNode` scrolls the menu down to a node.
- **B9 Done 2026-12-18** (B-Run 4, its second phase; SUD, SUM, SUV in
  L18.33).
  - **Where the data is:** the full export carries **no** setup data.
    It is in the knowhowAi patents DB `lenses.sqlite` (37,105 surfaces,
    11,561 aspheric coefficients, 2,906 zoom positions, 11,541 gaps),
    whose copy `cyrodracs/tools/migrations/lenses/lenses.sqlite` is in
    git since V0009 and byte-identical to knowhowAi's (sha256
    `876ece5e…`). The export's construction keys are the design ids of
    that DB (CN), so B9 copies by design id (L18.18: "photracs can do
    itself").
  - **Dry run:** `lenses.sqlite design` in 1,755 = stored 1,347 + skipped
    408: 360 designs the export left out (no model link) and 48 the
    export merged into another design (`merged_design_ids`; 42 with other
    surfaces). No hand edit possible (new tables; constructions pinned by
    sha256).
  - **Decided here:** the source is the sha-pinned `lenses.sqlite`; a
    merged design keeps only the setup of the design that names the
    construction; the design-level values (focal length, aperture,
    field, back focus, conic convention, German check notes) are not
    stored (LS: "no calculation results").
  - **Numbers** (both DBs): 28,733 surfaces, 9,391 aspheric
    coefficients, 2,356 zoom positions, 9,430 gaps on the 1,347 design
    constructions (519 with aspheric coefficients, 755 with zoom
    positions); bare constructions have none. Every construction has as
    many surfaces as its design.
  - **V0059** `V0059__lens_setup_data.py`: schema
    (`camera_lens_surface` with surface_index, radius, thickness, nd,
    vd, semi_diameter, stop and mirror NOT NULL DEFAULT 0, conic, extra;
    `camera_lens_aspheric_coefficient` with surface, power, coefficient;
    `camera_lens_zoom_position` with position, focal, back_focus,
    f_number; `camera_lens_zoom_gap` with zoom position, surface_index,
    distance; each with its unique pair) and the B9 writer.
  - **V0060** `V0060__lens_setup_screens.py`: `constructionForm` gets the
    GRIDs `surfaces` (row form `constructionSurfaceForm` with the GRID
    `asphericCoefficients`) and `zoomPositions` (row form
    `zoomPositionForm` with the GRID `gaps`); no list of their own. 249
    rows inserted.
  - Java: `CameraLensSurface`, `CameraLensAsphericCoefficient`,
    `CameraLensZoomPosition`, `CameraLensZoomGap`, repositories,
    `DataFormEntityType` entries. Importer: writer B9, CLI option
    `--setup` (warns when the file is not the pinned one). Tests:
    importer 35; backend new `LensSetupDataTest`; UI new `LensSetupTest`;
    `WalkThroughTest` hints for the four unique numbers (its default 1
    collided with an imported row).
- **B10 Done 2026-12-18** (B-Run 4, its last phase and the end of the
  autonomous run; LNP, LNS, LNB in L18.33; Q2 applied).
  - **Dry run:** `lines.yaml` in 382 = stored 382 (Q2: what the file
    gives; the spec's 573 lines and 143 `system` lines were counted in
    the sources before the export sorted them), `system_lines` 143 =
    143 placed. No hand edit possible (new tables; models pinned by
    sha256); no lens-producer role had to be created.
  - **Decided here:** a member whose model has another producer than the
    line is stored and listed (6, LNP); the `system_lines` need no row:
    34 are lines of the file (28 SYSTEM, 6 SERIES), 104 point to a mount
    and 5 to a Nikon F generation (Pre-AI, AI, AI-S, AF, AF-D; LNS, XF P3); the 212 bauart lines are
    no lines (LNB, ML); the 46 line rules give nothing (LKD); the line's
    record certainty is not stored.
  - **Numbers** (both DBs): 382 lines (224 SERIES, 130 GROUP, 28 SYSTEM)
    of 66 producers, 220 with a GROUP parent of the same producer (GROUP
    lines have no parent and no members), 251 with a from year, none with
    a to year; 3,154 members, 2,517 models in a line (340 in more than
    one).
  - **V0061** `V0061__lens_lines.py`: schema (`camera_lens_line` with
    name, producer, kind CHECK SERIES / SYSTEM / GROUP, parent,
    from_year, to_year, note, source_key; `camera_lens_line_member` with
    the unique pair line / model) and the B10 writer on `lines.yaml` and
    `construction_types.yaml`.
  - **V0062** `V0062__lens_line_screens.py`: list `lensLines` "Lens
    Lines" in Lenses after Lens Models; form `lensLineForm` (year rules
    lensLineFromYearValid / lensLineToYearValid; tables `members` and
    `lines`, the lines of a group, read-only); the model form gets the
    table `lines` after `constructions` (L18.25). 162 rows inserted, 70
    moved.
  - Java: `CameraLensLine`, `CameraLensLineMember`, enum
    `CameraLensLineKind`, repositories, `DataFormEntityType` entries.
    Importer: writer B10. Tests: importer 36; backend new
    `LensLinesTest`; UI new `LensLinesTest`; testkit `FlutterUi.menuNode`
    also scrolls up (once scrolled to its end, Flutter drops the nodes at
    the top). Checks at the end: importer 36, backend 412 (1 skipped),
    Flutter 89, UI 162 of 162.
  - **B-Run 4 end** (B8, B9, B10, all 2026-12-18; V0056–V0062):
    constructions, types, features and patents, the lens setup data and
    the lens lines are in; this ends the autonomous run of track B (AU =
    B). **Open for the user:** the 22 differing model counts (NH
    comparison), the 48 merged designs whose own setup is not copied
    (SUM), the 6 members of another producer (LNP), the 682 models whose
    dating is not the span of their versions (YK), the 10 MERGER /
    PARTNER pairs held from both sides (B6b), the Apo-Summicron-R 90
    SUCCESSOR (B7), the 5 lower-bound models (B1), the `$3,9955` price
    (PX); next are B11–B13 with
    their topics (L18.1 status).
- **Order in track B** (corrected by review 11 F6): B0 first, then B5
  (small, visible; needs no export file, XF P6); with the full export
  B1, B2, B7 and B6; then B3 (needs B1 for the new models and B2 for the
  mounts and generations its lens keys name) and B4; then B8 → B9 /
  B10; B11 after the cameras topic, B12 after the framework concept,
  B13 after B3 and B12. Decisions NX / OR: lens phases first, the
  separation later.

**Run layout** (decision Layout, round 108; parley topic
`lens-model-update`, section "Implementation layout"). Every user
action is pulled to a run boundary: visual choices (mock-ups), sending
R1 and relaying the other Claude's answers, the commit and push words,
and looking at visible results. **T0** (before Run 1, no code): Claude
finished R1, the user sent it and approved the layout. Runs of track A:
1 Foundations (R0, P1, A0, then the two mock-ups), 2 Mounts, area,
certainty (A1a, A1b, A2a), 3 Model dating (pre-check of the R1 answer,
A2b, A2c, A2d), 4 Versions, generations, lens key (A3a-1, A3a-2,
A3b-1), 5 Focal to the lens, contracts, shutters (A3b-2, A3c-1, A3c-2,
A4a, A4b); each ended with a touch point (T1–T5) where the user looked
at the visible result and chose the mock-ups (T1). Track B ran after Run 5 (the numbers V0022–V0037 belong
to track A), in B-Runs with a gate each:

| B-Run | Phases | Gate (before the run) |
|---|---|---|
| 1 | B0 importer (built on the pilot; the pilot import only on a DB copy, PL), B5 market prices | pilot sample received and reviewed; RP, IA (L18.32) |
| 2 | B1, B2 (kind NOT NULL at its end, MKN), B7 (LN), B6 | full export received; BR |
| 3 | B3 (MV), B4 | RF11 lists (RL) |
| 4 | B8, B9, B10 (no LK, LKD) | Q2; NH |
| later | B11 (after the cameras topic), B12 (after the framework record link), B13 (after B3 and B12, with the camera-key step) | other topics |

- **Every phase** does the fixed steps above (BK, dry run, both DBs,
  `./mvnw test`, `flutter test` if Flutter changed, `run.sh`, docs
  `build` and `check`, the snapshot line, findings, backend restart,
  herald `info`). A run ends with herald `done`, "ready to look".
- **Commits (decision CO, round 108):** the run's phases are ticked
  with the commit rule "commits itself" (`parley.sh phase <id>
  commit-rule self`). Pressing Start for a run is the user's word for
  the commits of exactly that run's phases. Each phase commits locally,
  one commit per phase and repo (IB), only when all its checks are
  green; a red check means no commit, and the run stops at the previous
  safe point. **Push** stays a separate word, after the user has looked
  at the run result. A problem found when looking gets a fix phase on
  top (no history rewrite). Committing per phase is needed because the
  snapshot DB changes in every phase.
- **Safe stops:** a stop point is any phase boundary after the phase
  has committed and the backend is restarted. Before each phase Claude
  checks the usage and starts it only if the session has more left
  than the phase needs plus a margin (about 25 % left for phases of 2 h
  or more, 15 % for smaller ones; never below the 10 % stop). It never
  stops inside a phase on purpose; if a limit still hits, the rollback
  above applies and the phase restarts cleanly in the next session.
- **Working on alone in track B** (decisions AU = B and PU = B, rounds
  121 / 125, L18.32): Claude decides new questions by its
  recommendation (recorded in this spec, the user can overrule them),
  starts the full export of all makers by itself if the pilot import is
  clean, and runs to the end of B-Run 4 under the usage rule. Push stays
  on the user's word.
- `ItemPrice` is not in track B: it is its own later topic (IP).

### L18.20 Open points

Open questions of the topic. Points marked **decided: ID** were
answered in rounds 72–75 (L18.23), 76–77 (L18.24), 79–86 (L18.26),
90–93 (L18.28), 97–99 (L18.29), 100–106 (L18.30), 108 (L18.31), 119
(L18.32) or under AU (L18.33); they are kept in one line each so that
references stay readable. Everything else is still open.

**Still open:**

- **NX** — next steps (below);
- **Q2** — decided 2026-12-18 (L18.33): the full export's count rules;
- **the rest of RF11** — the real mount for the 666 Unknown-mount
  lenses: the full export found none (B3: all stay, 801 on the Unknown
  mount now), so it stays open as data work. The lists for aperture
  mechanism, focus drive and filter system are decided (RL, L18.33).
  Settled in rounds 97–99: the area in the lens key (XP), the `system`
  lines (XF P3), the patent keys (XF P5) and the market prices (XF P6,
  read directly);
- **form key check on an edit** — **done 2026-12-18 (LB1)**: the key
  check counts without flushing, an edit onto another lens's key gives
  "Duplicate: …" (`gridElement.md` G9.8.1);
- **the read-only relay `company` stays empty after a focal kind
  change** — **done 2026-12-18 (LB2)**: read-only dependents keep their
  value until the evaluation answers, answers are numbered
  (`expressions.md` E3.5); the screen had shown the value, only its text
  node (what the UI test and screen readers read) was empty;
- **delete in the model's read-only lens overview** — **done 2026-12-18
  (LB3, LQ1, LQ3)**: `Editable` false makes a table read-only
  (`gridElement.md` G9.8.4; V0065 for the model's lenses, the
  construction's models, the line group's lines);
- **pending rows of a hidden table** — **done 2026-12-18 (LB4)**: a
  hidden table drops its unsaved rows on save (`gridElement.md` G9.8.2);
  with LB5 a table visible while it has rows disappears when its last row
  is deleted (G9.8.3), and LB6 (V0066) adds the read-only table
  `relationsTo` to the model form.
- **lists for the user from track B** (L18.19, B-Run 4 end): YK (682
  models whose dating is not the span of their versions), the 10 MERGER
  / PARTNER pairs held from both sides (B6b), the NH comparison (22
  models), SUM (48 merged designs), LNP (6 members of another
  producer), the Apo-Summicron-R 90 SUCCESSOR (B7), the 5 lower-bound
  models (B1), the price `$3,9955` (PX);
- **version select after A3c-2** — **decided: VS** (round 106): no "+"
  on the `lenses` list; a new lens is added in its version's lens table.
  A version select with a computed caption may come later with CW51B
  I4;
- **smaller points of review 9** — **decided in round 108** (L18.31):
  LK never applies → **LKD**; mount kind NOT NULL after B2 → **MKN**;
  when `ItemPrice` is built → **IP**; where the 2,316 source notes go →
  **LN**;
- **review 7's track B points** — how B0 stores `replaces`, one import
  per area against the phases, the brand rule for the 36 trade brands,
  values with no home: **decided: RP, IA, BR, NH** (round 119, L18.32);
- **NX — next steps.** The phase plan, its order (IO) and the run
  layout (round 108) are decided (L18.19). Started with T0 and R0 on
  2026-12-17; track A and B0–B10 are done. What remains: B11–B13 with
  their topics (L18.1) and the points above.

**Contradictions found, to be decided** (review 5). All decided:

- **Q1 Serial number ranges: per maker or per model / line.** **Decided:
  SN** (company required, model or line optional, reference points and
  method TABLE / LINEAR; L18.11, L18.15). SF had said model or line,
  IT per maker; real data is mostly company-wide with interpolation
  (e.g. knowhowAi `markings.yaml`: "Goerz-Stützpunkte 30.000 = 1896,
  100.000 = 1900, linear").
- **Q2 Number of series lines: 219 or 218.** **Decided by Claude under
  AU (2026-12-18, L18.33 Q2): the export decides** (224 SERIES lines in
  `lines.yaml`). L18.11 (review 3) said 219, the L18.18 table 218.
- **Q3 One order code, filter and hood per version, but the spec's own
  example has two.** **Decided: VT** (order codes as names of kind CODE
  on the version, the filter as a list; no "built-in" hood choice, the
  built-in hood is a version note, VNO).
- **Q4 Smallest aperture: lens or version.** **Decided: AN**
  (`largestApertureWide` / `largestApertureTele` on the lens,
  `smallestAperture` and an optional aperture scale on the version; the
  old model names `aperture_min` / `aperture_max` read as opposites).
- **Q5 Years on three levels.** **Decided: YL** (version and lens years
  are the facts, model years the span of the versions; L18.5, L18.12).
  Example: Elmarit-R 35 mm f/2.8 versions 1964–74, 1974–79, 1979–96
  against the cam generations 1-cam 1964–68 … ROM from 1996: every lens
  year would be an intersection, so lens years are stored only when a
  source gives them.
- **Q6 Line kinds without a target.** **Decided: LK**, *superseded by
  LKD* (round 108: the kinds tele 20, enlarger 11, special 7, converter
  6, wide 1, macro 1 exist only as rule filters; nothing is set).
- **Q7 Year ranges now or with the export.** **Decided: YI** (the 1,691
  ranges are already structured in the source, `year_min` /
  `year_max`, so they came in phase A2b, not with the export; replaces
  YR).

**Findings of review 6** (L18.19 refers to them as RFn). All decided
except the rest of RF11 (above):

- **RF1 Key collisions on the Unknown mount** (2614, 5476, 7438 would
  collide on model + mount): **decided: UC** (merge), **replaced by
  UA** in round 86 (the area is part of the lens key, no merge).
- **RF2 Application area: one value per model does not fit** (31 of 34
  Cine and 30 of 55 Enlarger models also have lenses on other mounts):
  **decided: AA** (on the lens).
- **RF3 Lens type ENLARGER against application area ENLARGER:**
  **decided: EK** (ENLARGER stays a lens type).
- **RF4 Mount "Projection/lantern"** (4 lenses): **decided: PJ**
  (deleted, lenses to the Unknown mount).
- **RF5 Certainty of lenses moved to the Unknown mount:** **decided:
  UM** (UNKNOWN; refined by IU).
- **RF6 Lens → version only, or keep `model_id`?** **Decided: LV**
  (expand-contract in two steps).
- **RF7 Years with one version per model:** **decided: YL** (copy),
  *superseded by VY* (the version years stay empty in A3a).
- **RF8 Unknown shutter rows (US):** **decided: SR** (one option row
  per Shutter lens; *corrected*: 625 in A4a, and B4 left 731 of 826 on
  the unknown size, SHO).
- **RF9 Which cameras come in for FG:** **decided: CM** (with CS:
  cameras get their own later topic; B11 waits for it).
- **RF10 Small:** **decided: SM** for the kinds of Visoflex, Mamiya C,
  Ricoh GXR (X-Mount *superseded by XM*: deleted); the rest (is
  UNKNOWN hidden in the pickers like FIXED?) **decided: UP** (nothing
  hidden).
- **RF11 Export format details** needed before the import: **decided**
  the version, lens and camera keys (KS), the application area (AA,
  VL), the value lists (VL), the area spelling in the lens key (XP),
  the Unknown mount key (XU), the item keys (XI), the `system` lines,
  patent keys and market prices (XF), the three lists (RL). **Still
  open:** the real mount for the Unknown-mount lenses (above). The
  fields of `cameras.yaml` move to the later cameras topic (CS, CM).

**Gaps found by the implementation review** (2026-12-16, rounds 90–93).
The review checked L18.19 against the real code and both databases;
each gap is handled in the phase named (L18.19):

- **Gap 1, small mount kinds:** Visoflex, Mamiya C and Ricoh GXR are
  OTHER today, X-Mount NULL, so A1 could not finish on today's data.
  Handled in A1a: without a kind until B2, the CHECK allows NULL (IK).
- **Gap 2, certainty counts:** the mapping counts were from before A1.
  Handled in A2a with the counts after A1a (L18.18, IU).
- **Gap 3, mount form:** the "mount kind dropdown" assumed a field the
  mount form does not have. Handled in A1b (new elements and columns).
- **Gap 4, test-config:** `test-config.sql` binds model fields and calls
  model getters, also for the backend tests. Handled in P1 (guard over
  its expressions too) and in every A2 / A3 phase.
- **Gap 5, pinned tests:** more tests pin the moving fields than L18.18
  lists (menu order, `doubtful` column, caption with year, option
  lists, focal getters). Handled per phase (tests in each block).
- **Gap 6, model paths:** A3c has more `model` paths than the 13 (a
  parent reference, a data binding, a template, test-config), and the
  parent reference cannot become a path. Handled in A3c (IL; since
  round 99 in A3c-2).
- **Gap 7, model caption:** dropping the model's `year` breaks the
  caption and its sort. Handled in A2c.
- **Gap 8, index on `model_id`:** DROP COLUMN fails while an index holds
  it. Handled in A3c (indexes first; since round 99 in A3c-2).
- **Gap 9, entity constraint:** `CameraLens` still declares the old
  unique constraint. Handled in A1a.
- **Gap 10, NULLs in unique indexes:** a UI-made lens without mount,
  area or generation bypasses the key. Handled in A1b and A3a-2
  (mandatory rows), A3b-1 (`ifnull`) and A1a (Java default CAMERA).
- **Gap 11, row order:** new elements in the middle need `Db.move`.
  Handled in every script (copy of V0019's helper).
- **Gap 12, camera lists in the menu:** UN's 7 groups had no place for
  them. Handled in A0 (IC).
- **Gap 13, GraphQL schema:** `CameraLensMount` is a GraphQL type.
  Handled in A1a (regenerate) and B2 (check new mount fields).
- **Gap 14, shared script helper:** outside the ledger checksum.
  Handled by copying the helper into each script (replaces R4).
- **Gap 15, shutter count:** 625 option rows, not "about 400". Handled
  in A4a (L18.8 corrected).
- **Gap 16, meaning of `year_min` / `year_max`:** handled in A2b (from
  earliest / from latest, IB) and asked in R1.
- **Gap 17, Java and DB order:** a removed enum constant or dropped
  column must not meet old code. Handled in every phase (code, both
  DBs and snapshot together).
- **Gap 18, docs registrations:** `descriptions.yaml` and the enum lists
  in two guide pages. Handled in each entity phase (A1a, A2a, A3a-1,
  A4a).
- **Gap 19, new records:** a new model, mount or lens has no version or
  "unknown" generation. Handled in A3a-2 (required selects, IB).
- **Gap 20, importer:** R7 cannot be tested without the sample. Handled
  as B0 (IB).
- **Gap 21, lens dating fields:** would stay empty in A2. Handled in B1
  (IB).

**Gaps found by reviews 7 and 8** (2026-12-16, rounds 97–99). Review 7
read the whole of L18, review 8 checked L18.19 against the code, the
test config and both databases. Each gap is handled where named:

- **Enlarger lenses got CAMERA:** A1a set the area only from the mount.
  Handled in A1a (EA).
- **Mamiya C "if needed":** a script needs one answer. Handled in A1a
  (MCK: no kind).
- **X-Mount had no source key** for its generation key. Handled in A1a
  (XM: deleted).
- **Versions without a label:** handled by VN (optional name, computed
  label) in A3a-1 and A3a-2.
- **Two editable copies of the same years** on model and version:
  handled by VY (version years empty in A3a).
- **NULL certainty and area on new records:** handled by ND2 (A1a,
  A1b, A2a).
- **Model focal text, not mapped and not dropped:** handled by FT
  (A3c-1).
- **A running dev backend with devtools:** handled by BK (step 0 of
  every phase).
- **A3b-1 counts from before A1a** (UNIFOCAL 6,808 → 6,793): handled in
  A3b-1.
- **A0 test helper and group codes, Db.move not needed:** handled in A0.
- **UNKNOWN certainty cannot be stored in A1a:** handled in A1a (empty)
  and A2a.
- **Pinned tests missing** in A1a, A2c, A3a-2, A3b-2 and A3c: added to
  the phase blocks; A1a also moves the X-Mount test fixtures.
- **A3c too big, Java steps missing:** split into A3c-1 and A3c-2.
- **P1 safety net gaps** (a known warning, wrong entity casts,
  `ddl-auto=update`): handled in P1 (allow-list, rule run, schema-drift
  test).
- **decided: RP, IA, BR, NH** (round 119, L18.32): review 7's track B
  points that round 106 did not settle: how B0 stores `replaces` (RP),
  one import per area against the phases (IA), the brand rule for the 36
  trade brands (BR), values with no home (e.g. the model's element /
  group counts next to the bare constructions, NH). Settled in
  round 106: the version select (VS), the meaning of `/v1` for merged
  models (MV), the key of a split model (`split_from`, L18.18).

**Gaps found by the final reviews 9 and 10** (2026-12-17, rounds
100–106). Each is handled where named:

- **Models that are really versions:** handled by MV (L18.5, B3).
- **Dating fields without names:** handled by MDT (L18.12, A2b).
- **The unknown shutter had no producer:** handled by USP (L18.8, A4a).
- **Version note without a home:** handled by VNO (L18.5, A3a-1).
- **Model texts:** handled by DS and DS2 (L18.4, L18.17, L18.18).
- **X-Mount tests:** handled by XT (P1).
- **Version select after A3c-2:** handled by VS (A3a-2, A3c-2).
- **Pilot scope:** handled by PL (L18.18).
- **Review fixes without a decision:** listed in L18.30.

**Gaps found by review 11** (2026-12-17, round 108): the two that
needed a decision are LKD and LN; the others are fixed where named
(list in L18.31).

### L18.21 Parked framework concepts

Needed by the model, not built, each its own framework topic later:

- **Computed field** (read-only, derived): the model's focal range from
  its lenses (decision KF), the angle of view (decision OD), maker vs
  trade brand (decision MB), the model years as the span of its
  versions (decision YL).
- **Dependent select and tree select / tree view** (decision CT): the
  construction type tree is kept as a flat list with a parent until
  then.
- **Generic record link** (decision ND): a source claim points to any
  record and field. JPA cannot express it as a foreign key (review 3);
  phase B12 waits for it (L18.19).
- These and the other framework features the UI needs are now
  collected in the parley topic "CW51B: improvements" (L18.25).

### L18.22 Decisions of round 69

Decided in round 69, now worked into the sections they refine:

- **ZK** (ZOOM stays a lens type): L18.3, L18.4, picture.
- **ML** (line kinds SERIES / SYSTEM, a GROUP line as parent, bauart
  lines → construction type): L18.11, picture.
- **MP** (link table construction–patent with example number, filed and
  granted dates): L18.10, picture.
- **MU** (used-market prices on the model; `ItemPrice` on the item):
  L18.15, L18.16, picture.
- **MA** (collection accessories later, with "fitted on" links): L18.15,
  L18.17.
- **VF** (which facts sit on the version, which on the lens): L18.5,
  L18.14, L18.16.
- **EC** (former Enlarger and Cine mounts): L18.3, L18.6, L18.18.
- **BY** (built year of a collection item as a range): L18.12, L18.15.
- **NM** (link names `CameraBuiltInLens`, `CameraLensConstructionPatent`):
  L18.7, L18.10, picture.

### L18.23 Decisions of rounds 72–75

Decided in rounds 72–75 (2026-12-16), now worked into the sections they
refine; most answer open points of L18.20:

- **UC** (two lenses of one model on the Unknown mount are merged, the
  export splits them later; answers RF1): **replaced by UA** in round 86
  (L18.26); L18.5, L18.6, L18.18, L18.19 now follow UA.
- **AA** (application area on the lens, not the model; answers RF2):
  L18.3, L18.4, L18.5, L18.6, L18.18, L18.19, picture.
- **EK** (lens type ENLARGER stays, like ZOOM; answers RF3): L18.3,
  L18.4, L18.19.
- **PJ** (mount "Projection/lantern" deleted, its lenses to the Unknown
  mount with application area PROJECTION; answers RF4): L18.3, L18.6,
  L18.18, L18.19.
- **UM** (lenses moved to the Unknown mount get mount certainty UNKNOWN;
  answers RF5): L18.6, L18.18, L18.19.
- **LV** (lens → version in two steps: version link first, model link
  dropped one phase later; answers RF6): L18.3, L18.5, L18.19.
- **YL** (version and lens years are the facts, model years the span of
  its versions; one version per model with a copy of the model years,
  *superseded by VY*: no copy; answers Q5 and RF7): L18.4, L18.5, L18.12, L18.19, picture.
- **YI** (the 1,691 year ranges imported now in phase A2, GUESSED;
  replaces YR; answers Q7): L18.12, L18.18, L18.19.
- **SR** (one option row to the unknown shutter per Shutter-mount lens
  without a named shutter, about 400, *corrected*: 625 in A4a; answers
  RF8): L18.8, L18.19.
- **VL** (value lists and certainty meaning as in the export brief A4 /
  A5; three lists come with the first export sample): L18.10, L18.12,
  L18.18; part of RF11.
- **KS** (keys and file order as in the export brief A3 / A9, pilot with
  five makers, camera source key by name match): L18.18, L18.19; part
  of RF11.

### L18.24 Decisions of rounds 76–77

Decided in rounds 76–77 (2026-12-16), now worked into the sections they
refine; most answer open points of L18.20 (background: review 5):

- **CS** (the camera side: mount link with accepted generations, image
  format, dated years, generic built-in lens; comes later in its own
  cameras topic): L18.1, L18.3, L18.7, L18.18, L18.19, picture
  (package label only; the camera part stays as it is).
- **PB** (one rule: producer = the company whose name is on the lens;
  builder only when someone else made it; brand only for pure labels;
  "brand at …" name periods map to brand ownership): L18.9, L18.18,
  L18.19, picture.
- **SN** (a serial table belongs to a company, optionally narrowed to a
  model or line, with reference points serial / year / source and a
  method TABLE or LINEAR; the built year can name "serial number" as
  source; answers Q1): L18.11, L18.15, L18.18, L18.19, picture.
- **VT** (order codes are a list on the version, as names of kind CODE;
  the filter is a list too; answers Q3): L18.5, L18.11, L18.14, L18.18,
  L18.19, picture.
- **AN** (`largestApertureWide` / `largestApertureTele` on the lens,
  `smallestAperture` on the version next to the blades, optional
  aperture scale; answers Q4): L18.5, L18.14, L18.17, L18.18, L18.19,
  picture.
- **CM** (cameras get their own later topic, with CS; the built-in
  lenses, track B11, wait for it; answers RF9): L18.7, L18.18, L18.19,
  L18.20.
- **SM** (the photography Claude sets the kind of Visoflex, Mamiya C,
  Ricoh GXR and X-Mount in the mounts file of the export, *X-Mount
  superseded by XM*; answers the kinds part of RF10): L18.6, L18.18, L18.19.
- **LK** (source lines of kind tele, wide, macro, enlarger, converter
  and special are not lines; their members get the matching lens type
  where missing; answers Q6): L18.11, L18.18, L18.19. *Dropped by LKD*
  (round 108, L18.31).
- **CI** (no `usedOn` for now; a row with count n becomes n items;
  optional link to the piece's own shutter; free text "fitted with"
  until MA; the wear field is called `condition`; changed in round
  77): L18.15, L18.18, L18.19, picture.
- **SK** (source kinds BOOK, ALMANAC, CATALOGUE, DEALER, EXHIBITION,
  WEBSITE, DATABASE, OWN_OBSERVATION; no PATENT kind, a claim can point
  to a `Patent`; every source field is a link to `Source`): L18.10,
  L18.13, L18.15, L18.18, L18.19, picture.

### L18.25 UI: how the model enters the screens

Decided in rounds 79–86 after a UI review of the model (rubber-duck
review with mock-ups, 2026-12-16). Today the photracs menu is flat:
10 list entries, no groups.

- **Menu** (decisions UN, IC): about 25 lists in 8 groups — Lenses,
  Mounts and shutters, Companies, Construction, Collection, Sources,
  Master data, and **Cameras** (decision IC, round 93: the camera lists
  cameras, Nikon, Minolta, Chinon Cameras; the camera producers go
  under Companies). The groups are GROUP view nodes: the framework has
  them (up to 5 levels), photracs has never used them, so this is
  configuration only (phase A0). Each list is added in the phase that
  fills it with data, so there are no empty lists (the optional A5 is
  dropped).
- **Model, versions and lenses** (decision UV): in A3a flat tables
  (on the model form a versions table and a lenses table with a version
  column; versions are edited in their own version form, decision UE).
  With one version per model nothing is lost. The tree grid (versions, under
  each its lenses) is built before B3, when the real versions arrive.
- **Model form after A3c-2** (decision IL, round 93): when the lens loses
  its model link, the model form shows its versions (editable) and a
  read-only overview of its lenses (a grid's parent reference must be
  a direct reference, `gridElement.md` G9.3; review 8 found that a
  dotted parent reference without "+" is accepted, settled in A3c-2);
  lenses are added and
  edited in the version form (UE). On a new lens, version and
  generation are required (IB).
- **Certainty and sources on a form** (decision UD): certainty is its
  own attribute with its own form element (a drop-down next to the
  values it rates); sources are own records in a child table
  "Sources"; no extra certainty dot for now (a later CW51B item).
- **Mount drop-down** (decision UP): nothing is hidden; Fixed (built
  in) and the Unknown mount are offered like every other mount (L18.7).
- **Four forms deep** (decision UE, round 87): up to four stacked forms
  are accepted — model, version, lens, shutter option — and the
  breadcrumb shows where you are.
- **Years of a lens on its mount** (decision UL, round 88): no
  calculated hint; the fields stay empty until a source gives them. A
  grey hint (the overlap of version and generation years) can come
  later with computed fields (CW51B I4).
- **Unknown rows** (decision UK, round 88): the "unknown" rows (the
  generation "unknown" per mount, the unknown shutter) look and behave
  like any other row. A special look and a delete guard can come later
  (CW51B I14).
- **Imported data is editable** (decision UR, round 88): after its one
  import (L18.18) photracs is the master; forms show imported values as
  ordinary editable fields, no read-only marks for imported data.

**Child tables and sections per form.** Proposal from the UI review,
details decided per phase:

| Form | Child tables and sections | Inline (besides today's fields) |
|---|---|---|
| Lens model | versions (flat in A3a, tree grid before B3), lenses (read-only from A3c-2, IL), names, constructions, line memberships, builders, model relations, market prices (editable, UR), sources | dating range, reason and certainty, summary and description (DS), image format, image circle, converter factor (only for lens type CONVERTER), milestone reason, sold under (brand) |
| Version | filters, order codes (names of kind CODE), lenses (added and edited here, IL), prices when new | the version facts (L18.14), dating, lens hood, note (VNO) |
| Lens | shutter options (only on the mount Shutter), notes, collection items of the lens (read-only) | mount and generation (generation filtered by mount), years on the mount, focal kind, focal and apertures, application area, mount certainty, aperture mechanism, focus drive, stabilised, kit tick |
| Mount | generations, adapters, lenses on the mount (read-only) | kind, flange, thread size (only for THREAD), years, producer, default image format |
| Shutter | sizes | — |
| Company | + company relations, + shutter producer role (beside the camera and lens roles) | — |
| Brand | ownerships | — |
| Construction | features, patents (with example number), models using it (read-only), surfaces, aspherics, zoom positions and gaps (editable after the import, UR) | construction type |
| Collection item | — (item prices later, own topic, IP) | lens, camera or only a model |
| Serial table | reference points | — |

Lists of their own (beside today's): lens lines, adapters, shutters,
brands, constructions, construction types, patents, collection items,
serial tables, sources, and the master data image formats, filter
systems, lens hoods, focus drives, lens features. Picker only: the
master data above, brand, patent, source, shutter size. Not shown:
`CameraBuiltInLens` (waits for the cameras topic, B11).

**Framework features the UI needs** are collected in the parley topic
"CW51B: improvements" (items I1–I14), for example I1 form layout
(labels, several fields per row), I2 tree grid before B3, I4 / I5
computed field and computed column (model years as the span of its
versions, counts), I9 generic record link (L18.21) before B12, I14 a
special look for unknown rows. **Order** (decision UO, round 88): the
lens phases come first and use today's forms; form layout (I1) and
computed fields (I4, I5) improve the forms later, they are not
prerequisites of A1 or A3a. "Lens model update" does not build them;
its phases use what exists when they run.

**Bug fixes after the build** (CW51B entries LB1–LB6, decided A each,
2026-12-18; built only on the user's Start): LB1 the key check of an
edited lens runs without flushing, so "Duplicate: …" shows instead of
a database error; LB2 read-only dependent fields show their evaluated
value after every change; LB3 a read-only setting for tables (no add,
edit or delete), used on the model's lens list; LB4 a hidden table
drops its unsaved rows on save; LB5 the form is re-evaluated after a
table row is added or deleted; LB6 the model form gets a read-only
table "Relations to this model".
Review of the fixes (CW51B `review-lb.md`, 2026-12-18): LB2's cause is
to be reproduced first; size 11–15 h. **LQ1** — a read-only table is
stored as the existing setting `Editable = false` on the table (no new
kind). **LQ2** — the new table "Relations to this model" is read-only.
**LQ3** — the construction form's models and the line group form's
lines become read-only lists too (same setting, LB3).
**Done 2026-12-18** (Work phase LB, all six as decided): LB1
`DataFormPersistenceService` key check with flush mode COMMIT
(`gridElement.md` G9.8.1); LB2 the cause was not the one first described:
the evaluation's answer reached the form and the screen showed it, but the
blanked read-only field's text node stayed empty for the UI test (and
screen readers); fixed by not blanking read-only dependents and numbering
the answers (`expressions.md` E3.5); LB3 read-only tables via `Editable`
false (G9.8.4, V0065, app side); LB4 hidden tables drop pending rows
(G9.8.2, `validity.md` VR5.5); LB5 evaluation with the table as changed
element after a row delete (G9.8.3); LB6 read-only `lensModelForm.relationsTo`
(V0066, app side). Shared helper `GridRowCounter` for the row count of the
evaluation and the save check.

**Lens data research from now on** (CW51B, 2026-12-18): **PC** — this
session researches and corrects lens data itself (web and the old
knowhowAi files, read-only, sources noted); the photography Claude is
retired for lens data and the knowhowAi pages are no longer synced into
photracs. Corrections are shown as reviewed change lists (what, old →
new, source) and become migrations. **LDF** — after the CW51B test
round the checkable data gaps are researched this way: the 801 lenses on
the Unknown mount, the 457 unsplit range models, the 682 models whose
dating differs from their versions, the missing and broken price, the
missing APO-Summicron-R 90 successor and the hand lists of L18.20.

### L18.26 Decisions of rounds 79–86

Decided in rounds 79–86 (2026-12-16) after the UI review, now worked
into the sections they refine:

- **UV** (flat tables for model, versions and lenses in A3a; the tree
  grid, CW51B I2, before B3; round 81): L18.25.
- **UN** (about 25 lists in 7 GROUP menu nodes, *8 since IC*, configuration only;
  each list appears in the phase that fills it; round 81): L18.19,
  L18.25.
- **UD** (certainty as its own attribute and form element, sources as
  own records in a child table "Sources", no dot for now; round 85):
  L18.25.
- **UA** (the application area is part of the lens key; the lenses of
  2614, 5476 and 7438 stay apart on the Unknown mount, no merge;
  replaces UC; round 86): L18.1, L18.5, L18.6, L18.18, L18.19, L18.20,
  L18.23.
- **UP** (nothing hidden in the mount drop-down, Fixed and Unknown
  included, no framework change; refines PM and settles the rest of
  RF10; round 86): L18.1, L18.7, L18.19, L18.20, L18.25.
- **UM2** ("not doubtful" becomes SURE without an extra field; the
  meaning of SURE gets "or the source catalogue marks the entry as
  confirmed"; round 86): L18.12, L18.18.

### L18.27 Decisions of rounds 87–88

Decided in rounds 87–88 (2026-12-16), now worked into the sections they
refine:

- **UE** (versions are edited in their own version form; up to four
  stacked forms — model, version, lens, shutter option — are accepted,
  the breadcrumb shows where you are; round 87): L18.25.
- **UL** (no calculated hint for the years of a lens on its mount; they
  stay empty until a source gives them; a grey hint can come later with
  computed fields, CW51B I4; round 88): L18.25.
- **UR** (each area is imported once; afterwards photracs is the master
  and everything is editable; a later update from knowhowAi is a new
  deliberate decision; every export file is kept as a snapshot in git
  next to the importer; the review list stays for the one import, the
  source keys stay for matching and traceability; replaces the idea of
  repeated merges; round 88): L18.1, L18.18, L18.19 (R7, track B gate),
  L18.20 (RF11), L18.25.
- **UF** (a model-wide value from the source fills the version only
  when the model has one version; with several versions it stays in the
  import review list; round 88): L18.14, L18.18, L18.19 (R7).
- **UK** ("unknown" rows look and behave like any other row; special
  look and no-delete later, CW51B I14; round 88): L18.25.
- **UO** (lens phases first with today's forms; form layout, CW51B I1,
  and computed fields, I4 / I5, improve the forms later; round 88):
  L18.19, L18.25.

### L18.28 Decisions of rounds 90–93

Decided in rounds 90–93 (2026-12-16) on the implementation review of
the phase plan, now worked into the sections they refine:

- **IO** (order of track A: R1 in parallel; then P1, A0, A1a / A1b,
  A2a–A2d, A3a, A3b, A3c, A4, A4 any time after A2a; mock-ups before
  A2c and A3a-2): L18.1, L18.19, L18.20.
- **IK** (Visoflex, Ricoh GXR and X-Mount, and Mamiya C if needed,
  *superseded in part: X-Mount is deleted, XM; Mamiya C has no kind,
  MCK*, stay without a mount kind until the export's mounts file fills it; the
  CHECK allows NULL): L18.6, L18.18, L18.19 (A1a, B2), L18.20.
- **IU** (all 666 lenses on the Unknown mount get mount certainty
  UNKNOWN, the 51 already there included; refines UM): L18.6, L18.18,
  L18.19 (A1a, A2a).
- **IR** (phase R0, V0022, removes the dev test rows first; reverses
  DD's later todo): L18.18, L18.19.
- **IC** (an 8th menu group Cameras with cameras, Nikon, Minolta,
  Chinon Cameras; camera producers under Companies; changed in round
  93): L18.19 (A0), L18.20, L18.25.
- **IL** (after A3c the model form shows its versions, editable, and a
  read-only overview of its lenses; lenses are added and edited in the
  version form, UE; changed in round 93): L18.19 (A3c), L18.20, L18.25.
- **IB** (the smaller recommendations: `mountCertainty` keeps its name;
  `year_min` / `year_max` map to from earliest / from latest, confirmed
  in R1; lens dating fields in B1; the model's old `year`, `year_to`
  and `doubtful` dropped in A2d; one commit per phase and repo, on
  command; version and generation required on a new lens; the importer
  R7 becomes B0): L18.12, L18.18, L18.19, L18.20, L18.25.

### L18.29 Decisions of rounds 97–99

Decided in rounds 97–99 (2026-12-16 and 2026-12-17) on review 7 (the
whole of L18), review 8 (the phase plan against the code) and the third
data-readiness review of the export request, now worked into the
sections they refine:

- **EA** (A1a sets application area ENLARGER also when the model's lens
  type is ENLARGER, and for every lens on mount 67 "M39 enlarger"; the
  mount alone cannot tell camera from enlarger, e.g. lens 3433
  "EL-Nikkor 50 mm f/2.8 N" on the Leica screw mount; 48 lenses of lens
  type ENLARGER are not on the Enlarger mount: Leica screw mount 18,
  Barrel 12, M39 enlarger 8, no mount 7, Exakta 2, and 1 on Projection,
  which stays PROJECTION (the round counted 47 without it); no collision
  on model, mount and area; areas after A1a
  CAMERA 11,150, ENLARGER 108, CINE 34, PROJECTION 4): L18.6, L18.18,
  L18.19 (A1a).
- **MCK** (mount 75 "Mamiya C (TLR)", kind OTHER today, 8 lenses, gets
  no kind in A1a, like Visoflex and Ricoh GXR; the export decides):
  L18.6, L18.18, L18.19 (A1a, B2).
- **XM** (mount 3 "X-Mount", made by hand, no source key, no lenses, no
  cameras, is deleted in A1a with its two mount–producer rows, 6 →
  Fujifilm and 9 → "testCP001"; the source's `fujica-x` and
  `fujifilm-x` come with the export, B2, with the Fuji lenses; 125
  mounts after A1a): L18.3, L18.6, L18.18, L18.19 (A1a, A3a-1, R1, B2).
- **VN** (`CameraLensVersion` gets an optional text `name`; A3a-1
  leaves it empty, the export fills it from the source, e.g. Elmarit-R
  35 "erste / zweite / dritte Fassung", thelensdb I / II / III
  (*superseded in part by DS2*: version names are English, I / II /
  III); the
  label is computed, not stored: model name, plus " · " and the name
  when it is not empty): L18.2 (picture), L18.5, L18.19 (A3a-1, A3a-2,
  B3).
- **VY** (in A3a the one version's dating fields stay empty; the model
  dating stays the one to edit; when the export brings real versions
  with years, B3, the model years become their span, YL; replaces the
  copy of the model years of YL / RF7): L18.2 (picture), L18.5, L18.12,
  L18.19 (A3a-1, B3).
- **ND2** (lens certainty and application area are required, NOT NULL;
  new records default to UNKNOWN and CAMERA; UNKNOWN exists only from
  A2a, so A1a leaves the 666 empty; asked as "ND" in round 98, written
  ND2 here because ND already names the name-list decision of L18.11):
  L18.2 (picture), L18.3, L18.19 (A1a, A1b, A2a).
- **FT** (the model's focal and aperture text columns are dropped in
  A3c-1; e.g. model 1491 "Vario-Sonnar T* 28–56 mm f/3.5–6.5 (Contax
  TVS)": the text "28–56" repeats the numbers 28 / 56): L18.2 (picture),
  L18.3, L18.4, L18.19 (A3c-1).
- **BK** (every phase first stops the dev backend on port 8090 and
  restarts it at the end; `spring-boot:run` with devtools would re-add
  dropped columns): L18.19 (every phase).
- **XU** (the Unknown mount, id 53, former "Interchangeable (general)",
  kind UNKNOWN, gets the source key `mount:unknown`, set once in A1a;
  old lens keys `…@interchangeable` stay as they are, used only in
  `replaces:`): L18.6, L18.18, L18.19 (A1a).
- **XP** (we settle the export key spelling: area suffix `+cine`,
  `+enlarger` or `+projection` only when the area is not CAMERA; A1a does
  not change the existing lens source keys; A1a gets three tests: no
  lens without an application area, lens count 11,311 → 11,296 with the
  15 Rollei duplicates on Fixed (43) as the only removal, every lens id
  from before still there or among those 15): L18.5, L18.18, L18.19
  (A1a, R1), L18.20.
- **XI** (collection item key `item:<inventory page path>#1` … `#n` for a
  row with count n, e.g. Mamiya M645 count 3; no page field in
  photracs, the path lives only in the source key): L18.15, L18.18,
  L18.19 (B13).
- **XF** (export format, checked against the data): L18.10, L18.11,
  L18.14, L18.16, L18.18, L18.19 (B0, B3, B5, B8, B10), L18.20.
  - P6: B5 reads `_tools/maps/lens-prices/*.yaml` directly (3,877
    entries, all from thelensdb, all with the fields date, name, url,
    used_usd, variant, one price format); 110 entries whose model is
    not in photracs are listed and skipped; 278 with `variant: true`
    keep their name text as note.
  - P5: patent key = country + number without leading zeros
    (`patent:DE74437`); the kind code is a separate field, only where
    the source has it (862 of 1,166 real numbers have none: never
    guessed); the raw number is kept; Japanese era numbers (JPS…,
    JPH…, 12) stay as written; 92 pairs written twice (e.g. DE00074437
    and DE74437C) merge; the 471 design ids (`…_example…p`) are marked
    "number not known" (*superseded*: they hold Japanese publication
    numbers, key `patent:JP1950-003066`, L18.18).
  - P3: the photography Claude sorts the 143 source lines of kind
    `system` into exactly one of mount, mount generation or line of kind
    SYSTEM; unclear → a line with a note; the export lists all 143 with
    their group (*superseded*: with the "target" it chose, the 25 of
    the pilot makers first, L18.11).
  - P4: "built-in lens hood" (4 mentions) is a version note.
  - Every import prints "in = stored + listed as skipped".
- **Review 8 fixes in the phase plan** (no decision ID): A0 test helper
  searches the view tree recursively and the groups get their own codes
  (`grpLenses` …), no `Db.move`; A1a leaves the certainty empty, adds
  pinned tests and NOT NULL DEFAULT 'CAMERA'; pinned tests for A2c,
  A3a-2 and A3b-2; P1 gets an allow-list, a rule run and a schema-drift
  test; A3a-2 gets its missing steps (2.5–3 h); A3b-1 uses UNIFOCAL
  6,793; A3c is split into A3c-1 and A3c-2: L18.19, L18.20.
- **NX** (next steps) stays open (L18.20).

### L18.30 Decisions of rounds 100–106 and final review fixes

Decided in round 103 (DS) and round 106 (2026-12-17) on the final
reviews: review 9 (the domain model), review 10 (the phase plan against
the code) and the fourth data-readiness review (the export request R1).
Now worked into the sections they refine:

- **DS** (round 103: the model gets `summary`, one line, and
  `description`, the page intro, both in English, written by the
  photography Claude during the export, pilot first; the German
  original stays in knowhowAi and in the export snapshot in git):
  L18.2 (picture), L18.3, L18.4, L18.17, L18.18, L18.19 (R1, B7),
  L18.25.
- **MV** (models that are really versions, 25 models in 12 groups of
  the same name and producer, e.g. 6296 / 6297 / 6298 Summilux-R 50 mm
  f/1,4, 2354 / 2355 Elmarit-R 180: the photography Claude decides per
  group. Same optical design → one model, the earliest key survives,
  the others become versions `/v<n>` with `replaces:` the old model
  key, their lenses and items move to that version, B3 deletes the
  extra models. A new design → its own model, linked by a model
  relation of the new kind SUCCESSOR. Model names are not unique):
  L18.2 (picture), L18.5, L18.11, L18.18, L18.19 (R1, B3, B7).
- **MDT** (dating fields on model, version and lens from B1:
  `fromEarliest`, `fromLatest`, `fromCirca` (NOT NULL, default false),
  `toEarliest`, `toLatest`, `toOngoing` (NOT NULL, default false),
  `datingCertainty` (NOT NULL, default UNKNOWN), `datingReason` (free
  text up to 255); save rules fromEarliest ≤ fromLatest, toEarliest ≤
  toLatest, fromEarliest ≤ toLatest, ongoing only with empty to years;
  example model 2361: 1964 / 1964 / false / 1996 / 1996 / false / SURE
  / empty): L18.2 (picture), L18.4, L18.12 (table), L18.19 (A2b, A2c,
  A3a-1, B1).
- **USP** (A4a creates a company "unknown" with the shutter-producer
  role; it owns the shutter "unknown" with size "unknown", KN; the 625
  option rows get certainty UNKNOWN and empty years; 326 companies
  afterwards, 325 today in both DBs): L18.2 (picture), L18.8, L18.19
  (A4a).
- **VNO** (`CameraLensVersion` gets a plain `note` text field; the
  built-in hood goes there, XF P4): L18.2 (picture), L18.5, L18.14,
  L18.18, L18.19 (A3a-1, B3), L18.25.
- **DS2** (the English `summary` is a new one-liner without the facts
  photracs keeps as fields: years, aperture, element and group counts,
  mount; a placeholder intro "Objektiv von <Firma>." (2,067, count of
  the fourth data-readiness review) or an intro shared with other pages
  gives an empty `description`; pages with `overview: true` (143 family
  pages) are skipped; version names in English, e.g. I, II as
  thelensdb; the "German/English texts" of LT are updated): L18.4,
  L18.5, L18.17, L18.18, L18.19 (R1, B3, B7).
- **PL** (the pilot, 927 source records, is a test import on a copy
  of the DB; the full export contains all makers, the pilot makers
  included, and is imported once; fits UR): L18.18, L18.19 (B0).
- **XT** (in P1, a tests-only step green on today's data, the tests
  that use X-Mount move to Pentax: its own Pentax K, mapping 5, and M42
  of Zeiss Ikon, mapping 2; about 70 references in 7 classes; A1a stays
  a pure data phase; P1 grows by about 1–1.5 h): L18.6, L18.19 (P1,
  A1a).
- **VS** (after A3c-2 the `lenses` list has no "+"; a new lens is added
  in its version's lens table, with the version as locked parent; a
  version select with a computed caption may come later with CW51B
  I4): L18.19 (A3a-2, A3c-2), L18.20.
- **Review fixes without a decision ID** (applied in round 106):
  - Review 9: F6 (relation direction; the "to" side is a model or only
    a company, L18.11), F7 (`Source` built in B0 without claims, one
    `Source` per URL, L18.13, L18.16), F8 (one dating field set on all
    three levels; B1 replaces the lens's empty `from_year` /
    `to_year`), F9 (aperture mapping in A3b-1), F11 (every `Certainty`
    field NOT NULL with default UNKNOWN; aperture scale names with the
    first export sample), F12 (named join entities, price-when-new
    fields, 40 new entities recounted in L18.3), F13 (generation slug
    in the lens key; no `ifnull` on the generation), F14 (old texts
    marked superseded or corrected: RF7, RF8, RF10, RF11, YL, SR, SM,
    UN, IK; the L18.25 table no longer marks imported data read-only).
  - Review 10: F2 (pinned tests of A1a; the script asserts the 15
    deleted ids and the counts before and after), F3 (schema-drift test
    against `sqlite_master`), F4 (EA only on lenses still CAMERA), F5
    and F16 (estimates: about 29–30 h), F6 (A2a pinned tests and
    docs), F7 (A2c / A2d pinned tests, `LensConfigurationTest:111–116`
    corrected), F8 (pinned tests A3a-1 to A3c-2; version and generation
    optional in Java until A3a-2), F10 (A3b-1 Java step and test,
    A3c-2 drops only `idx_camera_lens_model`, `model.*` columns listed
    by code), F11 (A2b fallback), F12 (A0 by code, `AppLoadsTest`
    walks children, A4b depends on A0), F13 (`build.sh schema` in
    A3a-1 and A4a; `YearRulesTest:127–128` in A1b), F14 (A3b-2 removes
    the model focal elements and columns, A3c-1 only drops), F15
    (rollback; no dev data edits during track A).
  - Fourth data-readiness review: F2 (the Elmarit-R 35 values 310 g,
    0.3 m, 6 blades are version 1 facts from thelensdb [I]; L18.14 and
    the request corrected), F3 (`replaces` rule), F4 (lens
    `mount_certainty` against record `certainty`, in the request), F6
    (new models with `new: true`), F7 (split models with
    `split_from`), F8 (file names `lens_model_dating.yaml` and
    `lens_model.yaml`), F9 (Q5 scope, "target" instead of "group"),
    F10 (the 471 design-id rows hold JP publication numbers), F11
    (names stay as in the source, version names and texts English),
    F12 (`adapters.yaml` only with data), F13 (hand-back format), F14
    (minors, in the request).
- **NX** (next steps) stays open (L18.20).

### L18.31 Decisions of round 108 and the run layout

Decided in round 108 (2026-12-17) on the run layout (parley topic
`lens-model-update`, section "Implementation layout") and review 11 (a
last rubber duck on L18.1–L18.30 and the request R1, checked against
both DBs, `lenses.sqlite` and the knowhowAi files). Now worked into the
sections they refine:

- **CO** (pressing Start for a run in the Work tab, with the run's
  phases set to "commits itself", is the user's word for the commits of
  exactly that run's phases; each phase commits only when all its
  checks are green; push stays a separate word after the user has
  looked at the result): L18.19 (every phase, run layout).
- **AP** (A4a and A4b stay at the end of Run 5; the scripts V0036 /
  V0037 are unchanged and applied in number order; Run 2 = A1a, A1b,
  A2a, about 5 h; Run 5 = A3b-2, A3c-1, A3c-2, A4a, A4b, about 8.5 h):
  L18.19 (order, run layout).
- **LKD** (LK is dropped: the line kinds tele, wide, enlarger … exist
  only as rule filters under `rules:` in knowhowAi `lines/*.yaml`, 46
  rules, `lens_lines.py:102`; photracs' model lens type equals the
  source kind on all 7,789 models; the request row is removed; B10
  imports only lines): L18.11, L18.18, L18.19 (B10), L18.20, L18.24.
- **MKN** (`camera_lens_mount.kind` becomes NOT NULL after B2; the B2
  script first asserts 0 mounts without a kind; after A1a only Mamiya
  C (8 lenses), Visoflex (11) and Ricoh GXR (5) have none): L18.6,
  L18.19 (B2), L18.20.
- **IP** (`ItemPrice` comes later, in its own topic: the values are in
  the private inventory folder, and the snapshot DB is versioned in
  git): L18.15, L18.16, L18.19 (B13), L18.20, L18.25.
- **LN** (the export carries the source notes of 2,316 models: each
  part into its field, `dating_reason`, `dating_certainty`, `sources`,
  relations such as SUCCESSOR, version facts; the rest as the English
  model `note`; pure editorial history, "Einzelmodell aus dem früheren
  Sammeleintrag …", is dropped; example `apo-summicron-r-90mm-f2-2002`):
  L18.18, L18.19 (R1, B1, B3, B7), L18.20.
- **Layout** (the run layout: touch point T0 with R1 finished by
  Claude and read and sent by the user, Runs 1–5 of track A with AP
  applied, B-Runs 1–4 of track B after Run 5, each with a gate; safe
  stops and rollback): L18.19 ("Run layout").
- **Review 11 fixes without a decision ID** (applied in round 108):
  - F1: the request no longer asks for `focal_text` (FT drops the
    model's focal text in A3c-1).
  - F2 and F3: decided as LKD and LN (above); the note count is 2,316
    models (2,404 notes in the source), not "about 2,200".
  - F4: B3 moves **all** children of a merged model (lenses, items,
    the market prices of B5 with the old name as `versionText`, and
    what earlier B phases hung on the model); 23 of the 25 MV models
    have their own price entry; an extra model gets no record of its
    own in `lens_model_dating.yaml` / `lens_model.yaml`, its years
    become its version's `from` / `to`, its names, constructions and
    line memberships go on the surviving model: L18.18, L18.19 (B3),
    request 6.4.
  - F5: a split model's record comes in `lens_model_dating.yaml` with
    `split_from:`; the `replaces` rule reads "the earliest version that
    continues that old model": L18.18, request section 4.
  - F6: track B order: B3 depends on B1 and B2; the lens years and the
    Unknown-mount moves are done by B3; B1 creates the new models; B13
    depends on B3 and a camera-key step; `image_formats.yaml` comes
    with `mounts.yaml`: L18.18, L18.19 (B table, order, B-Runs),
    request section 6.
  - F7: A3b-1 puts `uk_camera_lens_key` on the allow-list of P1's
    schema-drift test (an expression column has no name in
    `pragma_index_info`): L18.19 (P1, A3b-1).
  - F8: A3c-2 pins `LensDataTest:71` (JPQL `l.model.sourceKey`, fails
    only at runtime): L18.19 (A3c-2).
  - F9: no rule fromLatest ≤ toLatest; the two Rikenon-P zooms 5273 and
    5279 (`year_min` 1984, `year_max` 1999, `year_to` 1987) are named in
    A2b's review list and are the example of request Q1: L18.19 (A2b),
    request Q1.
  - F10: superseded text marked: L18.5 (LV, the 13 paths), L18.17
    (designer and milestone reason already asked), L18.29 (VN, XF P5,
    XF P3).
  - F11: request G4 says "no record-level certainty" (the version has
    `datingCertainty`, the construction `typeCertainty`); the `/v3`
    example gets `certainty: PROBABLE`: request only.
- **NX** (next steps): only the start remains, at T0 (L18.20).

### L18.32 Decisions of round 119 (track B gates)

Decided in round 119 (2026-12-17, parley topic `lens-model-update`):
review 7's track B points that round 106 left open (L18.20), asked while
track A ran so that track B can run without stops. Each answer is the
recommended option; no notes were given.

- **RP** (gate of B-Run 1, B0; review 7 finding 11): the old keys of
  `replaces` go into **one small table `SourceKeyHistory`** (record
  type, record id, old key, new key, phase). B0 writes one row for every
  key it changes or retires: lens, version, model (also the key of a
  model deleted by a merge, MV). Lens and version keep only their
  current key in `source_key`; no new field on any form. The row that
  carries `replaces` is the **old row updated in place**: it keeps its
  id, so what hangs on it (version link, the shutter options of A4a,
  the user's edits) stays; the other new lenses of the model are new
  rows. A later import (B13, a future update) looks old knowhowAi ids up
  there.
- **IA** (gate of B-Run 1, B0; review 7 finding 12): **an area is a
  phase**. B0 holds a fixed list "field → phase"; each phase imports
  only its own fields from whatever export file holds them (e.g.
  `lens_model.yaml` feeds B2, B3, B6, B7 and B8; `lens.yaml` feeds B3
  and B4); every field is written by exactly one phase; "in = stored +
  skipped" (XF) is counted per phase and file. The B table and its order
  (after review 11 F6) stay. Values track A wrote from the old copy (the
  years of V0009, the year ranges of A2b) are replaced by the export in
  B1; a value changed by hand since then is not overwritten but put on
  the review list, found by a diff against a backup taken at the end of
  track A. The pilot import runs only on a copy (PL).
- **BR** (gate of B-Run 2, B6; review 7 finding 15): the **36 trade
  brands** (Vivitar, Soligor, Photo Porst, Foto-Quelle, Hanimex …;
  733 models) **stay companies and producers, with no Brand row**
  (rule PB read literally: the name on the lens is the producer). Who
  really built a lens goes into the builder where the catalogue knows
  it (130 of the 736 records); owners over time stay company names and
  company relations (e.g. Vivitar's owners Ponder & Best … Sakar).
  Brand and BrandOwnership are used only for the "brand at …" periods
  (Voigtländer at Rollei 1972–1999 and at Cosina 1999–, Contax at
  Yashica 1974–1983). The trade-brand flag is not stored; it stays in the
  export snapshot (the parked computed "maker or trade brand" of MB,
  L18.21, can show it later). **Consequence for B6:** the 36 trade-brand
  records in `brands.yaml` are listed as skipped ("in = stored +
  skipped", XF); the request's "36 trade brands with ownerships"
  (L18.18, B6 row) is read this way.
- **NH** (gate of B-Run 4, B8; review 7 finding 14): element and group
  counts live **only on the construction**. Before the drop B8 compares
  the model counts (4,861 models with elements, 4,796 with groups) with
  its construction and lists every difference on the review list (e.g.
  2361 "Elmarit-R 35 mm f/2,8": 7 / 6 on the model, 7 / 5 from
  thelensdb); then a contract step removes `elements`, `groups` and
  `design` from the model, and the model form shows the counts
  read-only through its construction. Of the 227 design texts, "n/?"
  (65) and "unknown" (69) go; the 93 real descriptions go into the
  construction's note, or to the construction type where the export
  gives one. The other values with no home, as proposed with NH: rare
  company relation kinds (RK) become a plain note on the company,
  added in B6 (the company table has no note column today); the
  sources of imported fact rows stay in the export snapshot until B12
  reads them by key (old keys via RP); the 56 refuted design links (PC)
  and the "built-in hood" (VNO, XF P4) stay as decided.
- **Finding** (checked for BR / NH on the knowhowAi gantt files): the
  company relations there are today **489 in 40 kinds, not 43** as the
  RK mapping (L18.18) and the B6 row say; B6 maps the kinds it finds and
  lists any kind without a mapping.
- **AU = B** and **PU = B** (rounds 121 / 125; L18.19, run layout):
  Claude decides new questions by its recommendation (recorded in this
  spec, overrulable), the full export of all makers starts by itself if
  the pilot import is clean, and Claude runs to the end of B-Run 4 under
  the usage rule; push stays on the user's word.

### L18.33 Decisions taken by Claude under AU (track B)

Decided by Claude's recommendation under AU = B (L18.32); the user can
overrule each one.

- **RL** (gate of B-Run 3, the rest of RF11 and VL; 2026-12-18): the
  three value lists, taken from the values the full export really
  uses (`lens.yaml`, snapshot `full-2026-12-18`):
  - **aperture mechanism** (enum on the lens, default UNKNOWN), one
    value per export text: MANUAL "manual" (1,093), CAMERA_CONTROLLED
    "no aperture ring (camera-controlled)" (1,476), PRESET "preset
    ring" (355), AUTOMATIC "automatic diaphragm" (197), ROTATING_DISC
    "rotating disc stops" (41), ELECTROMAGNETIC "electromagnetic
    diaphragm" (29), WATERHOUSE "waterhouse stops" (26), IN_SHUTTER
    "iris in shutter" (4);
  - **focus drive** (the FocusDrive records, one row each): manual
    helicoid (107), screw drive from the body (100), stepping motor
    (81), ultrasonic ring motor (20), linear motor (10), fixed focus
    (10), ultrasonic micro motor (4), coreless ring motor (AF-I, 4);
  - **filter system** (the FilterSystem records: kind plus size in mm,
    linked per version): kinds SCREW_IN (3,947), DROP_IN (75),
    REAR (33), SLIP_ON (10), FRONT (6, the large front filters such as
    112 mm), SERIES (5, Series adapter sizes), BUILT_IN (4). A bare size
    such as "52 mm" (90) is read as SCREW_IN with that size and the
    version note "filter kind not given"; values B3 cannot read (the
    bayonet codes "E39", "E55" …, 26, and bare numbers, 11) go to the
    review list with their text, not guessed.
- **MV0** (B3, 2026-12-18): **no merge**. The full export merges none of
  the 25 same-name models: it links the 12 groups by SUCCESSOR (B7) and
  gives each model its own versions. The merge mover (all children to the
  surviving model, review 11 F4) is not built; the importer refuses a
  `replaces` across models or a version `replaces` as "not built". A
  later merge by hand or by a new export needs it first.
- **RG** (B3): the RANGE split is the export's: 113 models split where
  the single focal lengths are known, 457 stay RANGE (`unknown:
  [focal_list]`); nothing is guessed. 141 photracs focals the export
  gives as UNKNOWN are dropped and listed.
- **YK** (B3): the model dating stays B1's (IA, each field written by
  one phase) instead of becoming the span of the versions (YL in the B3
  row); the 682 models where the two differ are listed for a later
  round.
- **TC** (B3): a version `to` with circa keeps its years; "End year c.
  <year>." goes into the dating reason (no "to circa" field, MDT).
- **CVF** (B3): a converter factor above 10 is a focal length, not
  stored (7); the factor is shown only for lens type CONVERTER.
- **AS** (B3): the Goerz "Stolze system" scale is RELATIVE_EXPOSURE,
  its name in the version note (AN keeps two values).
- **OC** (B3): an order code is a `CameraLensModelName` of kind CODE
  with its version (VT; no own entity), edited in the version form (the
  model's name table lists it without the version: its row form has no
  version select).
- **PN** (B3): a price when new takes the export `country` as `market`;
  its source waits for B12.
- **RD** (B3): the 10 export lenses on Fixed of a version that also has
  a Rollei SLX / 6000 lens are the duplicates V0024 deleted: skipped.
- **SO** (B3): a new lens on the Shutter mount gets the one UNKNOWN
  shutter option (as A4a); B4 replaces it where the export knows the
  shutter.
- **LE** (B3): the long end (focal to, tele aperture) is stored only for
  VARIOFOCAL and RANGE lenses, as since A3b-1.
- **MDG** (B3): the lists Filter Systems, Lens Hoods and Focus Drives go
  into a new menu group "Master data" before Cameras (UN).
- **SHO** (B4, 2026-12-18): the export's shutter options replace the one
  UNKNOWN option of a Shutter lens (A4a, SO), the first in place of that
  row, the others added in the export's order; `size: unknown` is the
  shared unknown size with the export's certainty; a lens whose options
  are anything else is a hand edit (listed, not overwritten). The sizes
  "unknown" of the six shutters are imported (the collection names them,
  B13); the producers get the shutter-producer role without years; the
  shutter record certainty and note are not stored. SR's "about 400" is
  corrected: 731 options stay on the unknown size, 99 lenses get a named
  shutter.
- **RDR** (B6b, 2026-12-18): the direction of a company relation (export
  v2, `relation_direction`) is stored as the order of the two companies
  plus the flag `company_relation.directed` (true: `company` acts on
  `otherCompany`; set for TAKEOVER, SPIN_OFF, CONTRACT, DISTRIBUTION, not
  for MERGER and PARTNER), shown as a checkbox on the relation form and a
  column Directed in both tables of the company form. A flag instead of a
  rule by kind, so a relation entered by hand can say "direction not
  known". Relations B6 stored the other way round are turned round in
  place (id, years, note kept); a relation v1 held from both sides is kept
  once, the other row's different note appended; the 10 MERGER / PARTNER
  pairs v2 still holds from both sides are kept as the export gives them.
  The v2 files are a snapshot of their own (`full-2026-12-18-v2/`), so the
  v1 snapshot that V0049 checks stays as it was.
- **Q2** (gate of B-Run 4, B10; 2026-12-18): the question "219 or 218
  series lines" counted the source maps; the full export now gives
  `lines.yaml` with 382 lines: 224 SERIES, 130 GROUP, 28 SYSTEM (the
  spec's 573 lines and 143 `system` lines were counted before the
  export sorted them). B10 imports what the file gives and shows the
  balance ("in = stored + skipped"); no target number is enforced.
- **CN** (B8, 2026-12-18): an imported construction is named by its design
  id (the key without `construction:`, e.g. `us4908639a`,
  `bare:canon-fd-300mm-f5.6-1971`); the export gives no name, the id keeps it traceable
  and can be renamed by hand.
- **CTY** (B8): the model-level `construction_type` of `lens_model.yaml`
  (53, from bauart lines) sets the type of the model's own construction
  where it has none, with type certainty GUESSED (36); the same type or a
  broader one changes nothing (11); a different type would be listed, not
  overwritten; a model without an own construction gets a bare one that
  carries the type (6).
- **DSG** (B8; MD left the designer "as a question"): the designer is the
  export's person text (115, e.g. "Paul Rudolph (Carl Zeiss, Jena)") in a
  text field of the construction; a link to a company or person comes
  later if needed.
- **EVD** (B8): the `evidence` of a model link (1,445) and the
  construction `sources` / `claims` are not stored; they wait in the
  export snapshot for B12 (sources and claims). The record certainty of
  constructions, types and patents is not stored (no field, as B2, B7).
- **DTX** (B8, extends EG and NH): a model with only a real design text and
  no construction (79) gets a bare construction for it; every real text
  goes into the note of the model's own construction(s) as "Old photracs
  design text: <text>", shared constructions hold it once (the 14 models
  of "4/2 bzw. 5/2" share one); the texts stay German as photracs had
  them. "n/?" texts repeat the element count and "unknown" says nothing:
  both go.
- **NHD** (B8, NH): where a model's counts differ from all its own
  constructions (22), the construction's counts stay and the model's go
  into the note of each own link ("Old photracs counts of the model: 6/5"),
  so the contract step V0058 deletes no number photracs had; the list is in
  the B8 findings for a check against the sources.
- **RFN** (B8, PC): a refuted link becomes "Refuted construction <name>
  (<evidence>)" appended to the model note with " · "; the evidence is
  kept as the export writes it (partly German).

- **SUD** (B9, 2026-12-18): the setup data comes from the knowhowAi patents
  DB, not from the export: the full export has no setup field, and the copy
  of `lenses.sqlite` in git since V0009 is byte-identical to knowhowAi's.
  B9 copies by design id (the export's construction key); a later update of
  `lenses.sqlite` is a new decision (UR).
- **SUM** (B9): a design the export merged into another (`merged_design_ids`,
  48; 42 with other surfaces, e.g. a second example of the same patent) is
  not copied: the construction gets the setup of the design that names it;
  the others are listed in the B9 findings and stay in the source.
- **SUV** (B9): the design-level values of the source (focal length,
  aperture, field, back focus of the example, the conic convention, the
  German check notes) are not stored: the construction has no field for
  them and LS keeps no calculation results; they stay in `lenses.sqlite`.
- **LNP** (B10, 2026-12-18): a line member whose model has another producer
  than the line (6: five Olympus M.Zuiko PRO models in OM Digital's line PRO,
  the Leitz Super-Angulon-R 21 mm in Schneider's line Kleinbild) is stored as
  the export gives it and listed: a line may hold a model a partner made.
- **LNS** (B10, XF P3): the export's `system_lines` need no row: 34 are lines
  of `lines.yaml`, 104 point to a mount and 5 to a Nikon F generation, whose
  lenses are on them since B2 / B3; each is counted as placed when its target
  exists.
- **LNB** (B10, ML): the 212 bauart lines are no lines: 104 gave their type to
  the constructions in B8, 108 mix several types and give nothing (one entry
  on the review list).
- **PX** (user, round 131, 2026-12-18): the broken knowhowAi price of
  `mc-rf-rokkor-1600mm-f11-1974` (`used_usd: $3,9955`, skipped by B5)
  is corrected in knowhowAi by the photography Claude; photracs takes
  it with the next price import. **Result:** the value is malformed in
  the source itself (local thelensdb copy of 2026-12-05:
  `"price":"$3,9955"`), no other local source has a price, so nothing
  was corrected; the photography Claude asks the user whether to empty
  it with a note. photracs keeps treating it as unreadable (skipped).
- **BG1** (user, round 131, 2026-12-18; bug found in the end-of-track-A
  review, F1): a saved lens moved off the Shutter mount keeps its
  shutter options in a hidden table, and deleting the lens is then
  refused (`DataFormPersistenceService.java` does not write hidden
  grids; `ReferenceGuard` in `GridDataService.java`). **Fix A:** the
  shutter-options table stays visible while it has rows, also off the
  Shutter mount, so the options can be seen and removed. Queued as
  Work phase LM-BG1 (starts on the user's Start).
  - **Done 2026-12-18** (Work phase LM-BG1, started by SB, round 140).
    Framework: the visibility rule of a GRID element gets the table's
    stored row count for the record (`InjectionContext.getGridRowCount()`,
    `null` in every other expression; 0 for a record not saved yet).
    `DataFormEvaluationService` counts it before the rule runs
    (`GridSurfaceResolver.resolveRows` + `FilterExecutor.countMatching`),
    because expressions run on their own threads without the database.
    Config: `V0063__shutter_options_visible_with_rows.py` rewrites the
    snippet `lensHasShutterMount` to "on a SHUTTER mount *or* rows > 0"
    (checks V0037's body and that only `lensForm.shutterOptions` uses
    it); applied to both DBs.
    Hidden-grid saving is unchanged; the mount form's `adapters` table
    (rule `mountIsAdapterSystem`) keeps its rule as it is (changed in AD, below). After the
    last row is deleted the table stays on screen (empty) until the
    form is evaluated again (reopened, or the mount changed). Tests:
    backend `LensShutterScreensTest`
    (`aLensMovedOffTheShutterMountShowsItsOptionsUntilTheyAreGone`; the
    mount-change check now expects lens 535 to keep its table), UI
    `ShutterScreensTest` (a new Telastan lens on Shutter with an option,
    moved to M42 and saved: the table shows the option, it is deleted,
    then the lens is deleted from the Lenses list).
- **AD** (user, round 141, 2026-12-18, "fix it the same way"): the
  mount form's `adapters` table has the same gap as BG1: a mount changed
  away from the kind ADAPTER_SYSTEM keeps its adapter rows in a hidden
  table (rule `mountIsAdapterSystem`), out of reach. **Fix A** as BG1:
  the table stays visible while it has rows.
  - **Done 2026-12-18** (Work phase LM-AD). No framework change: the rule
    uses BG1's `InjectionContext.getGridRowCount()`. Config:
    `V0064__mount_adapters_visible_with_rows.py` rewrites the snippet
    `mountIsAdapterSystem` to "kind ADAPTER_SYSTEM *or* rows > 0"
    (checks V0046's body and description and that only
    `cameraLensMount.adapters` uses it, so the shared snippet could be
    changed in place); applied to both DBs. As in BG1,
    after the last row is deleted the table stays on screen (empty) until
    the form is evaluated again. Tests: backend
    `LensMountsAndFormatsTest`
    (`aMountChangedAwayFromAdapterSystemShowsItsAdaptersUntilTheyAreGone`:
    Soligor T4 gets an adapter, its kind is changed to THREAD and saved,
    the table shows the row, the row is deleted, the table is hidden),
    UI `MountsAndFormatsTest` (the same on the Soligor T4 form, made and
    undone in the test since the snapshot has no adapters; the kind is
    set back at the end).
- **CL** (user, round 3 of the cleaned-up topic, 2026-12-18): the spec
  is condensed after the build (6,553 → 5,182 lines; only process text
  purged, every ID and decision kept, checked mechanically); the titles
  of L18 and L18.19 say "built"; the L18.2 picture is redrawn from the
  built code.
