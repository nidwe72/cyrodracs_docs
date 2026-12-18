---
area: configuration-model
status: done
shipped: 2026-12-18
topic: "Lenses: companies with roles and name history, lens models, one lens per mount, one-time migration"
status_note: "lens model update decided 2026-12-16, being built (L18; phase plan L18.19): R0 dev test rows removed 2026-12-17 (V0022); P1 safety net tests 2026-12-17; A0 menu groups 2026-12-17 (V0023); A1a mount kinds and application area 2026-12-17 (V0024); A1b mount and lens screens 2026-12-17 (V0025); A2a one certainty list on the lens 2026-12-17 (V0026); A2b model dating fields and data 2026-12-17 (V0027, R1 answer Q1 applied); A2c model dating on the form, lists and caption 2026-12-17 (V0028); A2d model year, year_to and doubtful dropped 2026-12-17 (V0029); A3a-1 versions and generations, schema and data 2026-12-17 (V0030); A3a-2 versions and generations on the screens 2026-12-17 (V0031); A3b-1 focal and aperture on the lens, lens key on version, mount, generation, focal and area 2026-12-17 (V0032, FK2); A3b-2 focal and aperture on the lens form and list, gone from the model form and list 2026-12-17 (V0033); A3c-1 model focal fields and focal / aperture text dropped 2026-12-17 (V0034, FT); A3c-2 lens model link dropped, lenses added in the version form, read-only lens overview on the model form, no add button on the lenses list 2026-12-17 (V0035, IL, VS); A4a shutter tables, company unknown with the shutter-producer role, the unknown shutter and 625 option rows 2026-12-17 (V0036, USP, SR); A4b shutter screens (option table on Shutter lenses, Shutters list with sizes, shutter-producer role on the company form) 2026-12-17 (V0037), track A done; B0 export importer (tools/importer), Source and SourceKeyHistory (V0039, applied by the user with the backend stopped), pilot import clean on a DB copy 2026-12-17; B5 market prices 2026-12-17 (V0040: 3,766 prices, 3,765 thelensdb sources, 111 skipped; V0041: price table on the model form, Sources list); B1 dating details and new models 2026-12-18 (full export snapshot; V0042: the export dating on all models, 210 new models with version /v1; V0043: the eight dating fields on the lens and its form instead of from_year / to_year); B2 real mounts, generations, formats 2026-12-18 (V0044: 109 market prices of the new models; V0045: 34 image formats, 5 Fuji mounts, kinds of Visoflex, Mamiya C, Ricoh GXR, the generations of Leica R and Nikon F, adapter table, mount kind NOT NULL; V0046: thread size, default format, note and adapters on the mount form, format and image circle on the model form, Image Formats list); B7 names, model texts and model relations 2026-12-18 (V0047: summary on all 7,999 models, description, the English note of the source notes, milestone reasons, 579 names, 419 model relations incl. 295 SUCCESSOR; V0048: texts, name and relation tables on the model form); B6 companies, brands, builders 2026-12-18 (V0049: 123 new companies, 312 company relations, rare relation kinds as company notes, the brand Voigtländer with 3 ownerships, 321 builders; V0050: note, relations both ways and brand ownerships on the company form, Brands list, sold under and builders on the model form), B-Run 2 done; B3 versions, lenses, lens facts 2026-12-18 (V0051: 9,252 versions, 14,049 lenses, 11,281 of them updated in place, no MV merge, 113 RANGE models split by the export, filter systems, hoods, focus drives, lens notes, order codes, prices when new; V0052: facts and tables on the version and lens forms, converter factor, Master data group); B4 shutter options 2026-12-18 (V0053: 6 shutters of Deckel, Copal and Gauthier with 25 sizes, 99 lenses with a named shutter, 833 options); B6b companies and brands of the export v2 2026-12-18 (V0054: relation direction, 80 relations turned round, 6 rebadging relations, 5 new companies, the brands Contax, Kodak, Miranda, Rollei; V0055: Directed on the relation form and tables), B-Run 3 done; B8 constructions, types, features, patents 2026-12-18 (V0056: 53 construction types, 1,244 patents, 5,421 constructions with features, patent and model links, 145 bare ones for photracs models, design texts and differing counts kept in notes; V0057: Construction menu group, construction, type, patent and feature forms, the model's constructions table; V0058: model element / group counts and design text dropped, NH); B9 lens setup data 2026-12-18 (V0059: 28,733 surfaces, 9,391 aspheric coefficients, 2,356 zoom positions, 9,430 gaps of the 1,347 design constructions, copied 1:1 from the knowhowAi patents DB by design id, the export has none, SUD; V0060: surfaces and zoom positions on the construction form); B10 lens lines 2026-12-18 (V0061: 382 lines, 224 SERIES, 130 GROUP, 28 SYSTEM, with 3,154 members, the 143 system lines placed as the export sorted them; V0062: Lens Lines list and form, the model's lines table), B-Run 4 done, track B built up to B10 (B11-B13 later topics); BG1 shutter-options table visible while it has rows 2026-12-18 (V0063, bug F1 of the track-A review); AD mount adapters table visible while it has rows 2026-12-18 (V0064, same fix as BG1); step 1 built 2026-12-14 in phases L0–L5 (migrations V0007–V0014; implementation notes L5.7, L17), merged into main 2026-12-14; enum fields as dropdowns 2026-12-15 (V0015, L17.6); year fields as year pickers with validity rules 2026-12-15 (V0017, L17.7); lens model focal kind, numbers, note, elements/groups 2026-12-15 (V0018/V0019, L17.8); Camera Role form, role years, dev test rows removed 2026-12-15 (V0020/V0021, L17.9); open points in L8"
---

# Lenses Specification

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
  is not a git repo). Moves with the photo app to `photracs` later.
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

## L18 Lens model update (decided, not built)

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
  photography Claude (knowhowAi), three rubber-duck reviews of the
  model (missing features, the plan, the data readiness), the overall
  UML picture of the topic, and an implementation review of the phase
  plan against the real code and both databases (rounds 90–93), and
  rounds 97–99: two more rubber-duck reviews (review 7 of the whole
  section, review 8 of the phase plan against the code) and a third
  data-readiness review of the export request R1; rounds 100–106: the
  final reviews (review 9 of the domain model, review 10 of the phase
  plan against the code, the fourth data-readiness review of R1);
  round 108: the run layout and review 11 (a last rubber duck on L18
  and the request R1).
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
  shutter) were decided after round 67; ZK, ML, MP, MU, MA, VF, EC, BY
  and NM in round 69 (list in L18.22); UC, AA, EK, PJ, UM, LV, YL, YI,
  SR, VL and KS in rounds 72–75 (list in L18.23); CS, PB, SN, VT, AN,
  CM, SM, LK, CI and SK in rounds 76–77 (list in L18.24); UV, UN, UD,
  UA, UP and UM2 in rounds 79–86, after a review of how the model
  enters the UI (list in L18.26); UE, UL, UR, UF, UK and UO in rounds
  87–88 (list in L18.27; UR changes the import from repeated merges to
  one import per area); IO, IK, IU, IR, IC, IL and IB in rounds 90–93,
  after the implementation review (list in L18.28); EA, MCK, XM, VN,
  VY, ND2, FT, BK, XU, XP, XI and XF in rounds 97–99, after reviews 7
  and 8 and the third data-readiness review (list in L18.29); DS in
  round 103 and MV, MDT, USP, VNO, DS2, PL, XT and VS in round 106,
  after the final reviews 9, 10 and the fourth data-readiness review
  (list in L18.30); CO, AP, LKD, MKN, IP, LN and the run layout in
  round 108, after review 11 (list in L18.31). Each is worked into the
  section it refines.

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

State after round 77, with the version name (VN), the dropped focal
text (FT) and the required lens fields (ND2) of round 99, and the dating
field names (MDT), the model texts (DS, DS2), the version note (VNO),
the relation kind SUCCESSOR (MV) and the company "unknown" for the
unknown shutter (USP) of round 106. Green = new class, white = exists
today, grey = later. In white classes, new fields are written in green.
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
title Lens model update - decided target, L18 - green = new, white = exists, grey = later

package "Companies and brands - WM MB RK PB" {
  class PhotoEquipmentCompany {
    name, fullName, founded / closed
  }
  class CompanyName {
    name, from / to
  }
  class CompanyRelation <<new>> {
    kind : TAKEOVER / MERGER / RENAME / CONTRACT\n DISTRIBUTION / SPIN_OFF / PARTNER
    from / to, certainty
  }
  class Brand <<new>> {
    name - only pure labels, PB
  }
  class BrandOwnership <<new>> {
    kind : OWNER / LICENCE
    from / to
  }
  class CameraLensProducer {
    from / to
  }
  class CameraProducer {
    from / to
  }
  class CameraLensShutterProducer <<new>>
}

package "Lens model, version, lens - VA VK KF MK VF ML MU AA YL VT AN" {
  class CameraLensModel {
    name - focal text dropped in A3c-1, FT
    kind = lens type : NORMAL / WIDE / TELE / MACRO / ZOOM and others - ZK
    <color:#2E7D32>fromEarliest, fromLatest, fromCirca</color>
    <color:#2E7D32>toEarliest, toLatest, toOngoing</color>
    <color:#2E7D32>datingCertainty, datingReason - MDT, L18.12</color>
    <color:#2E7D32>years = span of its versions, later computed - YL</color>
    <color:#2E7D32>summary - one English line, DS DS2</color>
    <color:#2E7D32>description - English intro, long text, DS DS2</color>
    <color:#2E7D32>format, imageCircleMm, converterFactor</color>
    milestone, <color:#2E7D32>milestoneReason</color>, note
  }
  class CameraLensVersion <<new>> {
    name - optional, English, e.g. "II", VN DS2
    label = model name · name - computed, not stored, VN
    dating fields as on the model - empty until the export, VY MDT
    note - plain text, e.g. built-in hood, VNO
    order codes = names of kind CODE - VT
    weightG, diameterMm, lengthMm
    minFocusM, maxMagnification
    apertureBlades, roundedBlades
    smallestAperture - AN
    apertureScale - optional : F_NUMBER\n RELATIVE_EXPOSURE / other old scales - AN
  }
  class CameraLens {
    <color:#2E7D32>focalMin / focalMax</color>
    <color:#2E7D32>largestApertureWide / largestApertureTele - AN</color>
    <color:#2E7D32>focalKind - FK</color>
    <color:#2E7D32>applicationArea : CAMERA / ENLARGER / CINE / PROJECTION - AA</color>
    <color:#2E7D32>  required, default CAMERA - ND2</color>
    fromYear / toYear - exist, empty, swapped in B1
    <color:#2E7D32>dating fields as on the model - B1, MDT</color>
    mountCertainty <color:#2E7D32>: Certainty - required, default UNKNOWN, ND2</color>
    <color:#2E7D32>nameAddition</color>
    <color:#2E7D32>apertureMechanism, stabilised - VF</color>
    <color:#2E7D32>oftenSoldAsKit</color>
  }
  class FilterSystem <<new>>
  class LensHood <<new>> {
    code - HN-1 and others
  }
  class FocusDrive <<new>>
  class CameraLensPrice <<new>> {
    price when new - LF
    amount, currency, year, market, source : Source
  }
  class CameraLensMarketPrice <<new>> {
    low, high, currency, date, source : Source - MU
    versionText - optional
  }
  class CameraLensNote <<new>> {
    kind : COATING / FINISH / EDITION
    from / to, text
  }
  class CameraLensModelRelation <<new>> {
    kind : LICENSED / UNLICENSED_COPY\n BRAND_ONLY / TAKEN_OVER / UNCLEAR\n SUCCESSOR - MV
    from = the copy, licensee or successor
    to = a model, or only a company - optional
    certainty
  }
  class CameraLensModelBuilder <<new>> {
    company or text - only when another\n company built it, PB
    from / to, certainty
  }
  class CameraLensModelName <<new>> {
    kind : ENGRAVED / CATALOGUE / REGIONAL / CODE / FORMER
    from / to
  }
  class CameraLensLine <<new>> {
    name, kind : SERIES / SYSTEM / GROUP - ML
    from / to, note
  }
}

package "Mounts, adapters, formats - PM MK LM OD EC PJ" {
  class CameraLensMount {
    kind : BAYONET / THREAD / BARREL / SHUTTER\n <color:#2E7D32>ATTACHMENT</color> / FIXED / <color:#2E7D32>UNKNOWN</color> / ADAPTER_SYSTEM
    flangeMm, <color:#2E7D32>threadSize</color>
    from / to
  }
  class CameraLensMountGeneration <<new>> {
    name - Pre-AI, AI, AI-S, unknown
    from / to
  }
  class CameraLensAdapter <<new>> {
    from / to
  }
  class ImageFormat <<new>> {
    name, widthMm / heightMm
  }
}

package "Shutters - SH PM US" {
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

package "Construction and lens setup - LS CT SG MD MP" {
  class CameraLensModelConstruction <<new>> {
    kind : OWN_DESIGN / TYPE_EXAMPLE
    certainty
  }
  class CameraLensConstruction <<new>> {
    elementCount / groupCount
    typeCertainty
    designer - person or company, MD
  }
  class CameraLensConstructionPatent <<new>> {
    exampleNumber - MP NM
  }
  class Patent <<new>> {
    number, country, assignee
    inventor, filed / granted, pdfLink
  }
  class CameraLensConstructionType <<new>> {
    name - tree
  }
  class CameraLensFeature <<new>> {
    name
  }
  class CameraLensSurface <<new>> {
    index, radius, thickness
    nd / vd, semiDiameter
    stop, mirror, conic
  }
  class CameraLensAsphericCoefficient <<new>>
  class CameraLensZoomPosition <<new>> {
    focal, backFocus, fNumber
  }
  class CameraLensZoomGap <<new>>
}

package "Cameras - FG PM NM - camera side: later topic, CS CM" {
  class Camera {
    name, releaseYear
    <color:#2E7D32>generic lens type, focal, aperture</color>
  }
  class CameraBuiltInLens <<new>> {
    factoryOption - NM
  }
  class CameraLensMount2CameraProducer
}

package "Collection - IT BY MU SN CI" {
  class CollectionItem <<new>> {
    status : OWNED / WISHED / SOLD
    serialNumber, engraving
    built earliest / latest, certainty, source : Source - BY
    condition, wishReason - CI
    fittedWith - text until MA, CI
  }
  class SerialNumberRange <<new>> {
    company - required, model or line - optional
    method : TABLE / LINEAR - SN
  }
  class SerialNumberReferencePoint <<new>> {
    serial, year, source : Source - SN
  }
  class User <<later>>
  class ItemPrice <<later>>
}

package "Evidence - ND DC SK" {
  enum Certainty <<new>> {
    SURE / PROBABLE / GUESSED / UNKNOWN
  }
  class Source <<new>> {
    title, author, link
    kind : BOOK / ALMANAC / CATALOGUE / DEALER\n EXHIBITION / WEBSITE / DATABASE / OWN_OBSERVATION
  }
  class SourceClaim <<new>> {
    any record + field
    page, note
  }
}

PhotoEquipmentCompany *-- CompanyName
PhotoEquipmentCompany -- CompanyRelation
Brand *-- BrandOwnership
BrandOwnership --> PhotoEquipmentCompany
PhotoEquipmentCompany -- CameraLensProducer
PhotoEquipmentCompany -- CameraProducer
PhotoEquipmentCompany -- CameraLensShutterProducer

CameraLensModel --> Brand : soldUnder - optional
CameraLensModel --> CameraLensProducer : producer
CameraLensModel *-- CameraLensModelBuilder
CameraLensModelBuilder --> PhotoEquipmentCompany
CameraLensModel *-- CameraLensModelName
CameraLensModel -- CameraLensModelRelation : from / to
CameraLensModelRelation --> PhotoEquipmentCompany : toCompany - optional
CameraLensLine --> CameraLensProducer
CameraLensLine --> CameraLensLine : parent - a GROUP line
CameraLensLine "*" -- "*" CameraLensModel : CameraLensLineMember
CameraLensModel --> ImageFormat
CameraLensModel *-- CameraLensModelConstruction
CameraLensModelConstruction --> CameraLensConstruction
CameraLensModel "1" *-- "1..*" CameraLensVersion
CameraLensVersion "1" *-- "*" CameraLens
CameraLensVersion "*" -- "*" FilterSystem : CameraLensVersionFilterSystem - VT
CameraLensModelName --> CameraLensVersion : version - kind CODE, VT

CameraLens --> CameraLensMount
CameraLens --> CameraLensMountGeneration
CameraLens *-- CameraLensNote
CameraLens *-- CameraLensShutterOption : mount kind SHUTTER
CameraLensVersion --> LensHood
CameraLens --> FocusDrive
CameraLensVersion *-- CameraLensPrice
CameraLensModel *-- CameraLensMarketPrice
CameraLensMount *-- CameraLensMountGeneration
CameraLensMount --> ImageFormat : default
CameraLensMount --> CameraProducer : producer - role link, SF
CameraLensAdapter --> CameraLensMount : system
CameraLensAdapter --> CameraLensMount : camera mount

CameraLensShutterProducer *-- CameraLensShutter
CameraLensShutter *-- CameraLensShutterSize
CameraLensShutterOption --> CameraLensShutterSize

CameraLensConstruction --> CameraLensConstructionType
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
Camera ..> CameraLens : usuallySoldWith - optional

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
  repository, configuration rows and tests.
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
No export exists yet (review 6). The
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

### L18.19 Phase plan (decided order IO, phases not yet started)

**Decided order** (decision IO, round 93), from the implementation
review of 2026-12-16 (rubber duck on the real code and both databases;
it replaces the track A plan of review 6, which was written on the
state of round 69). **Started 2026-12-17: R0 done** (V0022; both
ledgers end at V0022 since then). Counts were re-run with
sqlite3 on the dev DB and the snapshot; where they differ, dev comes
first. Both ledgers end at V0021, the next script is V0022. Rounds
97–99 worked in reviews 7 and 8 (rubber ducks on the whole section and
on this plan against the code): decisions EA, MCK, XM, VN, VY, ND2, FT,
BK and XU (L18.29) and the review 8 fixes (A0 test helper and group
codes, empty certainty in A1a, missing pinned tests, area NOT NULL, P1
gaps, A3a-2 steps, A3c split). Counts were re-run on both DBs on
2026-12-17. Round 106 worked in the final reviews 9 and 10: decisions
MDT (dating field names, A2b), XT (X-Mount tests move in P1), VS (no
"+" on the `lenses` list after A3c-2), USP (company "unknown", A4a),
MV (model merge in B3), PL (pilot as a test) and the review 10 fixes
(pinned tests with corrected lines, schema-drift test against
`sqlite_master`, script-side assertions in A1a, rollback, estimates;
L18.30). Round 108 decided the **run layout** (end of this section):
the touch point T0, Runs 1–5 for track A and B-Runs 1–4 for track B,
the commit rule CO, A4a / A4b at the end of Run 5 (AP), and LKD, MKN,
IP and LN; the review 11 fixes are applied (L18.31).

**Order** (IO): R1 (export request) in parallel; then P1, A0, A1a,
A1b, A2a–A2d, A3a-1, A3a-2, A3b-1, A3b-2, A3c-1, A3c-2, A4a, A4b. A4
needs only A1a, A2a and A0; it runs at the end of Run 5 (decision AP,
round 108), so V0036 / V0037 stay in number order. Mock-ups first before A2c (dating block) and A3a-2
(model form with two tables). R0 goes first (IR). A5 is dropped: UN
says no empty lists.

**Total:** 17 build phases plus R1, about 29–30 h, about four days at
the CW51A pace (one to two hours per phase). Round 99 added about 3 h:
P1 +0.5 h, A1a +0.5 h (X-Mount test fixtures), A3a-2 +1 h, A3c split
+1 h (review 8). Round 106 added about 2.5 h (review 10): P1 +1.5 h
(the X-Mount test move of XT, about 70 references in 7 classes, and the
`sqlite_master` drift test); A1a keeps 2.5 h (its X-Mount half hour
moves to P1, the script assertions and pinned tests take it); A2d and
A3c-1 +0.5 h each (pinned compile fixes). One UI run takes about 5 min;
the fixed steps of every phase take about 20–30 min. Review 6 had said
"about 6 sessions" for track A; that did not count `test-config.sql`,
the UI tests or the expand / contract splits.

| # | Phase | Script | Visible result | Size | Depends on |
|---|---|---|---|---|---|
| R0 | Dev test rows removed (IR) | V0022 | – | 0.5 h | – |
| R1 | Export request sent (text only) | – | – | 0.5 h | – |
| P1 | Safety net: compile guard, rule run, schema-drift test, pinned-test list, count pattern; X-Mount tests move to Pentax (XT) | – | – | 3 h | – |
| A0 | Menu groups for today's 10 lists (UN, IC) | V0023 | grouped menu | 1 h | P1 |
| A1a | Mount kinds and application area: schema and data | V0024 | Unknown mount with 666 lenses, 125 mounts, 11,296 lenses | 2.5 h | P1 |
| A1b | Mount and lens screens for A1 | V0025 | kind on the mount form and list; area on the lens form and list | 1.5 h | A1a |
| A2a | One certainty list (`Certainty`) on the lens | V0026 | SURE / PROBABLE / GUESSED / UNKNOWN drop-down | 1 h | A1a |
| A2b | Model dating: new fields and data (expand) | V0027 | – (data only) | 1.5 h | A2a |
| A2c | Model dating on the form, list and rules | V0028 | dating group on the model form | 2 h | A2b, mock-up |
| A2d | Contract: drop model `year`, `year_to`, `doubtful` | V0029 | Doubtful column gone | 1.5 h | A2c |
| A3a-1 | Versions and generations: schema and data | V0030 | – | 2 h | A1a, A2d |
| A3a-2 | Versions and generations on the screens (UV, UE) | V0031 | versions table, version form, generation select | 2.5–3 h | A3a-1, mock-up |
| A3b-1 | Focal and aperture on the lens: data and key index | V0032 | – | 1.5 h | A3a-1, P1 |
| A3b-2 | Focal and aperture: screens and rules move to the lens | V0033 | focal fields on the lens form and list | 2 h | A3b-1 |
| A3c-1 | Contract: drop the model focal fields and focal / aperture text (FT) | V0034 | model form without focal | 1.5 h | A3b-2 |
| A3c-2 | Contract: drop `lens.model_id` (IL) | V0035 | lenses read-only on the model form; no "+" on the `lenses` list (VS) | 2 h | A3c-1, A3a-2 |
| A4a | Shutter tables, company "unknown", unknown shutter, 625 option rows (USP) | V0036 | – | 1.5 h | A1a, A2a |
| A4b | Shutter screens: option table, shutters list | V0037 | option table on Shutter lenses | 1.5 h | A4a, A0 |

**Every phase** also does these steps (not repeated below). **Step 0
(decision BK):** stop the dev backend on port 8090 first (check with
`pgrep -f CyrodracsApplication`). It runs with `spring-boot:run` and
devtools, so `./mvnw test` recompiling `target/classes` would restart
it, and old code would re-add dropped columns (review 8). Start it again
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
difference when a count does not match.

**Preparation.**

- **R0 Dev test rows removed — V0022** (decision IR; reverses DD's
  "later todo").
  - Goal: dev and snapshot hold the same rows, so no script needs a
    "+1 on dev" offset. The user sees nothing.
  - Steps: V0021's pattern (each row checked by id and values, children
    first): lens 11312, model 7790 "TestLensModel", lens producer 322,
    camera producer 14. Company 324 "testCP001" stays (in both DBs,
    used by tests). Nothing to do on the snapshot.
  - Tests: none change (tests run on the snapshot).
  - Done when: dev counts = snapshot counts (7,789 models, 11,311
    lenses, 321 lens producers, 13 camera producers); both ledgers hold
    V0022.
  - **Done 2026-12-17** (Run 1). `V0022__remove_dev_test_rows_2.py`
    copies V0021 (each row checked by id and values, children first,
    a still-pointing row stops it); it also checks
    `camera_lens_mount.producer_id`, which V0021 did not. Dry run, then
    `tools/apply-migrations.sh` on both DBs (backups
    `cyrodracs_db/backups/*_20261217_011443_pre_V0022.db`): dev lost the
    four rows, the snapshot only got its ledger row. Both DBs now hold
    7,789 models, 11,311 lenses, 321 lens producers, 13 camera
    producers and 325 companies (324 "testCP001" kept).
- **R1 Export request (no code).**
  - Goal: start the longest lead time now, in parallel to track A.
  - Steps: send the brief (five-maker pilot, file order KS, L18.18) with
    the added questions: what the source's `year_min` / `year_max`
    mean (IB maps them to from earliest / from latest, to be confirmed
    here); the kinds of the small mounts Visoflex, Ricoh GXR and Mamiya
    C (IK, SM, MCK), and that `fujica-x` and `fujifilm-x` come with
    their kinds (XM). The key spelling (area suffix, Unknown mount key,
    item keys, patent keys) is settled by us (XP, XU, XI, XF) and only
    stated in the request; prices are not requested (XF, P6). Also in
    the request (round 106): the English model `summary` and
    `description` with their skip rules (DS, DS2); English version
    names (DS2) and the version `note` (VNO); the merge-or-SUCCESSOR
    rule for models that are really versions (MV); the dating fields
    of MDT; the pilot as a test import (PL); the `replaces` rule, new
    and split models, the file names `lens_model_dating.yaml` /
    `lens_model.yaml` and the hand-back format (L18.18). Round 108
    adds: the source notes into their fields (LN), what a merged
    model's records hold and which file a split model's record comes
    in (review 11 F4, F5); it drops `focal_text` (F1, FT) and the
    line-kind row (LKD).
  - When: at T0, before Run 1 (run layout below), so its lead time runs
    parallel to all of track A.
  - Done when: sent; the parley topic notes the date.
- **P1 Safety net** (former R3, R5, R6; no script).
  - Goal: a moved getter or binding fails a test, not a form the user
    opens.
  - Steps: new backend test `StoredExpressionsCompileTest`: every stored
    `Expression` body through `CompileCheckService.check(...)`, the 23
    of the app config (21 INJECTABLE_CLASS, 2 INJECTABLE_SNIPPET, same
    in both DBs) **and** the 10 of `test-config.sql` (ids from 100000);
    it also asserts that `ConfigIntegrityChecker` reports no issues for
    any form, with an allow-list of exactly one known warning today
    (LIST_VIEW_EXPRESSION_FILTER on the test view
    `e2eExpressionProvider`, review 8). A compile check does not catch
    a wrong entity cast (`(CameraLensModel) …getEditorEntity()` left on
    `lensForm` compiles, then fails at runtime), so a second test runs
    every validity and visibility rule of every app form once on one
    stored record (it generalizes
    `YearRulesTest.everyStoredRecordPassesEveryRuleOfItsForm`). A third,
    schema-drift test (like `SeederTypesMatchSnapshotTest`) has two
    parts: (a) it compares the tables and columns of the snapshot file
    with the test copy after Spring has started, which catches a column
    that `ddl-auto=update` added; (b) it compares the entity
    annotations (`@Index` and `@UniqueConstraint`, names and columns)
    with the indexes in `sqlite_master`, which catches an index the
    entity declares but no script created. Hibernate does not add
    unique constraints to existing SQLite tables
    (`DataFormPersistenceService:607`), so a file compare alone sees
    nothing (review 10). Today `CameraLensMount2CameraProducer`
    declares a `@UniqueConstraint` (`CameraLensMount2CameraProducer.java:7`)
    that neither DB has: it goes on the test's allow-list. A3b-1
    adds `uk_camera_lens_key` to it: SQLite reports the expression
    column `ifnull(focal_min,-1)` with cid −2 and no name
    (`pragma_index_info`), so the entity's `focal_min` cannot match
    (review 11 F7).
    Frozen counts: a fixed dict per DB in each script (V0018
    `EXPECTED`); with R0 there is no dev offset. The pinned tests per
    phase are listed in the phase blocks below.
  - **X-Mount test move** (decision XT, round 106): the tests that use
    mount 3 "X-Mount" move to Pentax here, before A1a, as a tests-only
    step that is green on today's data; A1a stays a pure data phase.
    Pentax has the same shape as Fujifilm today: mapping 5 → its own
    Pentax K (`mount:pentax-k`) and mapping 2 → M42 (invented by Zeiss
    Ikon) (checked in both DBs, 2026-12-17). Where a test uses Pentax K
    as the "foreign" mount today, it takes Nikon F (mount 4) instead.
    Concerned (about 70 references in 7 classes, review 10):
    `KnownRows.X_MOUNT_ID` (deleted), `GridDataEndToEndTest`,
    `FilteredEntitySelectEndToEndTest` (e.g. `:157–159`),
    `PickerCandidatesEndToEndTest` (the "invented by" sets at `:122`,
    `:214`, `:233`, `:284`, `:316`, `:345`),
    `PendingDotPathResolverServiceTest:154–173`,
    `FujiLensMountInsertTest:29,42,49`, `SearchableSelectTest:111–115`
    (Fujifilm's 2 mappings) and UI `ParentChildTest:76,91` ("Pentax K
    (Pentax)").
  - Done when: the test is green on today's data and turns red when a
    body calls an unknown getter (checked once by hand); no test names
    X-Mount or `X_MOUNT_ID`.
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
    camera_producer_id)` and `uk_camera_lens_key` for A3b-1). Hand check
    with a broken copy (`-Dtest.db.source`, `-Dtest.config.sql`): an
    unknown getter, a wrong `(CameraLensModel)` cast on `lensFromYearValid`,
    a dropped column and a dropped index each turned the matching test
    red. XT: the X-Mount tests moved to Pentax (M42 + Pentax K, inventors
    Zeiss Ikon + Pentax, typeahead "Pent" / "1919"; Nikon F as the
    excluded mount), `KnownRows` deleted (it held only `X_MOUNT_ID`),
    `FilteredEntitySelectEndToEndTest`'s Fuji options test merged into
    its Pentax one; tests that use Fujifilm without X-Mount (e.g. a
    Fuji camera with the Pentax K mapping refused) stay. UI
    `ParentChildTest` picks "Pentax K (Pentax)".
- **R2, R4, R7.** R2 (decide the open points) is done by rounds 72–93.
  R4 (shared column-swap helper) is replaced by a copy of the helper in
  each script (ledger checksum, above). R7 (export importer) moves to
  track B as **B0** (IB): it cannot be tested without the real sample.

**Track A: today's data.**

- **A0 Menu groups — V0023** (UN, IC).
  - Goal: the menu shows groups before new lists arrive.
  - User sees: today's 10 lists in groups: Lenses (lenses, lensModels),
    Mounts and shutters (cameraLensMounts, lensMountMappings),
    Companies (companies, cameraProducers), and the 8th group
    **Cameras** (cameras, Nikon, Minolta, Chinon Cameras; IC).
  - Steps: ViewNodes of ViewNodeType `GROUP` with a ViewNodeLabel under
    the root, with the codes `grpLenses`, `grpMounts`, `grpCompanies`
    and `grpCameras` (the codes `lenses`, `companies` and `cameras`
    already exist, and view codes must be unique); re-parent the ten
    list view nodes, found by code (today ids 21, 22, 35, 48, 61, 73,
    103, 172, 211, 239 in both DBs). No `Db.move`: after A0
    the root holds only the 4 groups (and `e2e` in tests), and the order
    inside each group already follows the ids (review 8). No production
    Java or Flutter change (GROUP already works, `app_view.dart`).
  - Tests: backend `LensModelFormTest:85` reads
    `getViewTree().get(code)`, which holds only root nodes; its helper
    must search recursively, as `ViewNodeAllowAddTest:25` does (review
    8). `AppLoadsTest:40–47` checks only root codes: it walks the
    children too (review 10). UI `LensListTest:43` pins the first four menu codes and
    changes; check that the testkit's `EntityList.open` still reaches
    every node (the menu is a `ListView`, off-screen nodes may have no
    semantics node).
  - Done when: all UI tests are green and the walk-through reaches every
    list.
  - **Done 2026-12-17** (Run 1). `V0023__menu_groups.py` (copy of
    V0019's `Db` helper without `move`) finds the root and the ten list
    views by code, stops unless the root holds exactly these ten and no
    `grp*` view exists, adds the four GROUP view nodes with their
    ViewNodeType and ViewNodeLabel (ids 1031, 1034, 1037, 1040 in both
    DBs; labels "Lenses", "Mounts and shutters", "Companies",
    "Cameras") and only changes the lists' parent. Dry run, then
    `tools/apply-migrations.sh` on both DBs (backups
    `cyrodracs_db/backups/*_20261217_013557_pre_V0023.db`). Tests:
    `LensModelFormTest.view` searches the tree recursively;
    UI `AppLoadsTest` walks the children (5 levels, test-config's `e2e`
    group included); UI `LensListTest` now pins the first 14 menu
    codes (4 groups and their lists, renamed
    `theMenuShowsTheFourGroupsWithTheirLists`). `EntityList.open` reaches
    every list (UI tests green; the 1600×1000 viewport shows the whole
    menu). No production Java or Flutter change. Docs: the concept page
    `concepts/screens-and-navigation.md` (view tree table with a group
    column) and the two schematic menus (`screens-form-on-list.svg`,
    `anatomy-list-view.svg`) show the groups; the docs extension
    `configmap.py` read only the views under the root and now also takes
    the views inside a GROUP as elements (`children = {…}`; `:per-view:`
    skips groups), else the build fails on `:focus: ViewNode:Nikon`.
    Seen once: the walk-through's grid row test on `e2eVPModels`
    timed out waiting for the delete dialog (new row at the bottom edge
    of the grid); green on the reruns, not related to the menu.
- **A1a Mount kinds and application area: schema and data — V0024**
  (PM, MK, EC, FG, PJ, AA, UA, UM, IU, IK, EA, MCK, XM, XU, XP, ND2).
  - Goal: every lens has a mount and an application area; the mount
    kind only says how a lens attaches.
  - User sees: mount 53 is "Unknown mount" with 666 lenses; 125 mounts
    (X-Mount is gone); the 15 Rollei duplicates are gone; 7 mount
    mappings instead of 9.
  - Steps (one transaction): PRAGMA-guarded `application_area`
    **NOT NULL DEFAULT 'CAMERA'** with CHECK (CAMERA, ENLARGER, CINE,
    PROJECTION) (ND2; SQLite accepts it, existing rows get CAMERA and a
    NULL insert is refused, review 8); areas in this order: mount 31 →
    CINE (34), 104 → PROJECTION (4), 41 → ENLARGER (55); then, only
    `WHERE application_area = 'CAMERA'`, ENLARGER for every lens on
    mount 67 "M39 enlarger" (14) and every lens whose model has lens
    type ENLARGER (39: Leica screw mount 18, Barrel 12, no mount 7,
    Exakta 2; EA; the one ENLARGER-type lens on Projection stays
    PROJECTION, review 10); all others CAMERA. Totals: CAMERA
    11,150, ENLARGER 108, CINE 34, PROJECTION 4 (L18.18). Delete the 15
    lenses on Fixed (43) whose model also has a lens on Rollei SLX/6000
    (112), all CERTAIN; drop `uk_camera_lens_model_mount`; move the 522
    mountless lenses and those of 31 / 41 / 104 to mount 53 (51 + 522 +
    55 + 34 + 4 = 666); **set the mount certainty of all 666 to empty
    (NULL)**, the 51 already there included: UNKNOWN cannot be stored
    yet, A2a maps empty → UNKNOWN (IU, review 8); create
    `uk_camera_lens_model_mount_area` (model, mount, area; no
    duplicates, checked); column swap of `camera_lens_mount.kind` to
    BAYONET, THREAD, BARREL, SHUTTER, ATTACHMENT, FIXED, UNKNOWN,
    ADAPTER_SYSTEM, **NULL allowed** (IK); 13 / 25 / 33 / 107 →
    ATTACHMENT, 67 M39 enlarger → THREAD, 53 → UNKNOWN; Visoflex (124),
    Ricoh GXR (108) and Mamiya C (75, MCK) stay **without a kind** until
    the export's mounts file (IK, SM); rename 53 to "Unknown mount" and
    set its source key `mount:unknown` (XU); delete the two rows of
    `camera_lens_mount_2_camera_producer` that point to mount 3 (ids 6
    → Fujifilm, 9 → "testCP001"), then mount 3 "X-Mount" (XM); delete
    mounts 31, 41, 104. The lens source keys are **not changed** (XP):
    `@interchangeable`, `@none`, `@cine`, `@enlarger` and `@projection`
    stay and serve only as `replaces:` of the export. **The script
    asserts the removal itself** (review 10): it holds the frozen list
    of the 15 deleted lens ids, checks before the delete that exactly
    these 15 match the rule, and checks after it that the count went
    from 11,311 to 11,296 and every other id is still there.
  - Java: `CameraLensMountKind` + ATTACHMENT, UNKNOWN, − ENLARGER,
    CINE, OTHER (only with both DBs migrated); new enum
    `ApplicationArea`, field `CameraLens.applicationArea` (required,
    default CAMERA, ND2); the entity's `@UniqueConstraint` follows the
    new index. Docs: `domainEntities.md`, `framework-vs-app.md`,
    regenerate the GraphQL schema (`build.sh schema`; `CameraLensMount`
    is a GraphQL type).
  - Tests: pinned `LensDataTest:40` (129 → 125 mounts), `:41` (128 →
    125 mounts with a source key), `:43` (11,311 → 11,296 lenses), `:44`
    (522 → 0 without a mount) and `:76–80` (Metrogon: now mount 53 with
    an empty certainty, not "no mount" and UNCLEAR); `LensListTest:80–83`
    expects 522 lenses without a mount and then reads `.get(0)`, so it
    is rewritten, not only given a new number; `LensListTest:57,63–64`
    (11,311 → 11,296); `LensConfigurationTest:137` and
    `LockedSelectEvaluationTest:39` (129 → 125); `YearRulesTest:127`
    (2 × 11,311 → 2 × 11,296); `LensConfigurationTest:161–169`
    (`aLensWithoutMountRendersWithoutError`: the lens moves to "Unknown
    mount", so the mount cell is no longer empty and the caption gains
    " (Unknown mount)", review 10). The X-Mount test fixtures have
    already moved to Pentax in P1 (XT). New tests (XP, review 8 and
    10): (1) no lens has an empty application area; (2) the 15 deleted
    ids are absent and the lens count is 11,296 (JUnit runs on the
    migrated snapshot and cannot see "before": the "before" part is
    asserted by the script, above). Also: kinds per mount; the 666
    lenses on the Unknown mount all have an empty certainty; areas
    11,150 / 108 / 34 / 4. UI `LensListTest:50` (11,311 → 11,296).
  - Done when: both DBs report the frozen counts (lenses 11,296, mounts
    125, mount mappings 7, Fixed 258 → 243, none without a mount, areas
    as above); tests green; `apply-migrations.sh --check` shows nothing
    pending.
  - **Done 2026-12-17** (Run 2). `V0024__mount_kinds_and_application_area.py`
    (no config rows, so no `Db` helper) does all steps in one
    transaction. It first checks the frozen state (lenses 11,311, mounts
    129 with 128 source keys, mappings 9, 522 without a mount; the 15
    touched mounts by id, name, kind, source key and lens count; the
    mapping rows 6 and 9 and that no camera uses them; that every other
    mount's kind exists in the new list), and at the end the frozen
    result (lenses 11,296 with every other id kept, mounts 125 all with
    a source key, mappings 7, Fixed 243, none without a mount, 666 on
    "Unknown mount" all with an empty certainty, areas 11,150 / 108 / 34
    / 4 and 566 / 62 / 34 / 4 on the Unknown mount, kinds; exactly 75,
    108, 124 without a kind). The kind swap is add `kind_new` with the
    new CHECK, copy, `DROP COLUMN kind`, `RENAME COLUMN kind_new TO
    kind` (SQLite rewrites the CHECK; the column is now last in
    `camera_lens_mount`). Kinds after: BAYONET 97, THREAD 11,
    ADAPTER_SYSTEM 6, ATTACHMENT 4, BARREL, SHUTTER, FIXED, UNKNOWN 1
    each, none 3. Dry run on both DBs, then `tools/apply-migrations.sh`
    (backups `cyrodracs_db/backups/*_20261217_020250_pre_V0024.db`);
    same output on both. Java: `CameraLensMountKind` (+ ATTACHMENT,
    UNKNOWN; − ENLARGER, CINE, OTHER), new `ApplicationArea`,
    `CameraLens.applicationArea` (`nullable = false`, default CAMERA),
    `@UniqueConstraint uk_camera_lens_model_mount_area`. Tests: the
    pinned ones as listed (`aLensWithoutMount` →
    `aLensWithoutMountIsOnTheUnknownMount`,
    `lensesWithoutMountAreListedWithAnEmptyMount` →
    `lensesWithoutAKnownMountAreListedOnTheUnknownMount`, filtered by
    mount name, 666; `aLensWithoutMountRendersWithoutError` →
    `aLensOnTheUnknownMountRendersWithoutError`, caption
    "7Artisans MF 12 mm f/2,8 II (Unknown mount)"), the unique-index
    message in `LensEntitiesRoundTripTest`; new in `LensDataTest`:
    `everyLensHasAnApplicationArea`, `theApplicationAreasMatchTheSpec`,
    `theRolleiDuplicatesOnFixedAreGone`,
    `theUnknownMountHoldsTheLensesWithoutAKnownMount` (also no X-Mount,
    Cine, Enlarger, Projection; 7 mappings), `theMountKinds`. UI
    `LensListTest` 11,296. Docs: `domainEntities.md` (CameraLens,
    the two enums), `domain-entities.puml`, `framework-vs-app.md`,
    the overview count, the GraphQL schema snapshot.
- **A1b Mount and lens screens — V0025.**
  - Goal: what A1a changed can be seen and edited.
  - User sees: kind, flange and years on the mount form and list;
    application area on the lens form and list; mount required on the
    lens form.
  - Steps: the mount form `cameraLensMount` has only name and producer
    today, so new SELECT `kind`, INPUT_NUMBER `flangeMm`, YEAR_PICKER
    `fromYear` / `toYear` and their columns in `cameraLensMounts`; on
    `lensForm` a SELECT `applicationArea` with a `Mandatory` row (ND2,
    review 8), and a `Mandatory` row on
    `mount` (else a UI-made lens without a mount slips past the unique
    index, NULLs are distinct in SQLite); column `col_applicationArea`
    in `lenses`. Labels stay element codes (form layout is CW51B).
  - Tests: backend form tests for the options of `kind` and
    `applicationArea`; UI `LensFormsTest` picks an area, the
    walk-through fills the mandatory mount. If the new mount `fromYear`
    / `toYear` pickers get year rules, `YearRulesTest:127–128` gains a
    `cameraLensMount` entry (review 10).
  - Done when: kind and area save from the forms; walk-through green.
  - **Done 2026-12-17** (Run 2). `V0025__mount_and_lens_screens.py`
    (copy of V0019's `Db` helper with `move`) finds both forms and lists
    by code, checks they are as V0019 / V0024 left them, and adds: on
    `cameraLensMount` after producer the SELECT `kind` (not mandatory,
    IK), INPUT_NUMBER `flangeMm`, YEAR_PICKER `fromYear` / `toYear`
    with V0017's year rules as two new expressions `mountFromYearValid`
    / `mountToYearValid` (all 125 stored mounts pass); on
    `cameraLensMounts` the columns Kind, Flange (mm), From year, To year;
    on `lensForm` a `Mandatory` row on `mount` and the mandatory SELECT
    `applicationArea` right after `mount` (`fromYear`, `toYear`,
    `mountCertainty` moved behind it with their rules); on `lenses` the
    column `col_applicationArea` "Application area" right after Mount
    (the seven columns behind it moved). 51 rows inserted, 37 moved,
    same ids in both DBs. Dry run, then `tools/apply-migrations.sh` on
    both DBs (backups `cyrodracs_db/backups/*_20261217_021128_pre_V0025.db`).
    No Java or Flutter change (the entity fields exist since A1a; a new
    lens without area gets the entity default CAMERA, so lens rows
    added through the model's lens table save as before). Tests: new
    backend `MountAndLensScreensTest` (element order, the options of
    `kind` and `applicationArea`, mandatory flags, list columns; kind,
    flange and year saved on M42, the kind can be emptied; a lens
    without mount or area is refused, the area is saved);
    `YearRulesTest` has 16 year pickers and the `cameraLensMount` entry
    (2 × 125); `StoredExpressionsCompileTest` 25 app expressions (23
    INJECTABLE_CLASS); `LensModelFormTest` lenses headers. UI
    `LensFormsTest` picks an area on lens 66 and a kind on mount M42
    (both set back); `LensListTest`'s "+" lens now chooses the area; the
    walk-through fills the mandatory mount and area by itself and gets
    year hints for the mount form. Seen: a new lens form starts with
    the area empty ("(none)"), not CAMERA: the form does not show the
    entity default, so the user picks the area (the mandatory row asks
    for it); rows saved without the area value (model's lens table,
    GraphQL) still get CAMERA.
- **A2a One certainty list on the lens — V0026** (MC, UD).
  - Goal: `Certainty` (SURE, PROBABLE, GUESSED, UNKNOWN) replaces
    `MountCertainty`; the field keeps its name `mountCertainty` (IB).
  - User sees: the lens form drop-down SURE / PROBABLE / GUESSED /
    UNKNOWN.
  - Steps: column swap of `camera_lens.mount_certainty` to **NOT NULL
    DEFAULT 'UNKNOWN'** (ND2): CERTAIN → SURE, PARTLY → PROBABLE,
    UNCLEAR → GUESSED, empty → UNKNOWN. Counts after A1a (with R0, same
    in both DBs, re-checked 2026-12-17): SURE 10,255, PROBABLE 375,
    GUESSED 0 (all 72 UNCLEAR lenses had no mount), UNKNOWN 666 (the
    666 that A1a left empty).
  - Java: enum `Certainty`; `CameraLens.mountCertainty` of type
    `Certainty`, required, default UNKNOWN (ND2); `MountCertainty.java`
    deleted; a `Mandatory` row on the lens form's certainty select.
    Docs as A1a.
  - Tests: pinned `LensConfigurationTest:260`, `EnumOptionsTest:37,61`,
    `LensDataTest:52`, `LensDataTest:78` (Metrogon: empty after A1a,
    UNKNOWN after A2a), `LensEntitiesRoundTripTest:77,85`
    (`MountCertainty.PARTLY` does not compile once the enum is
    deleted); UI `LensFormsTest:79–80,86`, `EnumOptionsTest:44–54`;
    test-config form `e2eLensFields` (binds `mountCertainty`, line
    260). Docs also: `docs/dev/workflows/forms.md:170` lists `CERTAIN`,
    `PARTLY`, `UNCLEAR` (review 10).
  - Done when: the counts match and the four option tests read
    SURE…UNKNOWN.
  - **Done 2026-12-17** (Run 2). `V0026__one_certainty_list.py` (copy
    of V0019's `Db` helper) checks the frozen state first (11,296
    lenses; CERTAIN 10,255, PARTLY 375, UNCLEAR 0, empty 666, all of
    them on mount 53; no index on the column), then swaps the column in
    one transaction: add `mount_certainty_new` NOT NULL DEFAULT
    'UNKNOWN' with the CHECK over SURE, PROBABLE, GUESSED, UNKNOWN, copy
    with the mapping, `DROP COLUMN`, `RENAME COLUMN` (the column is now
    last in `camera_lens`). It checks the result (SURE 10,255, PROBABLE
    375, UNKNOWN 666 = all of the Unknown mount) and, in savepoints that
    are rolled back, that NULL and an old value are refused and a new
    row gets UNKNOWN; then it adds the `Mandatory` row on `lensForm`'s
    `mountCertainty` SELECT (found by code and parent; new row 1131 in
    both DBs). Dry run, then `tools/apply-migrations.sh` on both DBs
    (backups `cyrodracs_db/backups/*_20261217_022725_pre_V0026.db`);
    same output on both. Java: new enum `Certainty`,
    `CameraLens.mountCertainty` of type `Certainty` (`nullable = false`,
    default UNKNOWN), `MountCertainty.java` deleted. `test-config.sql`
    needs no change (`e2eLensFields` binds the field by its kept name).
    Tests: the pinned ones as listed (`LensDataTest` Nikkor SURE,
    Metrogon UNKNOWN, 666 UNKNOWN on the Unknown mount); new
    `LensCertaintyTest` (the mapped counts, NOT NULL with default
    'UNKNOWN', the mandatory dropdown with the four options, a chosen
    certainty is saved, an empty one is refused, a lens saved without
    one gets UNKNOWN). UI `LensFormsTest` and `EnumOptionsTest` read
    SURE…UNKNOWN and save GUESSED / PROBABLE (set back to SURE);
    `LensListTest`'s "+" lens chooses a certainty (a new form starts
    empty, as for the area). Docs: `domainEntities.md` (CameraLens,
    the enum), `domain-entities.puml`, `framework-vs-app.md`,
    `dev/workflows/forms.md`.
- **A2b Model dating: expand and data — V0027** (DC, DF, YI, UM2).
  - Goal: model years become ranges with reason and certainty; the old
    fields stay for one phase. The user sees nothing yet.
  - Steps: PRAGMA-guarded model columns of decision MDT (table in
    L18.12): `from_earliest`, `from_latest`, `from_circa` (NOT NULL
    DEFAULT 0), `to_earliest`, `to_latest`, `to_ongoing` (NOT NULL
    DEFAULT 0), `dating_certainty` (NOT NULL DEFAULT 'UNKNOWN', CHECK
    over `Certainty`), `dating_reason` (varchar(255)). Exact year →
    `from_earliest` = `from_latest` (6,062); `year_to` → `to_earliest`
    = `to_latest` (1,639); the 1,691 ranges from
    `tools/migrations/lenses/lenses.sqlite` (sha-pinned like V0009),
    `year_min` / `year_max` → **`from_earliest` / `from_latest`** (IB,
    asked in R1); the 13 models that also have a `year_to` (e.g. 5273)
    are listed for review. Among them the two Rikenon-P zooms 5273
    `rikenon-p-35-200mm-f4-5.6-1984u` and 5279
    `rikenon-p-75-300mm-f4.5-5.8-1984u` (`year_min` 1984, `year_max`
    1999, `year_to` 1987; the source's `dating` reads "… bis Ende der
    Rikenon-P-Objektive um 1999", so here `year_max` is an end bound)
    get from latest 1999 after to latest 1987. The MDT rules let this
    pass; **no rule fromLatest ≤ toLatest is added** (A2b and
    `YearRulesTest` would fail); R1 asks about them (Q1, review 11
    F9). `from_circa` and `to_ongoing` stay false
    for all (the export adds them, B1). Dating certainty: SURE 2,661,
    PROBABLE 3,401, GUESSED 1,691, UNKNOWN 36. **Fallback** (review
    10): A2b does not wait for the R1 answer; if R1 reads `year_min` /
    `year_max` differently, a new script corrects the 1,691 rows (the
    source file is pinned in git). **No lens dating fields here**: they
    come in B1 (IB, UL).
  - Java: the eight fields on `CameraLensModel` (`datingCertainty`
    required, default UNKNOWN; the two booleans default false).
  - Tests: counts per certainty; earliest = latest for exact years;
    the save rules of MDT hold on every model;
    `LensEntitiesRoundTripTest`.
  - Done when: frozen counts match; every model has a dating
    certainty.
  - **Done 2026-12-17** (Run 3). **R1 answer applied** (knowhowAi
    answer 1, Q1, received 2026-12-17): `year_min` / `year_max` bound
    the year of first appearance → from earliest / from latest (IB
    confirmed); with a sourced `to` (the 13 models with a `year_to`),
    from latest = min(`year_max`, `to`). This changed **2 models**, the
    Rikenon-P zooms 5273 and 5279: from 1984–1987, to 1987 (not from
    latest 1999 as planned above); the other 11 already had `year_max` ≤
    `year_to`, so no fallback script is needed. The answer's certainty
    rule (GUESSED when the upper bound is only the end of a firm, brand,
    mount or line, PROBABLE when it is dated evidence) is not applied
    here: the pinned source has no field saying which kind of bound it
    is, so all 1,691 ranges stay GUESSED as YI says; the export's
    `lens_model_dating.yaml` brings the better certainty (B1).
    `V0027__model_dating.py` (no config rows, so no `Db` helper, as
    V0024) checks the frozen state (7,789 models; year 6,062, year_to
    1,639, doubtful 5,128; every model found in the source by its key,
    its year / year_to equal to the source's), adds the eight MDT
    columns with a PRAGMA guard (an existing column must have the
    intended NOT NULL and default), fills them in one transaction and
    checks the result: SURE 2,661, PROBABLE 3,401, GUESSED 1,691,
    UNKNOWN 36; earliest = latest for every exact year and `year_to`;
    1,691 ranges from `lenses.sqlite` (sha-pinned; 5 with `year_min`
    only, from latest empty; 11 with `year_min` = `year_max`); the MDT
    save rules hold on every model; model 2361 is the L18.12 example;
    NULL and an old certainty value are refused, a new row gets UNKNOWN,
    false, false. Dry run, then `tools/apply-migrations.sh` on both DBs
    (backups `cyrodracs_db/backups/*_20261217_023652_pre_V0027.db`); same
    output on both. Java: the eight fields on `CameraLensModel`
    (`datingCertainty` `nullable = false`, default UNKNOWN; `fromCirca`,
    `toOngoing` `nullable = false`, default false). No form, list or
    Flutter change (A2c); `test-config.sql` unchanged. Tests: new
    `LensModelDatingTest` (counts per certainty, earliest = latest, the
    MDT rules on every model, the Rikenon-P cap, model 2361, the column
    defaults); `LensEntitiesRoundTripTest` round-trips the eight fields;
    `LensConfigurationTest` checks that a model saved through
    `lensModelForm` gets the defaults. Docs: `domainEntities.md`
    (CameraLensModel, Certainty), `domain-entities.puml`.
- **A2c Model dating on the form — V0028.** Mock-up first.
  - Mock-up chosen 2026-12-17 (parley MA2C = A, pictures
    `lens-model-update/blocks/ma2c-a-*.png`): field order from earliest,
    from latest, circa, to earliest, to latest, still made, certainty,
    reason; each tick right after its two years.
  - Goal: the model form edits ranges, not `year` / `yearTo` /
    `doubtful`.
  - User sees: a dating block on the model form (8 fields, in mock-up
    order); dating certainty instead of the Doubtful column.
  - Steps: replace `lensModelForm` elements `year`, `yearTo`,
    `doubtful` and the rules `lensModelYearValid` /
    `lensModelYearToValid` (`Db.move` for the rest) by the save rules
    of MDT (fromEarliest ≤ fromLatest, toEarliest ≤ toLatest,
    fromEarliest ≤ toLatest, ongoing only with empty to years); swap
    the columns
    in `lensModels`; change `model.year` in `lenses`; the caption
    `lensModelCaption` (template and sort field use `year`);
    test-config e2eValidity (`year`, `yearTo` and their bodies) and
    e2eYearPicker.
  - Tests: pinned UI `BooleanCellsTest:37–39` (reads `doubtful`: move
    to another boolean), `YearPickerTest`, `YearFieldsTest`,
    `ValidityRulesTest`, `LensListTest:69` (caption with year),
    `WalkThroughTest:52–53` (hints `lensModelForm.year` and `yearTo`);
    backend `YearRulesTest`, `YearPickerTypeTest`, `ValidityRuleTest`,
    `LensModelFormTest:75–77` (element list with year / yearTo /
    doubtful), `:90–95` (Year and Doubtful headers), `:104–106` (year
    pickers), `LensConfigurationTest:111–116` (sorts `lensModels` by
    year; corrected from `:117–121`, review 10), `:142` (caption regex
    `\(\d{4}\)`) and `:200–223` (`aNewModelIsSavedWithItsPendingLenses`
    sends `"year"` and `"doubtful"` to `lensModelForm` and asserts
    `getDoubtful()`), `LensListTest:61` (row key `model.year`);
    `YearPickerTypeTest:91–98` and `ValidityRuleTest:69–70,135,155–156,181`
    are rewritten here; P1 guard (review 8).
  - Done when: no stored binding, column, template or body names the
    model's `year`, `yearTo` or `doubtful` (grep both DBs and
    test-config).
  - **Done 2026-12-17** (Run 3). `V0028__model_dating_on_the_form.py`
    (copy of V0019's `Db` helper, with a subtree delete) checks the
    state V0019 / V0025 left (form elements, the two year rules used only
    there, the list columns, the caption; found by code and parent),
    then in one transaction: deletes `lensModelForm`'s `year`, `yearTo`,
    `doubtful` with their subtrees and the expressions
    `lensModelYearValid` / `lensModelYearToValid`; inserts after `kind`
    the dating block in MA2C = A order: `fromEarliest`, `fromLatest`
    (YEAR_PICKER), `fromCirca` (CHECKBOX), `toEarliest`, `toLatest`
    (YEAR_PICKER), `toOngoing` (CHECKBOX), `datingCertainty` (SELECT,
    **mandatory**: the column is NOT NULL), `datingReason` (INPUT_STRING);
    `elements` … `lenses` move behind it (`Db.move`, 43 rows). The MDT
    rules are five new validity expressions, one per element, each with
    V0017's year range (1700 .. next year): `lensModelFromEarliestValid`,
    `lensModelFromLatestValid` (not before fromEarliest),
    `lensModelToEarliestValid`, `lensModelToLatestValid` (not before
    toEarliest, not before fromEarliest), `lensModelToOngoingValid` (on
    the tick: "Only with empty toEarliest and toLatest."); no rule
    fromLatest ≤ toLatest (F9). Lists, changed in place: `lensModels`
    Year → **From** (`fromEarliest`), Doubtful → **Dating certainty**
    (`datingCertainty`); `lenses` Year (`model.year`) → **From**
    (`model.fromEarliest`). Caption `lensModelCaption` (gap 7):
    `{{name}}{{#fromEarliest}} ({{fromEarliest}}){{/fromEarliest}}`,
    sorted by name, fromEarliest. The script then asserts that no
    binding of a lens model form, list key, caption part or expression
    body names the model's `year`, `yearTo` or `doubtful` (the Done-when
    grep). Dry run, then `tools/apply-migrations.sh` on both DBs (backups
    `cyrodracs_db/backups/*_20261217_024703_pre_V0028.db`); same output
    on both (ids up to 1242). No Java change (the old fields go in A2d),
    no Flutter change: the block is plain form fields with code labels;
    the green frame of the mock-up only marked the new part (form layout
    is CW51B). `test-config.sql`: `e2eValidity` and `e2eYearPicker` bind
    `fromEarliest` / `toLatest` instead of `year` / `yearTo` (bodies
    `getFromEarliest()` / `getToLatest()`), and the test list
    `e2eYearPickerList` gets a Milestone column for `BooleanCellsTest`
    (the app has no yes/no column any more). Tests: the pinned ones as
    listed (`LensModelFormTest` order, headers, keys and the data fit
    over the new bindings; `LensConfigurationTest` sorts by
    `fromEarliest`, saves a new model with `fromEarliest`, `toOngoing`
    and `datingCertainty`; `YearRulesTest` 18 year pickers, the lens
    model's from pair; `ValidityRuleTest` / `YearPickerTypeTest` on
    `fromEarliest` / `toLatest`; `StoredExpressionsCompileTest` 28 app
    expressions); new `LensModelDatingFormTest` (block order and types,
    the mandatory certainty with its four options, each MDT rule and
    its message on model 2361, saving the dating fields, an empty
    certainty refused, the list columns, the caption "Elmarit-R 35 mm
    f/2,8 (1964)", nothing names the old fields). UI: `YearFieldsTest`
    (toLatest before fromEarliest), `WalkThroughTest` hints for the four
    years and the reason, `BooleanCellsTest` on `e2eYearPickerList`
    (models 261 / 260), `LensModelFocalKindTest` chooses a dating
    certainty for a new model (a new form starts empty). Docs: `gridElement.md` G1.6.11, guide pages
    `concepts/showing-data.md` and `dev/testing.md`.
- **A2d Contract: drop model `year`, `year_to`, `doubtful` — V0029**
  (IB).
  - Steps: DROP COLUMN × 3; the Java fields go in the same commit.
    Nothing is lost (all 1,727 models without an exact year are
    doubtful).
  - Tests: pinned `LensDataTest:56`, `LensDataTest:80` (`getDoubtful`),
    `LensEntitiesRoundTripTest:63–64,70,95,96,105`; and
    `YearPickerTypeTest:91–98`, `ValidityRuleTest:69–70,135,155–156,181`
    if A2c did not already rewrite them (compile failures once the Java
    fields go, review 10).
  - Done when: the columns are gone in both DBs; tests green.
  - **Done 2026-12-17** (Run 3). `V0029__drop_model_year_and_doubtful.py`
    (no config rows touched, so no `Db` helper, as V0024 / V0027) first
    checks that nothing is lost, on the frozen state after V0028: 7,789
    models; the 6,062 exact years are `from_earliest` = `from_latest` =
    `year`, the 1,639 `year_to` are `to_earliest` = `to_latest`, no model
    without `year_to` has to years; `doubtful` is never empty, not
    doubtful (2,661) is exactly SURE, and all 1,727 models without an
    exact year are doubtful; no index, view or trigger names the columns,
    and no stored config row names the model's `year`, `yearTo` or
    `doubtful` (V0028's Done-when check, copied). Then in one
    transaction `ALTER TABLE camera_lens_model DROP COLUMN` `year`,
    `year_to`, `doubtful`, and checks the result (columns gone, the
    eight dating columns kept, same counts per dating certainty,
    `foreign_key_check` / `integrity_check` clean). Dry run, then
    `tools/apply-migrations.sh` on both DBs (backups
    `cyrodracs_db/backups/*_20261217_030510_pre_V0029.db`); same output
    on both. Java: `CameraLensModel` loses `year`, `yearTo`, `doubtful`
    and their accessors (no main code used them since A2c). Tests: the
    pinned ones (`LensDataTest` reads `fromEarliest` / `fromLatest` /
    the dating certainty instead of `getYear()` / `getDoubtful()`,
    `LensEntitiesRoundTripTest` without the three fields);
    `YearPickerTypeTest` and `ValidityRuleTest` needed nothing (A2c had
    rewritten them); `LensModelDatingTest` counted the copy against the
    old columns and now counts it on the dating fields alone (6,062
    SURE / PROBABLE with earliest = latest, 1,639 to years, 1,691
    GUESSED ranges), plus a test that the three columns are gone (the
    schema-drift test also fails if Hibernate re-adds them). No
    Flutter, test-config or UI test change. Docs: `domainEntities.md`
    and `domain-entities.puml` without the three fields.
- **A3a-1 Versions and generations: schema and data — V0030** (VK, VA,
  KN, YL, LV). The user sees nothing yet.
  - Steps: tables `camera_lens_version` (with an optional `name`, VN,
    an optional `note`, VNO, and the same eight dating columns as the
    model, MDT, A2b),
    `camera_lens_mount_generation` as Hibernate exports them (`IF NOT
    EXISTS`, the V0007 way); version source key `<model key>/v1`,
    **name empty** (VN) and **dating fields empty** (VY: the model
    dating stays the one to edit); generation "unknown", key `<mount
    id>#unknown` (every mount has a source key after A1a: X-Mount is
    deleted, XM); lens gets `version_id`, `generation_id`,
    `name_addition` (PRAGMA guard). Data: 7,789 versions, 125
    generations, every lens → its model's version and its mount's
    unknown generation; the lens keeps `model_id` (LV).
  - Java: `CameraLensVersion` (with `name` and `note`, optional, VN,
    VNO; the dating fields as on the model),
    `CameraLensMountGeneration` and repositories; `CameraLens.version`
    and `CameraLens.generation` stay **optional in Java** until A3a-2
    (else `LensEntitiesRoundTripTest`, lenses made at `:75`, `:129`,
    `:133`, breaks here, review 10); `DataFormEntityType` +2,
    `_kEntityValues` +2, `descriptions.yaml` +2 (else `check` fails);
    regenerate the GraphQL schema (`build.sh schema`:
    `DataFormEntityType` is in `schema.graphqls`, review 10). No GraphQL
    `addType`.
  - Tests: every lens has a version of its own model and a generation
    of its own mount.
  - Done when: 0 lenses without a version or generation, 0 whose
    version belongs to another model; all version names and version
    dating fields empty.
  - **Done 2026-12-17** (Run 4). `V0030__versions_and_generations.py`
    (no config rows touched, so no `Db` helper, as V0024 / V0027 /
    V0029) checks the frozen state (7,789 models with distinct `lens:`
    keys, 125 mounts with distinct `mount:` keys, 11,296 lenses all with
    a model and a mount), then in one transaction: `CREATE TABLE IF NOT
    EXISTS` `camera_lens_version` (`model_id` NOT NULL, `name`, `note`
    varchar(1000), the eight MDT columns with V0027's NOT NULL, defaults
    and CHECK, `source_key`) and `camera_lens_mount_generation`
    (`mount_id` NOT NULL, `name`, `from_year`, `to_year`, `source_key`),
    each with an index on its parent column and a unique source-key
    index (an existing table must be empty and have these columns);
    PRAGMA-guarded `camera_lens.version_id`, `generation_id`,
    `name_addition` with indexes `idx_camera_lens_version` /
    `idx_camera_lens_generation`. Data: 7,789 versions `<model
    key>/v1` (name, note and dating empty: circa / ongoing false,
    certainty UNKNOWN by default, VY); 125 generations "unknown" with the
    key `<mount id>#unknown`, the mount id taken from `mount:<id>` (the
    Unknown mount gives `unknown#unknown`); every lens → its model's
    version and its mount's generation, `model_id` kept (LV). The script
    checks the result (one version per model and one generation per
    mount, the keys, 0 lenses without version or generation, 0 whose
    version is of another model or whose generation is of another mount,
    `model_id` unchanged, the indexes; in rolled-back savepoints a
    version without model, an old certainty value, a generation without
    mount and a duplicate version key are refused and a new version
    gets UNKNOWN / false / false; `foreign_key_check` /
    `integrity_check` clean). Dry run, then `tools/apply-migrations.sh`
    on both DBs (backups
    `cyrodracs_db/backups/*_20261217_031514_pre_V0030.db`); same output
    on both. Java: `CameraLensVersion`, `CameraLensMountGeneration` and
    their repositories; `CameraLens.version`, `generation` (optional in
    Java until A3a-2) and `nameAddition`; `DataFormEntityType` +2
    (`CAMERA_LENS_VERSION`, `CAMERA_LENS_MOUNT_GENERATION`),
    `_kEntityValues` +2, `descriptions.yaml` +2, GraphQL schema
    regenerated (`build.sh schema`). No GraphQL `addType`, no
    `test-config.sql` or UI test change. Tests: new
    `LensVersionsAndGenerationsTest` (one version per model with its
    key, empty names and dating, one "unknown" generation per mount,
    every lens on its own model's version and its own mount's
    generation, the Elmarit-R 35 lens read through its version, the
    defaults); `LensEntitiesRoundTripTest` round-trips a version, a
    generation and the name addition; the schema-drift test covers the
    new indexes. Docs: `domainEntities.md`, `domain-entities.puml`.
    The knowhowAi answer Q5 (R1 answer 1) names generations such as
    `nikon-f#pre-ai`, `#ai`, `#ai-s`, `#af`, `#af-d`, `nikon-f#e`
    (from 2008) and `leica-r#1-cam` / `#2-cam` / `#3-cam` / `#r-only` /
    `#rom`: they fit the key format `<mount id>#<slug>`, and the mounts
    `nikon-f` and `leica-r` exist with these ids; they are not imported
    here (real generation lists come in B2).
- **A3a-2 Versions and generations on the screens — V0031** (UV, UE).
  - Mock-up chosen 2026-12-17 (parley MA3A = A, pictures
    `lens-model-update/blocks/ma3a-*.png`): the versions table, then the
    lens table, at the end of the model form after the fields; versions
    table columns Name, From, To, Certainty, Note; lens table columns
    Version, Mount, Generation, From, To, Certainty; version form: model
    (locked), name, the 8 dating fields in the A2c order, note; mount form
    generations table: name, from, to.
  Mock-up first.
  - User sees: on the model form a versions table and the lens table
    with a Version column; a version form; on the mount form a
    generations table; on the lens form Version (filtered by model) and
    Generation (filtered by mount), both required.
  - Steps: new version DataForm and a generation DataForm (the "+" on
    the GRID `generations` needs a row form, review 8); GRID `versions`
    on `lensModelForm` before the lens grid (`Db.move`); GRID
    `generations` on `cameraLensMount`; EntityRenderers for version and
    generation; the version caption is the computed label: model name,
    plus " · " and the version name when it is not empty (VN); filtered
    ENTITY_SELECTs (`filteredEntitySelect.md`) with their FILTER
    expressions and providers (pattern: ids 251 / 261); a new validity
    expression "the version belongs to the lens's model"; `Mandatory`
    on both selects: **version and generation are required on a new
    lens** (IB). The version filter works with the lens's model link
    only until A3c-2; after A3c-2 a lens is added only in its version's
    lens table, where the version is the locked parent (decision VS,
    round 106), so no version select is needed then. No automatic
    "unknown" rows for new models or mounts (UK): the user adds them in
    the tables; a backend test guards "every lens has both". No new
    menu entry.
  - Tests: backend filtered-select candidates; pinned
    `LensModelFormTest:75` (the element list gets `versions`);
    `LensConfigurationTest:182–196` (a lens saved through `lensForm`
    with only model, mount and fromYear) and `:200–223` (`pendingLens`
    sends only `mount`, `:226–231`): both now need version and
    generation (review 10); UI
    `LensListTest:66–80` (creates a lens, so it must now pick a version
    and a generation); UI: add a lens with version and generation;
    walk-through hints for the two selects.
  - Done when: a new lens cannot be saved without version and
    generation, and the version must belong to the model (validity
    rule).
  - **Done 2026-12-17** (Run 4). `V0031__versions_and_generations_on_the_screens.py`
    (copy of V0019's `Db` helper; rows found by code and parent; it checks
    the forms as V0025 / V0028 left them and that none of the new codes
    exists) builds the screens of mock-up MA3A = A: the version form
    `lensVersionForm` (`model` locked when opened from the table, `name`
    optional, the eight dating fields in the A2c order with the five MDT
    rules of V0028 copied for the version, `note` as TEXTAREA) and the
    generation form `lensGenerationForm` (`mount`, `name` mandatory because
    the select shows only the name, `fromYear` / `toYear` with the year
    rules); on `lensModelForm` the GRID `versions` (Name, From =
    `fromEarliest`, To = `toLatest`, Certainty, Note; parent reference
    `model`) right before `lenses` (`Db.move`), and the lens GRID columns
    Version, Mount, Generation, From, To, Certainty; on `cameraLensMount`
    the GRID `generations` (Name, From, To; parent reference `mount`) at the
    end; on `lensForm` the mandatory ENTITY_SELECTs `version` after `model`
    and `generation` after `mount` (the rest moves behind them), with the
    providers `versionsForLens` / `generationsForLens`, the FILTERs
    `lensVersionFilter` / `lensGenerationFilter` (pattern of ids 251 / 261;
    without a model or mount they offer nothing, `isNull("id")`),
    `ReloadOnChangeOf` model / mount, and the validity rule
    `lensVersionOfModel` ("The version must belong to the lens's model.").
    Renderers: `lensVersionCaption` `{{model.name}}{{#name}} ·
    {{name}}{{/name}}` (VN), `lensGenerationCaption` `{{name}}`. The two
    grids have no provider (rows by parent reference, sorted by id). Dry
    run, then `tools/apply-migrations.sh` on both DBs (backups
    `cyrodracs_db/backups/*_20261217_03271?_pre_V0031.db`); same output on
    both (231 rows inserted, 61 moved). Java: `CameraLens.version` and
    `generation` are now required (`optional = false`, `nullable =
    false`); no DB change (SQLite keeps the V0030 columns, every lens has
    both). Tests: new `LensVersionScreensTest` (forms and grids, the
    computed caption, filtered candidates, a new lens refused without
    version, without generation, with a version of another model, with a
    generation of another mount, also when added in the model's table, a
    version added in the versions table and its MDT rule); pinned
    `LensModelFormTest` (element list with `versions`, 6 lens columns),
    `LensConfigurationTest` (the parent-linked lens sends version and
    generation; the pending-lens test became "a new model is saved with
    its pending versions", then a lens with one of them, plus "a pending
    lens without version is refused": a new model has no version a
    pending lens could name), `LensEntitiesRoundTripTest` (the duplicate
    lenses get a version and generation), `LensCertaintyTest`,
    `MountAndLensScreensTest`, `YearRulesTest` (24 year pickers, rule
    runs of the two new forms), `StoredExpressionsCompileTest` (+10
    expressions). UI: `LensListTest` picks Version and Generation; the
    walk-through adds and deletes rows in the two new tables and fills
    the two selects with their first option (no hints needed: without a
    model or mount they offer nothing, after it only the matching rows).
    The first full UI run had one timeout in the test-config table
    `e2eVPModels` (no lens or version involved); the rerun was green.
- **A3b-1 Focal and aperture on the lens: data and key — V0032** (KF,
  FK, AN). The riskiest data step; the user sees nothing yet.
  - Steps: PRAGMA-guarded lens columns `focal_min`, `focal_max`,
    `largest_aperture_wide`, `largest_aperture_tele`, `focal_kind`
    (CHECK); copy from the model to 11,296 lenses (focal kinds UNIFOCAL
    6,793, VARIOFOCAL 2,767, RANGE 847, UNKNOWN 889; the 15 deleted
    Rollei lenses were all UNIFOCAL, re-checked 2026-12-17). Mapping
    (review 9; the history is in L18.20 Q4): model `focal_min` /
    `focal_max` → lens `focal_min` / `focal_max`, model `aperture_min`
    → `largest_aperture_wide`, model `aperture_max` →
    `largest_aperture_tele`, `focal_kind` → `focal_kind`. For UNIFOCAL
    the model's `focal_max` and `aperture_max` are empty, and the lens's
    `focal_max` and `largest_aperture_tele` stay empty too (not copied
    from the min values). Drop the A1a index; create
    `uk_camera_lens_key` on (version, mount, generation,
    `ifnull(focal_min,-1)`, application area) (tested on a snapshot
    copy) and put it on the P1 schema-drift test's allow-list (review
    11 F7). The generation needs no `ifnull`: every lens has one after
    A3a-1 (KN), and the A3a-2 mandatory rows and the backend test
    guard it (review 9).
  - Java (review 10): the entity's `@UniqueConstraint` changes from the
    A1a index to (version, mount, generation, focal_min,
    application area), so a form save checks the new key
    (`DataFormPersistenceService:609–668`). An expression index cannot
    be declared: with an empty focal the app check is skipped
    (`allResolved`) and the user gets the raw SQLite error; a test shows
    that.
  - Tests: values before = after per lens; UNIFOCAL lenses have empty
    `focal_max` and `largest_aperture_tele`; the key refuses a
    duplicate; pinned `LensEntitiesRoundTripTest:122–142` (asserts the
    message "camera_lens.model_id, camera_lens.mount_id"; rewritten for
    the new key, review 10).
  - Done when: every lens's focal values equal its model's (by the
    mapping above).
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
    (no config rows, so no `Db` helper) checks the frozen state (11,296
    lenses, 7,789 models, focal kinds of the lenses' models UNIFOCAL
    6,793 / VARIOFOCAL 2,767 / RANGE 847 / UNKNOWN 889, no UNIFOCAL
    model with a focal_max or aperture_max, every lens with version and
    generation, no two lenses on the new key, the A1a index there), then
    in one transaction: PRAGMA-guarded `focal_kind` (CHECK as on the
    model), `focal_min`, `focal_max`, `largest_aperture_wide`,
    `largest_aperture_tele` (float) and the generated `focal_key` (FK2);
    the copy by the mapping above; `uk_camera_lens_model_mount_area`
    dropped, `uk_camera_lens_key` created. It checks the result (every
    lens's five values equal its model's, the kind counts, UNIFOCAL
    lenses without focal_max / largest_aperture_tele, `focal_key` =
    `ifnull(focal_min,-1)`, the index definition; in rolled-back
    savepoints a second lens on the key of a lens with an empty focal and
    with a focal is refused, another focal is accepted, a wrong focal
    kind is refused; `foreign_key_check` / `integrity_check` clean). The
    first try with the expression index was rolled back (FK2). Dry run,
    then `tools/apply-migrations.sh` on both DBs (backups
    `cyrodracs_db/backups/*_20261217_034942_pre_V0032.db`); same output
    on both. Java: `CameraLens.focalKind`, `focalMin`, `focalMax`,
    `largestApertureWide`, `largestApertureTele` (data only; the screens
    still show the model's fields until A3b-2); `@UniqueConstraint
    uk_camera_lens_key` (version_id, mount_id, generation_id, focal_min,
    application_area). Tests: new `LensFocalOnTheLensTest` (values equal
    the model's by the mapping, kind counts, UNIFOCAL without long end,
    a zoom read through the entity, the index on `focal_key`, a form save
    with an empty focal refused by the database index with the raw SQLite
    error, an edit onto another lens's key refused by the database, see
    the open point in L18.20, another area is another lens); pinned
    `LensEntitiesRoundTripTest` (round trip of the five fields; the
    unique test now checks the new key with an empty and a filled focal,
    another focal and another area); `SchemaDriftTest` allow-list
    comment (FK2).
- **A3b-2 Focal and aperture: screens and rules — V0033.**
  - User sees: focal kind, focal from / to and apertures on the lens
    form and list; the model form loses them.
  - Steps: move the focal expressions (bodies 769–789) from
    `CameraLensModel` to `CameraLens`; the V0019 block on the lens
    form; lens list columns `model.focal*` → own fields; **remove** the
    elements focalKind … apertureTo from `lensModelForm` and the 4 focal
    columns from `lensModels` here (the focal text columns go in A3c-1,
    FT, so they cannot be kept; review 10); test-config e2eValidity
    (`focalMin`, `focalMax`,
    `apertureMax`, a body calling `getFocalMin()`) moves to a
    CAMERA_LENS test form.
  - Tests: UI `LensModelFocalKindTest` rewritten as a lens test,
    `ValidityRulesTest` (focal part), `WalkThroughTest:56–57` (hints
    `focalFrom`, `apertureFrom` move to `lensForm`, review 8); backend
    `LensModelFormTest` (focal kind counts and getters; `:114–259` move
    here), `LensConfigurationTest:207` (focalKind and focalFrom on
    `lensModelForm`), `ValidityRuleTest:71–73,197,204,222` (model focal
    getters, review 10); P1 guard.
  - Done when: the guard is green; no stored config names a model
    focal field.
  - **Done 2026-12-17** (Run 5). `V0033__lens_focal_on_the_screens.py`
    (copy of V0019's `Db` helper, with a subtree delete) checks the state
    V0019 / V0028 / V0031 left (both forms' elements, the five focal
    bindings, the chain `company` → `focalTo` / `apertureTo`, both lists'
    columns and keys, the five expressions with their 6 references; found
    by code and parent), then in one transaction: the five expressions
    (bodies 769–789) are rewritten for `CameraLens` and renamed
    `lensHasFocalRange`, `lensFocalFromValid`, `lensFocalToValid`,
    `lensApertureFromValid`, `lensApertureToValid` (same rules and
    messages; the references follow); the five elements focalKind …
    apertureTo are re-parented to `lensForm` and moved as whole subtrees
    (`Db.move`), the aperture bindings become `largestApertureWide` /
    `largestApertureTele` (AN). The chain needs a read-only relay on the
    lens form too (the frontend empties only direct dependents of a
    changed field), so `lensForm` gets `company`
    (`model.producer.company.name`, reloads on model and focalKind; it
    becomes `version.model…` with A3c-2). Lens form order (no mock-up;
    chosen by Claude: the focal block after the other parts of the lens
    key, form layout is CW51B): model, company, version, mount,
    generation, focalKind, focalFrom, focalTo, apertureFrom, apertureTo,
    applicationArea, fromYear, toYear, mountCertainty. The focal kind stays
    **mandatory** as in the V0019 block, so a new lens now needs one (every
    stored lens has one). `lensModelForm` keeps `company`, without its
    reload on focalKind; `lensModels` loses the four focal columns;
    `lenses` gets a **Focal kind** column before Focal from, and its four
    focal columns read `focalMin`, `focalMax`, `largestApertureWide`,
    `largestApertureTele` instead of `model.*`. The script then asserts
    the Done when: no binding of a CAMERA_LENS_MODEL form, no column of a
    list on such a form names a model focal field, no dotted path,
    caption, sort or search field names `model.focal*` /
    `model.aperture*`, no expression body calls a focal getter of
    `CameraLensModel`. Dry run, then `tools/apply-migrations.sh` on both
    DBs (backups `cyrodracs_db/backups/*_20261217_040109_pre_V0033.db`);
    same output on both (13 rows removed, 9 inserted, 104 moved, ids up
    to 1647). Java: comments only (`CameraLens`, `CameraLensModel`); no
    Flutter change. `test-config.sql`: the focal part of `e2eValidity`
    (`e2eVFocalFrom`, `e2eVFocalTo`, `e2eVApertureTo`, the model-kind
    snippet `e2eIsZoom`) moves to the new CAMERA_LENS test form
    `e2eLensValidity` (ids 100860–100892) with `e2eVFocalKind` (SELECT),
    `e2eVFromYear`, focal to visible by the new snippet `e2eHasFocalRange`
    and reloading on the focal kind, `e2eFocalToNotBelowFrom` on
    `CameraLens`, the locked `largestApertureTele`; list
    `e2eLensValidityList` "E2E Lens validity" (100900–100908). Tests:
    new backend `LensFocalFormTest` (`LensModelFormTest:114–259` moved
    here: order, radio, bindings, the chain on lens 233, the messages on
    lenses 233 / 89, a zoom and a prime saved, a zoom without focal to
    and a lens without focal kind refused, a stored zoom switched to
    UNIFOCAL loses its "to" values; data fit of the five focal elements
    over all 11,296 lenses with the kind counts); `LensModelFormTest`
    (order, headers and keys without focal; the count rules; model data
    fit without focal), `ValidityRuleTest` (focal cases on
    `e2eLensValidity`, lenses 1 / 2), `MountAndLensScreensTest` (lens form
    order, list keys), `LensConfigurationTest` (no focal on the model
    form) and the lens saves of `LensConfigurationTest`,
    `LensCertaintyTest`, `LensVersionScreensTest`,
    `MountAndLensScreensTest`, `LensFocalOnTheLensTest` send a focal kind.
    UI: `LensModelFocalKindTest` → `LensFocalKindTest` (lens 233; a zoom
    and a prime lens of the Telastan on M42 created and deleted),
    `ValidityRulesTest` (decimal year and focal to on
    `e2eLensValidity`), `WalkThroughTest` hints `lensForm.focalFrom` /
    `apertureFrom`, `LensListTest` chooses a focal kind. Testkit (the lens
    form now reaches below the window): `Field` waits after a plain
    select's list closed until its closing animation is over (else the
    form ignores the scroll of the next click and it hits the focal kind
    radio instead of `fromYear`), and clicks a radio again when it did not
    become checked; the walk-through no longer finds a new record by a
    number column (a number filter is a range: "from 50" matched 6,113
    lenses), it takes the chosen model's name (`testing.md` T10). Docs:
    guide page `dev/testing.md` (the new test form). Found: the relay
    `company` shows empty after a focal kind change (open point in
    L18.20, not fixed here).
- **A3c-1 Contract: model focal fields — V0034** (KF, FT). Split from
  the former A3c (review 8: too big for one phase).
  - User sees: nothing new (the form elements and list columns already
    went in A3b-2).
  - Steps: only the DB columns and the Java fields. DROP model `focal_min`, `focal_max`, `aperture_min`,
    `aperture_max`, `focal_kind`, and the text columns `focal` and
    `aperture` (FT; the entity has not mapped them since L17.8). Model
    1491 "Vario-Sonnar T* 28–56 mm f/3.5–6.5 (Contax TVS)" shows why:
    the text "28–56" repeats the numbers 28 / 56 and the name.
  - Java: the model's focal fields go in the same commit.
  - Tests: no stored config names a model focal field (P1 guard);
    pinned compile fixes (review 10): `LensDataTest:60–62`,
    `LensEntitiesRoundTripTest:59–61,94,97–99`, and `ValidityRuleTest`
    and `LensModelFormTest:114–259` if A3b-2 did not already rewrite
    them.
  - Done when: the seven columns are gone in both DBs; tests green.
  - **Done 2026-12-17** (Run 5). `V0034__drop_model_focal_fields.py`
    (no config rows touched, so no `Db` helper, as V0024 / V0029) first
    checks that nothing is lost, on the frozen state after V0033 (same
    in both DBs): 7,789 models, 11,296 lenses, every model has a lens,
    every lens holds its model's five values by the review 9 mapping
    (V0032), the texts counted (focal 7,165, aperture 7,338); no index,
    view or trigger names the columns, and no stored config names a
    model focal field (bindings of `lensModelForm`, column and sort keys
    of `lensModels`, the parts of `lensModelCaption`, a dotted
    `model.focal…` / `model.aperture…` anywhere, an expression body
    calling a focal getter of `CameraLensModel`). Then DROP COLUMN
    `focal_kind`, `focal_min`, `focal_max`, `aperture_min`,
    `aperture_max`, `focal`, `aperture` (the column CHECK on
    `focal_kind` goes with it), and checks the result: 18 columns left,
    the lenses' focal kinds (6,793 / 2,767 / 847 / 889) and filled
    values (focal_min 10,407, focal_max 3,614, largest_aperture_wide
    10,781, largest_aperture_tele 3,569) unchanged, foreign key and
    integrity checks clean. Dry run, then `tools/apply-migrations.sh` on
    both DBs (backups `cyrodracs_db/backups/*_20261217_0437*_pre_V0034.db`);
    same output on both. Java: the five focal fields and their getters
    and setters leave `CameraLensModel` (comment points to the lens).
    No Flutter change; `test-config.sql` unchanged (its focal rules are
    on `CameraLens` since A3b-2). Tests: pinned `LensDataTest` (the
    sample's focal is read from the lens), `LensEntitiesRoundTripTest`
    (no model focal values); `LensFocalOnTheLensTest`: the mapping test
    (it read the model columns) becomes pinned lens counts, and a new
    test asserts the seven columns and the Java fields are gone;
    `ValidityRuleTest` and `LensModelFormTest` were already rewritten in
    A3b-2. Docs: `domainEntities.md` (CameraLensModel, CameraLens),
    `domain-entities.puml`.
- **A3c-2 Contract: `lens.model_id` — V0035** (LV, IL).
  - User sees: the model form shows its **versions (editable)** and a
    **read-only overview of its lenses**; lenses are added and edited
    in the **version form** (IL, UE); the `lenses` list has no "+" (a
    new lens is added in its version's lens table, decision VS).
  - Steps: for `camera_lens.model_id` first drop
    `idx_camera_lens_model` (DROP COLUMN fails while an index holds it;
    tested in review 8; the A1a unique index is already gone in A3b-1,
    and `uk_camera_lens_key` has no `model_id`, review 10), then rewrite
    all paths: the `model.*` columns (13 today: 9 column keys, 2 sort
    fields, 2 renderer fields; fewer by then, after A2c and A3b-2, so
    they are listed by code in this phase) plus the model form's lens grid
    (read-only, through `version.model`; review 8 found that a dotted
    parent reference without "+" is accepted, `ParentReferenceTest:162`,
    so a provider filter may not be needed: settled in the phase),
    DataBinding 532, renderer template 419 and test-config 100427; a
    lens GRID with parent reference `version` on the version form;
    remove the "+" (allow add) of the `lenses` list (VS).
  - Java: remove the field `model` from `CameraLens` and the index
    declarations on `model_id` (`CameraLens.java:11–15`) in the same
    commit.
  - Tests: pinned UI `LensListTest:51,66`, `LensFormsTest:82` and
    `EnumOptionsTest:42` (filter on the column key `model.name`, through
    test-config 100427); backend `LensModelFormTest:108–110` (parent
    reference `model`, 4 columns) and `LensListTest:60–61` (keys
    `model.*`); `getModel()` / `setModel()` in
    `LensConfigurationTest:194,212`,
    `LensEntitiesRoundTripTest:75,91,129,133`,
    `LensDataTest:53,66–68,71,79–81` (`:71` is JPQL in a string,
    `l.model.sourceKey` → `l.version.model.sourceKey`: no compile error,
    it fails only at runtime, review 11 F8), backend `LensListTest:86–95` and
    `LensConfigurationTest:132–145` (the lens form's `model` select),
    `LensConfigurationTest:182–196` (saving a lens with parent
    `lensModelForm/lenses`, which becomes read-only) (review 10);
    walk-through opens every lens screen; UI test adds a lens in the
    version form.
  - Done when: `lens.model_id` is gone and every lens screen still
    opens.
  - **Done 2026-12-17** (Run 5). `V0035__drop_lens_model_link.py`
    (copy of V0019's `Db` helper; rows found by code and parent) checks
    the frozen state (7,789 models, 7,789 versions, 11,296 lenses, every
    lens on a version of its own model, `idx_camera_lens_model` the only
    index naming `model_id`, no view, trigger or foreign key) and the
    configuration as V0031 / V0033 left it, then in one transaction:
    `lensForm.model` becomes read-only text (INPUT_STRING,
    `version.model.name`, reloads on version; no provider, renderer or
    Mandatory); the relay `company` reads
    `version.model.producer.company.name` and reloads on version and
    focalKind (same chain, same visible behaviour; the open point below
    is unchanged); `version` no longer reloads on model, its rule
    `lensVersionOfModel` and that expression are deleted (the lens has no
    model to compare with), and its filter `lensVersionFilter` offers the
    versions of the model of the lens's version (none without a version):
    the version stays a select when a lens is opened from the list, but
    only among its own model's versions; opened from a version's lens
    table it is the locked parent (VS). `lensVersionForm` gets the GRID
    `lenses` at the end (parent reference `version`, row form `lensForm`,
    "+"; columns Mount, Generation, Focal from, Focal to, From, To,
    Certainty; chosen by Claude, no mock-up, form layout is CW51B).
    `lensModelForm.lenses` becomes the read-only overview (IL): parent
    reference `version.model`, its row form removed (a dotted reference
    is allowed only without "+", `gridElement.md` G9.6), provider
    `lensesOfModel` kept. List `lenses`: `ViewNodeAllowAdd` false (VS),
    its five `model.*` column keys read `version.model.*`; provider
    `lensesByProducer` and renderer `lensCaption` (template 419, search
    and sort field) likewise. The script asserts the Done when on the
    configuration (no binding, reload, column key, sort or search field,
    template, grid parent reference or grid column on a lens names
    `model`, no expression body calls `getModel()` on a `CameraLens`),
    then drops `idx_camera_lens_model` and `camera_lens.model_id` and
    checks the result (16 columns, the lens count per model through the
    version unchanged, foreign key and integrity checks clean). Dry run,
    then `tools/apply-migrations.sh` on both DBs (backups
    `cyrodracs_db/backups/*_20261217_045028_pre_V0035.db`); same output
    on both (12 rows removed, 30 inserted, ids up to 1677). Java: field
    `model` and the index `idx_camera_lens_model` leave `CameraLens`.
    No Flutter change. `test-config.sql`: the column keys 100427 and
    100907 read `version.model.name`. Tests: `LensConfigurationTest`
    (mount select searchable, the model select now on the version form;
    a new lens gets its version from the server through the version's
    table, a forged one ignored, and shows in the model's overview; a new
    model's lens added in its version's table; a new version saved with
    its pending lens, one without generation refused),
    `LensVersionScreensTest` (version form with its lens table, the
    model's overview through `version.model` without row form and
    without config issue, version select without reload or rule, filter
    by the version's model), `LensListTest` (keys `version.model.*`, the
    form's read-only model, version candidates), `MountAndLensScreensTest`
    (keys, no "+"), `LensModelFormTest`, `LensFocalFormTest` (relay
    binding and reloads), `LensDataTest` (`:71` JPQL
    `l.version.model.sourceKey`, F8), `LensEntitiesRoundTripTest`,
    `LensVersionsAndGenerationsTest`, `LensFocalOnTheLensTest`,
    `LensCertaintyTest`, `LensModelDatingFormTest`,
    `StoredExpressionsCompileTest` (−1 expression). UI: `LensListTest`
    (no "+" on the list nor in the model's overview; a lens added in the
    Telastan's version form with the version locked, model and company
    shown through it, deleted again), `LensFocalKindTest` (new lenses
    through the version form), `LensFormsTest`, `EnumOptionsTest`,
    `ValidityRulesTest` (filter key `version.model.name`); testkit
    `FormGrid.edit` (opens a row of a form's table). Found: the model's
    lens overview still shows the delete icon per row (the framework has
    no read-only GRID; delete is offered on every GRID), open point in
    L18.20.
- **A4a Shutters: schema and data — V0036** (SH, US, SR, USP).
  - Steps: tables `camera_lens_shutter_producer` (role on company),
    `camera_lens_shutter` (producer required),
    `camera_lens_shutter_size`, `camera_lens_shutter_option` (lens,
    size, years, certainty NOT NULL DEFAULT 'UNKNOWN'); a new company
    "unknown" (`photo_equipment_company` plus one company name) with
    the shutter-producer role (USP); it owns one shutter "unknown" with
    one size "unknown"; **625** option rows, one per lens on mount 116
    Shutter, with certainty UNKNOWN and empty years (no shutter is
    named today; the "about 400" of SR holds only after B4).
    Registration +4 as in A3a-1, and `build.sh schema` (review 10).
  - Tests: pinned company counts (325 → 326, company names 581 →
    582): `LensDataTest:37–38`, `LensConfigurationTest:122` and
    `YearRulesTest:127` (`companyForm`, `companyNameForm`; found by grep,
    2026-12-17).
  - Done when: 625 rows, one per Shutter lens; 326 companies in both
    DBs (325 today, re-checked 2026-12-17).
  - **Done 2026-12-17** (Run 5). `V0036__shutters.py` (no config rows
    touched, so no `Db` helper, as V0030) checks the frozen state (325
    companies, 581 company names, no company "unknown" or key
    `maker:unknown`, 11,296 lenses, the mount `mount:shutter` of kind
    SHUTTER with 625 lenses, found by key), then in one transaction:
    `CREATE TABLE IF NOT EXISTS` `camera_lens_shutter_producer`
    (`company_id` NOT NULL, `from_year`, `to_year`: role years like the
    camera and lens producer roles, WM), `camera_lens_shutter`
    (`producer_id` NOT NULL, `name`, `from_year`, `to_year`,
    `source_key`), `camera_lens_shutter_size` (`shutter_id` NOT NULL,
    `size`, `cell_thread`, `source_key`) and `camera_lens_shutter_option`
    (`lens_id`, `size_id` NOT NULL, `from_year`, `to_year`, `certainty`
    NOT NULL DEFAULT 'UNKNOWN' with the `Certainty` CHECK), an index on
    every parent column and unique source-key indexes on shutter and
    size. Data: the company "unknown" (name and full name "unknown", key
    `maker:unknown` like `mount:unknown`, XU; chosen by Claude, the spec
    named no key), its one company name "unknown" and the
    shutter-producer role, all without years; the shutter "unknown"
    (`shutter:unknown`) with the size "unknown"
    (`shutter:unknown:unknown`, key format L18.18); 625 options, one per
    Shutter lens, to that size, certainty UNKNOWN, years empty. The
    script checks the result (326 companies, 582 names, exactly one
    option per Shutter lens and none on another lens, the indexes; in
    rolled-back savepoints a role without company, a shutter without
    producer, a duplicate shutter key, a size without shutter, an option
    without lens or size and an old certainty value are refused and a
    new option gets UNKNOWN; `foreign_key_check` / `integrity_check`
    clean). Dry run, then `tools/apply-migrations.sh` on both DBs
    (backups `cyrodracs_db/backups/*_20261217_051156_pre_V0036.db`);
    same output on both (company id 326, mount id 116). Java:
    `CameraLensShutterProducer`, `CameraLensShutter`,
    `CameraLensShutterSize`, `CameraLensShutterOption` and their
    repositories (no collections; the screens come in A4b);
    `DataFormEntityType` +4, `_kEntityValues` +4, `descriptions.yaml`
    +4, GraphQL schema regenerated (`build.sh schema`). No
    `test-config.sql` or UI test change. Tests: pinned counts 325 → 326
    and 581 → 582 in `LensDataTest`, `LensConfigurationTest`
    (`theCompanyListIsSortedByName`) and `YearRulesTest`
    (`companyForm`, `companyNameForm`); new `LensShuttersTest` (the
    unknown chain company → role → shutter → size, one UNKNOWN option
    per Shutter lens, a round trip of all four entities with the
    certainty default); the schema-drift test covers the new tables and
    indexes. Docs: `domainEntities.md`, `domain-entities.puml`.
- **A4b Shutter screens — V0037.**
  - User sees: an option table on the lens form, only for mount kind
    SHUTTER (visibility snippet on `mount.kind`); a Shutters list under
    "Mounts and shutters" with a sizes table; the shutter-producer role
    on the company form.
  - Tests: visibility rule; UI test on a Shutter lens; walk-through.
  - Done when: an option can be added on a Shutter lens; tests green.
  - **Done 2026-12-17** (Run 5, last phase of track A).
    `V0037__shutter_screens.py` (V0019's `Db` helper copied, rows found
    by code and parent; it checks the lens form, the company form and the
    group `grpMounts` as V0023 / V0033 / V0035 left them, none of the new
    codes, one mount of kind SHUTTER and V0036's 625 options) inserts 251
    config rows: on `lensForm` the GRID `shutterOptions` at the end
    (columns Shutter `size.shutter.name`, Size `size.size`, From, To,
    Certainty; parent reference `lens`, row form `lensShutterOptionForm`)
    with the visibility snippet `lensHasShutterMount` (`mount.kind ==
    SHUTTER`) and a reload on `mount`, so choosing another mount shows or
    hides it; the option form `lensShutterOptionForm` (`lens`, locked
    from the table; `size` over every size, caption "shutter · size";
    `fromYear`, `toYear`; `certainty`, mandatory); the list `lensShutters`
    "Shutters" in "Mounts and shutters" after the mount assignments
    (columns Producer, Name, From year, To year) with the form
    `lensShutterForm` (`producer` over the shutter-producer roles,
    mandatory, USP; `name`, mandatory; years; GRID `sizes` with Size and
    Cell thread, row form `lensShutterSizeForm`: `shutter`, `size`
    mandatory, `cellThread`); on `companyForm` the GRID `shutterRoles`
    after `lensRoles` ("Shutters from", To; row form
    `shutterProducerForm`: `company`, years). Every new year picker has
    the V0017 year rule (six rules). Providers `allLensShutters`,
    `allShutterSizes`, `allShutterProducers`, `shutterRolesOfCompany`;
    renderers `lensShutterCaption`, `shutterSizeCaption`,
    `shutterProducerCaption`. Labels stay element codes (CW51B). Dry run,
    then `tools/apply-migrations.sh` on both DBs (backups
    `cyrodracs_db/backups/*_20261217_052407_pre_V0037.db`); same output
    on both. No Java, Flutter or `test-config.sql` change. Tests: new
    `LensShutterScreensTest` (the configuration; the visibility on lens
    535 on Shutter and 193 on M42 and on a change of mount; every lens
    with an option shows the table; the unknown option row, the Shutters
    list, the sizes and role tables; an option added on a Shutter lens
    through the table, a "to" before "from" refused); pinned
    `LensFocalFormTest`, `MountAndLensScreensTest` (lens form ends with
    `shutterOptions`), `YearRulesTest` (30 year pickers, rule runs for
    the three new forms), `StoredExpressionsCompileTest` (44 app
    expressions, 3 snippets). UI: new `ShutterScreensTest` (option added
    and deleted on lens 535, the table follows the mount, none on an M42
    lens, the Shutters list with its size, the role of company
    "unknown"); `LensListTest` menu with `lensShutters`, and its new
    lens waits for the mount's evaluation (it failed twice in a row
    without: focal kind ended as RANGE and the save hung; the mount's
    evaluation now also decides the option table; cause not traced
    further);
    `WalkThroughTest` year hints for the new forms and no walk of tables
    with a visibility rule (the first lens of the list is not on
    Shutter). Seen in the code (not tried in the app): options added as
    pending rows on a new lens are still saved when the mount is switched away from Shutter before the
    save (a hidden GRID keeps its pending rows); harmless today, noted
    for L18.20.
- **Review fixes 2026-12-17** (after Run 5; Claude's own read-only
  review of track A plus a visual walk through the screens, fixes agreed
  in round 117 / 126, committed locally, not pushed):
  - F2 (risk): `V0038__lens_key_not_null.py` makes `camera_lens.version_id`,
    `generation_id` and `focal_kind` NOT NULL in the database (before only
    in Java; an empty version or generation is distinct in
    `uk_camera_lens_key`, so a row written outside Hibernate could pass
    the key). SQLite cannot add NOT NULL to a column, so the table is
    rebuilt with the same DDL plus NOT NULL (the CHECKs, defaults and the
    VIRTUAL `focal_key` kept; no foreign key points to or from it, no view
    or trigger), and its five indexes are created again with their stored
    SQL (`uk_camera_lens_key` on `focal_key` included). The script asserts
    0 NULLs before, the same DDL apart from the three NOT NULLs, the same
    count and md5 over all rows after, and refuses an empty value in
    rolled-back savepoints. Dry run, then `tools/apply-migrations.sh` on
    both DBs (backups `cyrodracs_db/backups/*_20261217_055601_pre_V0038.db`);
    same md5 on both. Java: `CameraLens.focalKind` `nullable = false`.
    Tests: `LensFocalOnTheLensTest` pins the three NOT NULLs, the five
    indexes and the raw NOT NULL error; `LensEntitiesRoundTripTest` sets a
    focal kind on its lenses.
  - Table header test IDs (frontend, all tables): on the model form's
    versions table `grid.lensModelForm.versions.add` appeared twice and
    `versions.clearFilters` not at all. Cause: the header buttons "+",
    clear filters and reload had no key; when the row count badge and
    clear filters appear after the first fetch, Flutter reuses the "+"
    element for clear filters, and Flutter 3.41 sends no semantics update
    when only the `identifier` changes (`_isDifferentFromCurrentSemanticAnnotation`
    does not compare it), so the browser kept "add". `testId(…, keyed:
    true)` keys the three buttons in the form tables and the lists. Test
    `grid_header_test.dart`; the testkit's `FormGrid` finds "+" by its
    test ID alone again (`testing.md` T10.4), so the UI run checks the fix
    in the browser.
  - Table height (frontend, all form tables, G1.6.8): a table of four
    lenses cut off its fourth row. `computeGridBodyHeight` counted
    44 px per row, but Trina draws a 1 px line under each row and keeps
    8 px for the horizontal scrollbar, so the grid scrolled inside by
    8 px + 1 px per row. No configuration sizes a table, so the fix is in
    the code: the height counts both (`kTrinaCellBorderWidth`,
    `kTrinaScrollbarThickness`, also set explicitly in
    `trinaGridConfigForApp`). Test `grid_height_test.dart` (0, 1, 4, 12
    rows: no inner scrolling, the last row inside).
  - Version form helper text ("optional; empty until the export gives
    I, II, …" under `name`, mock-up MA3A): **not done**; the framework
    has no helper text for form fields (no config type, nothing in
    `DataFormElement` or the form renderer).

**Track B: waits for the export** (gate: R1 + export received and
reviewed). Outline only; each B phase is probably one to three phases
of the size above. Each imports its area once; afterwards photracs is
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

- **B0 Done 2026-12-17** (B-Run 1; Claude decided the open details by
  its recommendation, AU = B, recorded here; the user can overrule them).
  - **Language and place:** Python 3 under `cyrodracs/tools/importer/`
    (`lens_import.py`, package `lensimport/`, tests `tests/`, run with
    `python3 -m unittest discover -s tools/importer/tests`). Why: the
    migration scripts that will carry each phase's writes are Python
    (V0021 onwards), PyYAML with libyaml is installed, and the importer
    works on SQLite files without the backend running, on a copy as well
    as on both DBs. The Java backend is not involved.
  - **Export snapshots** (UR): every delivered export is copied into
    `tools/importer/exports/<name>/` with `SHA256SUMS`; the pilot is
    `exports/pilot-2026-12-17/` (14 files plus the delivery note, 3.1 MB,
    byte-identical to knowhowAi's folder). The importer prints the
    sha256 of every file it reads and warns when the folder is not under
    `exports/`.
  - **Field → phase map** (IA, `lensimport/fieldmap.py`): every field of
    every file and nested level (`lens.yaml` versions and `lenses`,
    `mounts.yaml` `generations`, `shutters.yaml` `sizes`) belongs to
    exactly one phase; `key` matches for all; `sources` and `claims` go
    to B12; `conflicts` (G6) goes on the review list of the phase that
    owns the named field; `unknown`, `check_status`,
    `merged_design_ids` stay only in the snapshot. The record
    `certainty` belongs to the file's main phase. Examples:
    `lens_model.yaml` → B2 (`format`, `image_circle_mm`), B3
    (`converter_factor`, `model_wide`), B6 (`producer`, `brand`,
    `builders`), B7 (names, texts, `kind`, relations), B8
    (`construction_type`, `refuted_constructions`); `lens.yaml` → B3,
    with `shutter_options` → B4. A field the map does not know is listed
    ("field with no phase"). A unit test checks that every field of the
    pilot has a phase.
  - **Counting** (XF): per phase and file part, "in" = the records that
    carry at least one field of that phase; each is either stored (or,
    for a phase whose writer is not built yet, "would store") or skipped
    with its reason; a run whose counts do not balance stops with
    nothing written. The exporter's own `skipped` lists go on the review
    list, not into "in".
  - **One import per phase:** `--phase` picks phases, `--write` the ones
    that store; the others run as a plan (matching, value lists, the
    dating save rules, references across files, uniqueness of the lens
    key `uk_camera_lens_key`, `replaces` used once, coverage of the
    photracs models and lenses of the export's makers). Writers built in
    B0: B0 itself (`sources.yaml` → `source`; an existing key is never
    overwritten: "already there" or a conflict). Each later phase adds
    its writer to `lensimport/` and its data change as a numbered
    migration that calls the importer, so both DBs get it the usual way.
  - **Review list** (UR, UF, IA): skipped rows, unmatched keys and
    references, conflicts with photracs' own data (model name, kind and
    producer; mount name, kind, flange, years; company name and years;
    model from range when it does not overlap the export's; a `replaces`
    whose old lens is on another mount), the exporter's conflicts,
    model-wide values with more than one version in the export (UF;
    with one version they fill it), photracs records the export does not
    cover, hand edits. Output: Markdown (`--review`) and TSV (`--tsv`).
  - **Hand edits** (IA): `--baseline` attaches the end-of-track-A backup
    read-only; before a phase writes a column of an existing row it
    compares the row with the baseline and lists changed columns (and
    rows added since) instead of overwriting them. The baseline is
    `cyrodracs_db/backups/appConfig_20261217_064011_end_of_track_A.db`
    (a `.backup` of the dev DB after V0038, taken at the start of B0;
    V0038 applied, 11,296 lenses). Columns per phase:
    `store.PHASE_COLUMNS`.
  - **`SourceKeyHistory`** (RP): `store.change_key()` gives a lens,
    version or model row its new key (or retires it with an empty new
    key, MV), keeps the id and writes the history row;
    `history_lookup()` follows old keys to the current one. B3 uses it
    for every `replaces`.
  - **Company relation years:** the pilot writes the start year as
    `from` (and `to` is the target); from the full run on they are
    `from_year` / `to_year`. The importer reads both (`to` that is not a
    `maker:` key counts as a year).
  - **V0039** `V0039__sources_and_key_history.py` (schema only, no rows):
    `source` (title, author, link varchar(1000), kind with the SK CHECK,
    nullable, `source_key` unique) and `source_key_history`
    (`record_type` LENS / VERSION / MODEL with CHECK, `record_id`,
    `old_key`, `new_key` (empty = retired), `phase`, `changed_at`;
    indexes on `old_key` and on record type + id; no foreign key: one
    column for three tables). The script checks the columns and indexes
    and, in rolled-back savepoints, refuses an unknown kind, a duplicate
    key, an unknown record type and a history row without record type,
    id, old key or phase. Dry run and `apply-migrations.sh` tested on
    copies of both DBs; **applied to the dev DB and the snapshot by the
    user** with the backend stopped, after B0 (B0 itself did not touch
    them, PL; until then `MigrationsAppliedTest` reports V0039
    pending). Java: `Source`, `SourceKind`, `SourceKeyHistory`,
    `SourceKeyRecordType` and their repositories; `DataFormEntityType`
    `SOURCE` (`_kEntityValues`, `descriptions.yaml`; no screen yet),
    GraphQL schema regenerated; `SourceKeyHistory` is not a form entity.
    Test `LensSourcesTest` (both tables empty, round trip, the CHECKs);
    the schema-drift test covers the new indexes. Backend tests green on
    a snapshot copy with V0039 (`-Dtest.db.source=…`); on the snapshot
    itself they need V0039 applied (`MigrationsAppliedTest`). Docs:
    `domainEntities.md`, `domain-entities.puml`, `framework-vs-app.md`.
  - **Pilot import** (PL): on a copy of the dev DB with V0039, all 14
    files, `--write B0`: clean. Every part balances (sources 1,622
    stored; lens.yaml 1,088 versions and 1,524 lenses would store; the
    only skips are the 44 model-wide value sets, all of models with 2–4
    versions, UF); `integrity_check` and `foreign_key_check` clean; all
    923 photracs models of the five makers covered, 1,106 of their 1,110
    lenses replaced and 4 in the exporter's `skipped` list; 8 mount
    name conflicts, 678 exporter conflicts, 23 unmatched references
    (7 Fuji X `replaces` of keys photracs never had, 13 patents cited as
    sources but not in `patents.yaml`, 3 refuted design links). The
    report (counts, the six pilot weaknesses as seen in the data, 12
    corrections for the full run) goes to the parley topic
    `lens-model-update`; the corrections are asked of knowhowAi before
    the full export. Tests: 19 importer tests (years and the save
    rules, header, field map against the pilot, key history, hand edits,
    the B0 writer, skip reasons of a small export, the pilot run, dry
    run).
- **B5 Done 2026-12-17** (B-Run 1; open details decided by Claude's
  recommendation, AU = B, recorded here; the user can overrule them).
  - **Read directly, from a snapshot** (XF P6, UR): knowhowAi
    `_tools/maps/lens-prices/*.yaml` (174 files, 81 of them empty) is
    copied byte-identical into `cyrodracs/tools/importer/exports/lens-prices-2026-12-17/`
    with `SHA256SUMS` (byte order) and a delivery note. Why: knowhowAi is
    not a git repository, so without the copy nothing records what was
    imported; V0040 pins the sha256 of `SHA256SUMS` and refuses other
    files, so the ledger checksum covers the data. The files are read as
    they are, no export file (`lensimport.export.load_prices`, pseudo
    file `lens-prices`, field map: all six fields to B5).
  - **Importer** (B0 framework): writer B5 in `lensimport` (`phase_B5`,
    `store.write_market_price`), CLI `lens_import.py <db> --prices <folder>
    --phase B5 --write B5`. Match by the model key `lens:<id>`, old keys
    through `source_key_history` (RP; none today); one `Source` per page
    (`url:<URL>`, title = the thelensdb name, link, kind DATABASE; an
    existing source is reused and never overwritten, a differing one is
    listed as a conflict); "in = stored + skipped" (XF); a second run
    stores nothing (a model's price from the same page is "already
    there", UR). Price format: `$low–$high` or a single `$price`
    (low = high), whole dollars, currency USD.
  - **Numbers, checked against the files** (spec: 3,877 / 110 / 3,767 /
    278): in 3,877 = stored **3,766** + skipped **111**: the 110 models
    not in photracs (as expected) plus **one entry whose price is
    not a price**: `mc-rf-rokkor-1600mm-f11-1974` (Minolta RF Rokkor
    1600mm F/11) has `used_usd: $3,9955` (a typo in knowhowAi, probably
    $3,995; never guessed, listed; to be fixed in knowhowAi and entered
    by hand). Of the 278 `variant: true` entries 6 are among the 110
    skipped, so **272** prices carry a version text. **3,765 sources**
    for 3,766 prices: the page `kaleinar-5n-100mm-f28-mc` serves two
    photracs models (677 and 3225), one `Source` per URL (L18.13).
  - **Field types** (decided here): `low` / `high` Integer (thelensdb
    gives whole dollars), `currency` text (ISO code), the spec's
    "date" is `priceDate`, an ISO date as text `YYYY-MM-DD` (the SQLite
    driver would store a `LocalDate` as epoch milliseconds, and the
    import writes text; a rule checks it on the form), `versionText`
    varchar(1000), `source` optional (a price typed by hand may have
    none). Model, low, high and currency are NOT NULL.
  - **V0040** `V0040__market_prices.py`: the table
    `camera_lens_market_price` (indexes on model and source) and the
    import through the importer's B5 writer, in one transaction with the
    ledger row; it asserts the counts above, the skip reasons, no other
    review entry, every source `url:https://thelensdb.com/…` of kind
    DATABASE with a price, every price with model and source, low <= high,
    USD, a date; refuses a price without model, low, high or currency
    (rolled-back savepoints); foreign key and integrity checks clean.
    Why a migration that calls the importer (B0's design: each phase's
    writer in `lensimport/`, its data change a numbered migration): both
    DBs get it the usual way (backups, dry run, ledger). Dry run, then
    `tools/apply-migrations.sh` on both DBs with the backend stopped
    (backups `cyrodracs_db/backups/*_20261217_07012*_pre_V0040.db`); same
    output on both.
  - **V0041** `V0041__market_price_screens.py` (Db helper copied): the
    model form `lensModelForm` ends with the table `marketPrices` (Date,
    Low, High, Currency, Version, Source; provider `marketPricesOfModel`
    by date; row form `lensMarketPriceForm`: model locked from the table,
    low / high INPUT_NUMBER mandatory with the rules
    `marketPriceLowValid` (0 or more) and `marketPriceHighValid` (not
    below low), currency mandatory, `priceDate` with
    `marketPriceDateValid`, versionText, source as an optional select over
    `allSources` / `sourceCaption`). **Sources list** (decision UN: a list
    comes with the phase that fills it; B5 is the first to fill
    `source`): menu group `grpSources` "Sources" with the list `sources`
    (Title, Kind, Link) and the form `sourceForm` (title, author, link,
    kind), placed before Cameras as in UN's group order; only the
    group row `grpCameras` gets a new id, its lists keep theirs. 141 rows
    inserted, the same on both DBs.
  - Java: `CameraLensMarketPrice` and its repository,
    `DataFormEntityType.CAMERA_LENS_MARKET_PRICE` (frontend
    `_kEntityValues`, `descriptions.yaml`). Tests: importer 26 (new
    `test_prices.py`: price format, the snapshot against its sums, the
    full import on an emptied copy with all counts and a second run,
    old key, variant, an existing source, CLI dry run and warning; the
    pilot tests now see the 3,765 thelensdb sources: the pilot's B0 gives
    1,064 stored + 558 skipped, 490 the same and 68 without a title in
    the pilot); backend `LensMarketPricesTest` (data, round trip, NOT
    NULLs, form and list configuration, the grid and the source caption,
    a price added and the three rules), pinned `LensSourcesTest`,
    `LensModelFormTest`, `LensVersionScreensTest`,
    `StoredExpressionsCompileTest` (47 app expressions); UI
    `MarketPricesTest` (the model's price, a price added and deleted, the
    Sources list) and `LensListTest` (menu with Sources). Docs:
    `domainEntities.md`, `domain-entities.puml`, the tutorial and
    framework-vs-app entity lists.
- **B1 Done 2026-12-18** (B-Run 2; open details decided by Claude's
  recommendation, AU = B, recorded here; the user can overrule them).
  - **Full export snapshot** (UR): knowhowAi's full export of 2026-12-18
    (all 323 makers, 14 files and the delivery note, 22 MB) is copied
    byte-identical into `cyrodracs/tools/importer/exports/full-2026-12-18/`
    with `SHA256SUMS`; it supersedes the pilot. The importer takes the
    export folder as its argument (`lens_import.py <db> <export folder>`),
    so B2, B7, B6, B3, B4 and B8–B10 read the same snapshot; each phase's
    migration pins the sha256 of its `SHA256SUMS` and checks every file
    (as V0042).
  - **Dry run** (copy of the dev DB, `--baseline` end of track A; report in
    the B-Run findings): `lens_model_dating.yaml` in 7,999 = stored 7,999 +
    skipped 0; no rejected record, no dangling reference, no photracs model
    without a record, no hand edit since the end of track A, no
    non-overlapping range. `lens_model.yaml` carries no B1 field (its
    `name`, `kind`, `producer` of the new models are equal to those of
    `lens_model_dating.yaml`): all 7,999 records are left to B2, B3, B6,
    B7, B8 and B12 (IA). The full export has **no split model**
    (`split_from` in no record); the writer handles one like a new model
    whose old model must exist.
  - **Importer** (B0 framework): writer B1 in `lensimport` (`phase_B1`,
    `store.write_model_dating`, `create_model`, `lens_producer_of_company`,
    `DATING_COLUMNS`). A photracs model gets the export's eight dating
    fields, replacing track A's values (IA); a model whose dating columns
    differ from the baseline is skipped ("hand edit … not overwritten")
    and listed; a model already equal is "already in photracs, the same",
    so a second run stores nothing (UR). A new model gets name, kind,
    producer, milestone false and its dating, and one version
    `<model key>/v1` with empty dating (VY; its lenses come in B3).
    **Decided here:** a new model's producer must be a photracs company
    (else skipped: B6 brings new companies); when the company has no
    lens-producer role, one with empty years is created. This happens
    once: **Fujifilm** (company 87, 178 of the 210 new models; photracs had
    no Fuji lens). A photracs model that knew only a lower bound (from
    earliest, no from latest) and gets an exact year from the export is
    listed as INFO: 5 models (4 Nittoh Kominar, ZOMZ Mir-1), whose export
    reason says "only a lower bound is known" while the export gives
    earliest = latest; imported as the export says (UR), to be checked by
    hand or in knowhowAi. `PHASE_COLUMNS` B3 lens: the dating columns
    instead of `from_year` / `to_year`.
  - **Numbers** (both DBs): reasons on all 7,999 models (7,789 were
    empty; the dating parts of the source notes, LN); circa 320, ongoing
    636; certainty SURE 2,585, PROBABLE 3,311, GUESSED 2,067, UNKNOWN 36
    (track A: 2,661 / 3,401 / 1,691 / 36; on the old models PROBABLE →
    GUESSED 362, SURE → PROBABLE 162, SURE → GUESSED 3: the export rates
    its bounds by the R1 answer's rule); years changed only on the 5
    lower-bound models; model 2361 keeps 1964 / 1964 / 1996 / 1996 SURE,
    now with a reason. 7,999 models, 7,999 versions, 322 lens-producer
    roles.
  - **V0042** `V0042__model_dating_and_new_models.py` (data only, no `Db`
    helper): checks the snapshot (pinned sha256 of `SHA256SUMS`, every
    file), the state before (7,789 models and versions, 321 roles, the
    sha256 of all model dating columns equal to the end of track A, so no
    hand edit can be overwritten; no new key present; Fujifilm without a
    role), runs the importer's B1 writer on `lens_model_dating.yaml` alone
    and asserts the counts above, only INFO review entries, every model
    with exactly one version, the new models with `/v1`, the MDT save
    rules on every model, model 2361, foreign key and integrity checks.
  - **V0043** `V0043__lens_dating_fields.py` (Db helper copied): the
    eight MDT columns on `camera_lens` (PRAGMA-guarded, as V0027) and
    DROP COLUMN `from_year`, `to_year` after checking they are empty and
    unindexed (review 9 F8). `lensForm`: `fromYear` / `toYear` and the
    rules `lensFromYearValid` / `lensToYearValid` are replaced, after
    `applicationArea`, by the dating block in the MA2C = A order of the
    model form (`fromEarliest`, `fromLatest`, `fromCirca`, `toEarliest`,
    `toLatest`, `toOngoing`, `datingCertainty` mandatory, `datingReason`)
    with five MDT rules `lensFromEarliestValid` … `lensToOngoingValid`;
    `mountCertainty` and `shutterOptions` move behind it. The lens tables
    of the model form (read-only) and the version form read From =
    `fromEarliest`, To = `toLatest`. The model and version forms already
    had all eight fields (A2c, A3a-2), so no model form change. Dry run,
    then `tools/apply-migrations.sh` on both DBs with the backend stopped
    (backups `cyrodracs_db/backups/*_20261218_03070*_pre_V0042.db`); same
    output on both.
  - Java: the eight dating fields on `CameraLens` instead of `fromYear` /
    `toYear`. `test-config.sql`: `e2eVFromYear` binds `fromEarliest`.
    Tests: importer 27 (new B1 writer test: dating written, a new model
    with its version on the company's role, a model of an unknown company
    skipped, second run stores nothing; the small export's hand-edited
    model is now skipped; the B5 tests see 109 of the 110 formerly missing
    price models); backend new `LensDatingTest` (columns, defaults, empty
    on every lens, the form block, the MDT rules, saving, the new models
    with `/v1`), `LensModelDatingTest` on the export's dating, pinned
    counts in `LensDataTest` (Fuji models, 322 roles), `LensConfigurationTest`,
    `LensVersionsAndGenerationsTest` (210 models without a lens until
    B3), `YearRulesTest`, `StoredExpressionsCompileTest` (50 app
    expressions), the lens form order in `LensFocalFormTest`,
    `MountAndLensScreensTest`, `LensVersionScreensTest`, `ValidityRuleTest`;
    UI: new `LensDatingTest` (the model form of model 118 "SMC Pentax-A
    135 mm f/2,8", 1984 circa, GUESSED, with the export's reason, and of
    the new model 7790 "Zonlai Discover 35 mm f/1,8"; with
    `B1_SCREENSHOTS=<folder>` it also saves both forms as pictures),
    `LensListTest` and `LensFocalKindTest` (a new lens needs a dating
    certainty; the lens form, now longer than the window, is filled top to
    bottom, since a radio above the scrolled part is not reached again),
    walk-through hints for the lens dating block. Docs: `domainEntities.md`,
    `domain-entities.puml`.
  - **Found, open (proposed for B-Run 2, not done here):** 109 of the 110
    used-market price entries that B5 skipped ("model not in photracs")
    belong to new B1 models; a rerun of the B5 writer now stores exactly
    these 109 (one entry, `handevision-ibelux-40mm-f0.85-2013`, stays
    without a model, plus the `$3,9955` typo). Recommendation: a small
    migration with the B5 writer after B1 (before B3, which moves prices
    of merged models). **Done 2026-12-18 (V0044, decided by Claude under
    AU = B; see the B2 note).**
- **B2 Done 2026-12-18** (B-Run 2; open details decided by Claude's
  recommendation, AU = B, recorded here; the user can overrule them).
  - **Prices of the new models first — V0044**
    `V0044__market_prices_of_new_models.py` (data only): the importer's B5
    writer runs again on the price snapshot `exports/lens-prices-2026-12-17/`
    (sha256 of its `SHA256SUMS` pinned, as V0040). It is idempotent (UR):
    in 3,877 = stored **109** + skipped 3,768 (3,766 "already there", the
    one model still not in photracs —
    `lens:handevision-handevision-ibelux-40mm-f0.85-2013` in the price
    files — and the entry `$3,9955`). Prices 3,766 → 3,875 (6 of the new
    ones with a version text), sources 3,765 → 3,874; the V0040 rows are
    unchanged (sha256 pinned); every new price is on a model of V0042.
    Numbered before B2's scripts so the B5 data stays together.
  - **Dry run** (copy of the dev DB with V0044 and V0045's schema,
    `--baseline` end of track A; report in the B-Run findings): no
    rejected record, no dangling reference, no hand edit since the end of
    track A (the mount and generation rows are also pinned by sha256 in
    V0045). `image_formats.yaml` in 34 = stored 34 + 0; `mounts.yaml` in
    129 = stored 42 (5 new, 37 with empty columns filled) + skipped 87
    ("already in photracs, the same"); generations in 140 = stored 16 +
    skipped 124. `lens_model.yaml` carries **no** `format` or
    `image_circle_mm` (0 records), and the export has **no**
    `adapters.yaml` (no source has adapter data, L18.18, F12).
  - **Names:** the exporter used photracs' mount names (its correction 9):
    no name differs, so the review list has none. New from the export:
    `fuji-gx680`, `fujica-g690`, `fujica-x`, `fujifilm-gfx`, `fujifilm-x`
    (XM, L5.6; their Fuji lenses come in B3). C-Mount (photracs 20, no
    lens) is not in the export: listed, kept.
  - **Decided here:**
    - only **empty** photracs columns are filled; a differing value is
      listed and never overwritten (IA, UR). This keeps the ATTACHMENT
      kind of Canon EX, Contaflex front and Retina front (MK, FG) where
      the export says UNKNOWN (listed as conflicts), and photracs' own
      years (e.g. Minolta SR to 1985, T2 from 1957) and producers (M42
      Zeiss Ikon, Pentax K);
    - the small mounts get the export's kinds (SM, IK, MCK): Visoflex
      ADAPTER_SYSTEM, Mamiya C (TLR) BAYONET, Ricoh GXR FIXED (the export
      explains both in the mount note; FIXED for GXR follows SM, although
      FG has one shared Fixed mount: the GXR lenses sit on their units);
    - `to: ongoing` on a mount (11) or generation leaves the year empty: a
      mount has no ongoing flag (open = empty);
    - the mount producer is a camera-producer role (SF): a company without
      one gets a role with empty years, as B1 did for Fujifilm's lens role:
      **Agfa** (Ambi-Silette) and **Voigtländer** (DKL, Icarex,
      Prominent); 13 → 15 camera-producer roles;
    - the record `certainty` of mounts (124 PROBABLE, 5 SURE),
      generations and formats is not stored: the model has no field for
      it (it stays in the snapshot); `sources` / `claims` are B12;
    - the mount `note` (23 + 1 new) and generation `note` get columns
      (B2 owns the field in the field map); the image format keeps its
      `note` too;
    - **adapters** (LM): the table and the screen are built although the
      export has none, so adapter rows (e.g. T2 → camera mounts) can be
      entered by hand: table `camera_lens_adapter` (system, camera mount,
      years, note; unique system + camera mount), shown on the mount form
      only for a mount of kind ADAPTER_SYSTEM. No adapters list in the
      menu (UN: a list comes with data);
    - `kind` NOT NULL (MKN) by column swap as V0026: SQLite needs a
      default to add a NOT NULL column, so the column is `NOT NULL DEFAULT
      'UNKNOWN'`, and `CameraLensMount.kind` defaults to UNKNOWN in Java
      as well (a mount made by a form without a kind, e.g. a test form);
      the mount form makes the kind mandatory.
  - **Numbers** (both DBs): 130 mounts (kinds BAYONET 103, THREAD 11,
    ADAPTER_SYSTEM 7, ATTACHMENT 4, FIXED 2, BARREL 1, SHUTTER 1, UNKNOWN
    1; none without a kind), 141 generations (the real lists of Leica R:
    1-cam, 2-cam, 3-cam, R-only, ROM; Nikon F: Pre-AI, AI, AI-S, AF, D, E;
    all lenses stay on `#unknown` until B3), 34 image formats, 33 mounts
    with a default format, filled: from year 15, to year 2, producer 15,
    thread size 2, note 23, kind 3; 15 camera-producer roles; 0 adapters;
    model format and image circle empty.
  - **V0045** `V0045__mounts_formats_generations.py`: schema (tables
    `image_format`, `camera_lens_adapter`; columns `thread_size`, `note`,
    `default_format_id` on the mount, `note` on the generation, `format_id`
    and `image_circle_mm` on the model; indexes), the importer's B2
    writer on `image_formats.yaml` and `mounts.yaml` with the counts and
    review entries above asserted, then MKN: asserts 0 mounts without a
    kind and swaps the column. Checks: snapshot sums, state before
    (counts, the three kindless mounts, sha256 of the mount and generation
    rows), lenses per mount and generation unchanged, one `#unknown` per
    mount, a mount without or with an unknown kind and an adapter twice
    refused, foreign key and integrity checks.
  - **V0046** `V0046__mount_format_adapter_screens.py` (Db helper copied):
    mount form `cameraLensMount` name, producer, kind (now mandatory),
    flangeMm, `threadSize` (shown only for THREAD, snippet
    `mountIsThread`), `defaultFormat` (optional select `allImageFormats` /
    `imageFormatCaption`), fromYear, toYear, `note`, generations (now with
    a Note column), `adapters` (Camera mount, From, To, Note; row form
    `lensAdapterForm`: system locked from the table, camera mount, years
    with `adapterFromYearValid` / `adapterToYearValid`, note; shown only
    for ADAPTER_SYSTEM, snippet `mountIsAdapterSystem`, reloaded on a
    change of kind); `lensGenerationForm` + `note`; `lensModelForm` +
    `format` and `imageCircleMm` after `design`; list `imageFormats`
    "Image Formats" in "Mounts and shutters" with `imageFormatForm`. 153
    rows inserted, 104 moved, the same on both DBs. The "from mount"
    display of a model without format (OD) needs a computed field
    (L18.21) and is not built.
  - Dry runs, then `tools/apply-migrations.sh` on both DBs with the
    backend stopped (backups `cyrodracs_db/backups/*_20261218_03412*_pre_V0044.db`);
    same output on both.
  - **GraphQL** (gap 13): `CameraLensMount` gains `threadSize`, `note`,
    `defaultFormat` (type `ImageFormat`), the model `format` and
    `imageCircleMm`; schema snapshot regenerated.
  - Java: `ImageFormat`, `CameraLensAdapter` and repositories,
    `DataFormEntityType` `IMAGE_FORMAT` and `CAMERA_LENS_ADAPTER` (frontend
    `_kEntityValues`, `descriptions.yaml`), the new mount, generation and
    model fields, `kind` not nullable. Importer: writer B2 (`phase_B2`,
    `store.write_image_format`, `create_mount`, `fill_mount`,
    `create_generation`, `camera_producer_of_company`), key kind `format`;
    a photracs mount the export does not have is listed. Tests: importer
    28 (new B2 writer test; the pilot's partial `mounts.yaml` lists the
    other mounts); backend new `LensMountsAndFormatsTest` (data, kinds and
    NOT NULL, filled vs kept values, generations, the screens, the
    visibility of thread size and adapters, an adapter saved, twice
    refused, the year rule), pinned counts and forms in `LensDataTest`,
    `LensMarketPricesTest`, `LensSourcesTest`, `LensModelFormTest`,
    `LensShutterScreensTest`, `LensVersionScreensTest`,
    `LensVersionsAndGenerationsTest`, `MountAndLensScreensTest` (the kind
    can no longer be emptied), `YearRulesTest`, `LensConfigurationTest`,
    `LockedSelectEvaluationTest`, `SearchableSelectTest`,
    `StoredExpressionsCompileTest` (54); `FormRulesRunTest` runs the rules
    of a form whose table is empty on a new record. UI: new
    `MountsAndFormatsTest` (Fujifilm X and Leica R mount forms, the Image
    Formats list; with `B2_SCREENSHOTS=<folder>` it saves both forms),
    `LensListTest` menu with Image Formats, `MarketPricesTest` 3,874
    sources, `YearFieldsTest` focuses `design` (the model form is longer),
    `FormGrid.deleteRow` scrolls a row's delete icon well into the window
    first (`FlutterUi.scrollIntoWindow`: Flutter clips a node cut by the
    window's edge, so the click missed the icon of a new generation row);
    111 UI tests pass. Found: saving a mount as non-THREAD empties its
    thread size (hidden by `mountIsThread`, VR5), as intended;
    `MountAndLensScreensTest` asserts it and restores M42. The export
    names no maker for the five Fuji mounts, so they have no producer.
    Docs: `domainEntities.md`, `domain-entities.puml`, the tutorial and
    framework-vs-app entity lists, `dev/testing.md`.
- **B7 Done 2026-12-18** (B-Run 2; open details decided by Claude's
  recommendation, AU = B, recorded here; the user can overrule them).
  - **Dry run** (copy of the dev DB, `--baseline` end of track A; report in
    the B-Run findings): `lens_model.yaml` in 7,999 = stored 7,999 + skipped
    0; no rejected record, no dangling reference, no hand edit (the B7
    columns of the 7,789 old models are pinned by sha256 in V0047, the 210
    new models of B1 are checked against what B1 wrote), no photracs model
    without a record. **Names (ND):** the export uses photracs' model names
    and kinds; none differs, so nothing is listed and nothing renamed. The
    exporter's 389 conflicts of `lens_model.yaml` are all element / group
    counts: they now go to B8's review list (`fieldmap.CONFLICT_FIELDS`).
  - **Decided here:**
    - the export `note` (LN) fills an empty model note; where photracs has
      one (28 models, all the old focal text of V0018, "Focal: …") it is
      **appended** after " · " instead of being listed: nothing is lost and
      nothing overwritten;
    - `milestone: true` sets the flag (9 new models of B1, which wrote false;
      the 653 old milestones agree); `milestone_reason` gets a column (MD),
      as the field map gives it to B7;
    - a name whose `from` is a range or circa (6 names) keeps its earliest
      year; the rest goes into the name's `note` ("from c. 1976"): the name
      has plain years (L18.11);
    - a relation with `to_model` and `to_maker` stores only the model when
      the maker is the model's producer (all 29 cases); a relation without
      certainty gets UNKNOWN (29); the relation `sources` (147) are B12's;
      the record `certainty` of `lens_model.yaml` is not stored (no field,
      as B2 for mounts);
    - the summary is varchar(255) (11 summaries are 121–130 characters),
      the description varchar(4000) (longest 554), relation and name notes
      varchar(1000) (longest relation note 289);
    - no list in the menu for names or relations (L18.25 names none); the
      relations pointing **to** a model (its successors) are not shown on
      that model yet (a second table with parent reference `toModel` is
      left for later).
  - **Numbers** (both DBs): summary 7,999, description 2,701, note 1,510
    models (1,312 set, 28 appended), milestones 662, milestone reasons 611;
    579 names (CATALOGUE 351, ENGRAVED 129, REGIONAL 57, FORMER 42); 419
    relations (SUCCESSOR 295, LICENSED 67, BRAND_ONLY 34, UNCLEAR 14,
    UNLICENSED_COPY 7, TAKEN_OVER 2; 313 to a model, 106 to only a company,
    the `copy_kind` / `design_from` cases that name only the maker).
    **Found:** the delivery note calls the 4 same-name groups (Meike 50/1.7,
    Tamron 85–210 and 80–250, Yashica ML 50/2) SUCCESSOR "GUESSED", but
    their relations in `lens_model.yaml` are PROBABLE (imported as the
    file says); 13 SUCCESSORs link two models of the same name (these 4
    and 9 Leica R lenses, e.g. Summicron-R 50 1976 → 1964). LN's example
    `apo-summicron-r-90mm-f2-2002` came without a SUCCESSOR relation, only
    with the note "… replacing the Summicron-R 90 mm f/2 of 1969"; to be
    added by hand or asked of knowhowAi.
  - **V0047** `V0047__model_texts_names_relations.py`: schema (model
    columns `summary`, `description`, `milestone_reason`; tables
    `camera_lens_model_name` (kind CHECK, index on the model) and
    `camera_lens_model_relation` (kind and certainty CHECKs, certainty NOT
    NULL DEFAULT 'UNKNOWN', table CHECK "to model or to company", indexes on
    from, to model, to company)) and the importer's B7 writer on
    `lens_model.yaml` (with `lens_model_dating.yaml` for the new models);
    asserts the snapshot sums, the state before, the counts and the change
    summary above, names and kinds unchanged, every relation with a target
    and none to its own model, the CHECKs (rolled-back savepoints), foreign
    key and integrity checks.
  - **V0048** `V0048__model_texts_names_relations_screens.py` (Db helper
    copied): `lensModelForm` gets `summary` (INPUT_STRING) and
    `description` (TEXTAREA) after `kind`, `milestoneReason` after
    `milestone`, and after the lens table the tables `names` (Name, Kind,
    From, To, Note; row form `lensModelNameForm`: model locked, name and
    kind mandatory, years with `modelNameFromYearValid` /
    `modelNameToYearValid`, note) and `relations` (Kind, To model, To
    company, Certainty, Note; row form `lensModelRelationForm`: fromModel
    locked, kind, toModel with the rule `modelRelationTargetValid` (a model
    or at least a company, never the model itself), toCompany, certainty
    mandatory, note), providers `namesOfModel`, `relationsOfModel`. 157 rows
    inserted, 147 moved, the same on both DBs.
  - Dry runs, then `tools/apply-migrations.sh` on both DBs with the
    backend stopped (backups `cyrodracs_db/backups/*_20261218_04265*_pre_V0047.db`);
    same output on both.
  - Java: `CameraLensModelName`, `CameraLensModelRelation`, the enums
    `CameraLensModelNameKind`, `CameraLensModelRelationKind`, their
    repositories, `DataFormEntityType` `CAMERA_LENS_MODEL_NAME` and
    `CAMERA_LENS_MODEL_RELATION` (frontend `_kEntityValues`,
    `descriptions.yaml`, GraphQL schema regenerated), the model's
    `summary`, `description`, `milestoneReason`. Importer: writer B7
    (`phase_B7`, `store.set_model_columns`, `write_model_name`,
    `write_model_relation`, `export.name_years`). Tests: importer 29 (new
    B7 writer test: texts, the note appended, names with a range, relations
    with and without a model, the company not repeated, a name never
    overwritten, a second run stores nothing); backend new
    `LensModelTextsAndRelationsTest` (data, the form, a name and a relation
    saved, a relation without target or to itself refused), pinned
    `LensModelFormTest`, `LensModelDatingFormTest`, `LensVersionScreensTest`,
    `YearRulesTest`, `StoredExpressionsCompileTest` (57); UI new
    `ModelTextsAndRelationsTest` (model 873 with its texts and names, model
    6275 with its SUCCESSOR; with `B7_SCREENSHOTS=<folder>` it saves the
    forms), walk-through hints for the relation form (a company, as the rule
    asks for a target) and the name years; 115 UI tests pass (the first full
    run had a timeout in `LensListTest` on the untouched lens form, green
    alone and in the rerun). Docs: `domainEntities.md`, `domain-entities.puml`, the tutorial
    and framework-vs-app entity lists.
- **B6 Done 2026-12-18** (B-Run 2, its last phase; open details decided by
  Claude's recommendation, AU = B, recorded here; the user can overrule them).
  - **Dry run** (copies of the dev DB and the snapshot, the same output;
    `--baseline` end of track A; report in the B-Run findings):
    `companies.yaml` in 211 = stored 211 + skipped 0, `brands.yaml` in 1 =
    stored 1 + skipped 0 (the 36 trade brands are the exporter's skipped
    list, BR), `lens_model.yaml` (producer, brand, builders) in 7,999 =
    stored 318 + skipped 7,681 (producer the same, no builder); no rejected
    record, no dangling reference, no hand edit (the 326 companies and 582
    company names are byte-identical in dev, snapshot and the end-of-track-A
    backup, pinned by sha256 in V0049). Every export producer equals
    photracs' producer; no model names a brand.
  - **Relations: 489 / 43 kinds against the file** (RK, L18.32 finding):
    `companies.yaml` holds 312 relations in the 6 target kinds, 58 rare
    kinds as `notes` and 11 brand licences in its skipped list, 381 in all.
    The gantt files hold 489 relations in 40 German kinds; the other 108
    link two companies that are both outside the 323 lens makers (e.g.
    Graflex – Century, Butcher – Houghton) and were not exported; 2 more
    are the lerebours alias (now `lerebours-secretan`) and a gantt relation
    whose target is a year.
  - **Decided here:**
    - a relation is stored as `company` (the record's company) and
      `otherCompany` (its `to`), not as from / to: the export's direction is
      not consistent (Vivitar → Hanimex "Hanimex Group buys Vivitar", Agfa →
      Rietzschel "Agfa receives Rietzschel's works"); the note says who did
      what. The company form shows both tables, `relations` and
      `relationsTo`, so a company sees every relation it is in;
    - a new company gets the export name without the bracketed part as
      `name` and the whole as `fullName` (L16, as V0009), its years and its
      name history; Polaroid, marked `new: true`, is in photracs already and
      identical (listed, not made twice); new keys that look like photracs
      keys (busch / emil-busch, kodak-ag, kodak-pathe, canadian-kodak /
      kodak, century / century-precision-optics, graflex / graf, king /
      digital-king, nitto / nittoh, t-cooke-sons / cooke) were checked:
      different companies, no alias duplicate. A photracs company's name,
      full name and years are never overwritten (the export gives none for
      them);
    - the rare kinds (NH) become lines of a new company `note`
      (varchar(4000)): "<text> (<kind>, <other company>, <year>)"; the two
      record notes (Deckel, Gauthier) come first; each rare kind is also on
      the review list (RK);
    - brand ownerships keep their certainty and note (the export gives
      them); the brand's record certainty is not stored (no field);
    - builders: a text equal to the company's name is not repeated (56); a
      text-only builder whose text is exactly the name or full name of one
      photracs company is linked to it (49: Fujifilm 14, Mamiya 12, Tokina
      11, Tomioka 5, Kiron 2, Sigma 2, Schneider-Kreuznach 2, Rodenstock 1;
      listed); the rest stays text (52, e.g. "Korea", "Kiron (Kino
      Precision, maker of the Panagor brand)");
    - "sold under" (`soldUnder`, a brand) is built on the model and its form
      (L18.25), empty: no model in the export names a brand;
    - the Brands list goes into the menu group Companies (UN: B6 fills the
      table); company relations and builders get no list of their own;
    - relation, ownership and builder `sources` (162 companies, 201
      builders) are B12's.
  - **Found:** 10 of the 11 brand licences the exporter left "in
    brands.yaml" are not there (only Voigtländer is): Contax at Yashica 1974
    (named in BR), Miranda / Cosina 1985, Wittnauer / Braun 1957, USC /
    Sears 1957, Kmart / Ricoh 1967 and / Petri 1974, JK Imaging / Kodak
    2013, Mint / Rollei 2024, Bell International / Kowa 1959, Promaster /
    Chinon 1978; listed as missing, to ask of knowhowAi or to enter by hand.
  - **Numbers** (both DBs): 449 companies (+123), 861 company names (+279);
    312 company relations (CONTRACT 134, TAKEOVER 61, PARTNER 52, MERGER 38,
    DISTRIBUTION 16, SPIN_OFF 11; PROBABLE 310, GUESSED 2; start year only);
    43 companies with a note (60 lines); 1 brand (Voigtländer) with 3
    ownerships (Voigtländer OWNER 1756–1972, Rollei OWNER 1972–1999, Cosina
    LICENCE 1999–); 321 builders on 318 models (company 194, company with
    its own text 75, text only 52; PROBABLE 305, GUESSED 16; 113 Cosina);
    0 models sold under a brand.
  - **V0049** `V0049__companies_brands_builders.py`: schema (company `note`,
    model `sold_under_id`; tables `company_relation` (kind and certainty
    CHECKs, certainty NOT NULL DEFAULT 'UNKNOWN', table CHECK company ≠
    other company), `brand` (unique source key), `brand_ownership` (kind
    OWNER / LICENCE), `camera_lens_model_builder` (table CHECK company or
    text); indexes) and the importer's B6 writer on `companies.yaml`,
    `brands.yaml`, `lens_model.yaml`; asserts the snapshot sums, the state
    before (counts, companies digest), the counts, review kinds and change
    summary above, models and old companies unchanged, every reference to a
    row, no builder equal to its producer, the CHECKs (rolled-back
    savepoints), foreign key and integrity checks.
  - **V0050** `V0050__companies_brands_builders_screens.py` (Db helper
    copied): `companyForm` gets `note` (TEXTAREA) after `closedYear` and,
    after the role tables, `relations` (Kind, Other company, From, To,
    Certainty, Note; parent `company`), `relationsTo` (Kind, Company, ...;
    parent `otherCompany`), both with the row form `companyRelationForm`
    (company, kind, otherCompany with `companyRelationOtherValid`, years,
    certainty, note), and `brandOwnerships` (Brand, Kind, From, To,
    Certainty, Note); list `brands` "Brands" in Companies with `brandForm`
    (name, note, table `ownerships`) and the row form `brandOwnershipForm`;
    `lensModelForm` gets `soldUnder` after `company` and the table
    `builders` (Company, Text, From, To, Certainty, Note; row form
    `lensModelBuilderForm`: model locked, company with
    `modelBuilderCompanyOrTextValid`, text, years, certainty, note) after
    `names`; six year rules, providers `relationsOfCompany`,
    `relationsToCompany`, `brandsByName`, `ownershipsOfBrand`,
    `ownershipsOfCompany`, `buildersOfModel`, renderer `brandName`. 367 rows
    inserted, 262 moved, the same on both DBs.
  - Dry runs, then `tools/apply-migrations.sh` on both DBs with the backend
    stopped (backups `cyrodracs_db/backups/*_20261218_0508*_pre_V0049.db`);
    same output on both.
  - Java: `CompanyRelation`, `Brand`, `BrandOwnership`,
    `CameraLensModelBuilder`, the enums `CompanyRelationKind`,
    `BrandOwnershipKind`, their repositories, `DataFormEntityType`
    `COMPANY_RELATION`, `BRAND`, `BRAND_OWNERSHIP`,
    `CAMERA_LENS_MODEL_BUILDER` (frontend `_kEntityValues`,
    `descriptions.yaml`, GraphQL schema regenerated), the company `note`,
    the model `soldUnder`. Importer: writer B6 (`phase_B6`,
    `store.create_company`, `write_company_relation`, `write_brand`,
    `write_brand_ownership`, `write_model_builder`, `short_company_name`; key
    kind `brand`). Tests: importer 30 (new B6 writer test: a new company
    made from a relation, relations, the note, a bad target skipped,
    Polaroid not overwritten, the missing brand licence, a brand with its
    owners, builders with the text dropped, linked and kept, a second run
    stores nothing); backend new `LensCompaniesAndBrandsTest` (data, the
    three forms, the Brands list, a relation, builder and ownership saved,
    a relation to itself, a wrong year order and a builder without company
    or text refused), pinned `LensDataTest`, `LensConfigurationTest`,
    `LensModelFormTest`, `LensShutterScreensTest`, `LensVersionScreensTest`,
    `YearRulesTest`, `StoredExpressionsCompileTest` (65); UI new
    `CompaniesAndBrandsTest` (Vivitar's relations both ways, the brand
    Voigtländer with its owners, the Cosina builder of the Nokton 50 mm f/1.5;
    with `B6_SCREENSHOTS=<folder>` it saves the forms), `LensListTest` menu
    with Brands, walk-through hints for the relation, ownership and builder
    forms. Checks: importer 30 tests, backend 387 (1 skipped), Flutter 89, UI 125 passed. The first UI run failed 34 tests: since the Brands list the E2E views reach below the window, and a forced click on such a menu node scrolled the semantics DOM, so later taps opened the list one row off; `EntityList.open` now wheels the tree first (`FlutterUi.scrollMenuIntoWindow`). Docs: `domainEntities.md`,
    `domain-entities.puml`, the tutorial and framework-vs-app entity lists.
  - **B-Run 2 end** (B1, B2, B7, B6, all 2026-12-18; V0042–V0050): the full
    export is in for its dating, mounts, formats and generations, names,
    texts and model relations, companies, relations, the Voigtländer brand
    and the builders; open for the user: the 10 missing brand licences, the
    `$3,9955` price and the Apo-Summicron-R 90 SUCCESSOR (B5, B7 notes); next
    is B-Run 3 (B3 versions, lenses, facts, merges; B4 shutter options).
- **B3 Done 2026-12-18** (B-Run 3; open details decided by Claude's
  recommendation, AU = B, recorded here and in L18.33; the user can
  overrule them).
  - **Dry run** (copies of the dev DB and the snapshot, the same output;
    `--baseline` end of track A; report in the B-Run findings):
    `lens.yaml` versions in 9,252 = stored 9,252 + skipped 0 (1,253 new,
    7,999 `/v1` updated); `lens.yaml` lenses in 14,044 = stored 14,034 +
    skipped 10; `lens_model.yaml` `model_wide` in 56 = stored 0 + skipped
    56 (every one of these models has 2–5 versions, UF: review list),
    `converter_factor` in 49 = stored 42 + skipped 7. Rejected 10 of 23,296
    records (the Rollei duplicates below), no dangling reference, no hand
    edit (lens and version rows equal to the end-of-track-A backup plus
    B1's 210 empty versions, pinned by sha256 in V0051), no key collision
    (the unique lens key is checked over all export lenses and the kept
    old ones, and created again after the moves). A second run stores
    nothing (UR).
  - **Merges and splits against the spec:** **no MV merge** (spec: 25
    models in 12 groups): the export decided "new design" for all twelve
    groups, links them by SUCCESSOR (B7), gives each model its own
    versions and no `replaces` across models; nothing is moved or deleted
    (the children per model before / after are in the findings). **No
    `split_from`.** **RANGE** (spec 570 models / 847 lenses): the export
    split 113 models (179 old RANGE lenses continue as `~<focal>`
    UNIFOCAL lenses; 747 split lenses in all, plus 91 in 9 non-RANGE
    models such as the Tri-Elmar); 457 models stay RANGE (686 lenses), the
    exporter marks them `unknown: [focal_list]` (request 6.3: split only
    where the single focal lengths are known); 39 old RANGE lenses become
    UNKNOWN. **Unknown mount:** the export finds no real mount for any of
    the 666; all continue on the Unknown mount, 135 new ones join them
    (801). The 15 old lenses of the exporter's skipped list (Hasselblad F,
    Rollei SLX / PQ on Shutter, Hologon on Contarex, IX-Nikkor) keep their
    old key and version.
  - **Decided here** (details in L18.33):
    - a lens with `replaces` is that photracs row, updated in place with
      its new key and a `source_key_history` row (RP; 11,281); no lens is
      deleted;
    - the 10 export lenses on Fixed of a version that also has a Rollei
      SLX / 6000 lens are the parser artefact V0024 deleted (A1a): skipped
      with a review entry, not made again;
    - the 201 new lenses on the Shutter mount get the one UNKNOWN shutter
      option every Shutter lens has (A4a; decision SO); B4 replaces it;
    - the long end (`focal_max`, tele aperture) is stored only for
      VARIOFOCAL and RANGE lenses (the lens form hides it otherwise); 30
      UNIFOCAL / UNKNOWN export lenses with a second aperture are listed;
    - 141 lenses lose their old photracs focal because the export gives
      UNKNOWN without a focal (listed, INFO);
    - model dating is not changed to the span of the versions (YL): each
      field is written by one phase (IA), the model dating is B1's; the
      682 models whose dating is not that span are listed (to decide in a
      later round);
    - a version `to` with circa (32) keeps its years, "End year c. <year>."
      goes into the dating reason (the eight fields have no "to circa");
    - converter factors above 10 (7: 21–115 mm) are focal lengths, not
      stored; a factor only on lens type CONVERTER;
    - the Goerz "Stolze system" aperture scale is RELATIVE_EXPOSURE with
      the text in the version note (AN);
    - an order code is a name of kind CODE with its version (VT), on the
      version form; the price when new takes the export `country` as
      `market`, its source stays empty (B12); the record certainty of a
      version or lens is not stored (no field; as B2, B7);
    - filter systems, lens hoods and focus drives get a new menu group
      "Master data" before Cameras (UN; the three lists);
    - G10: the export has no lens years: the lens dating stays empty.
  - **Numbers** (both DBs): 7,999 models, 9,252 versions (910 models with
    more than one; 1,746 version names, 5,565 notes), 14,049 lenses
    (UNIFOCAL 8,985, VARIOFOCAL 3,272, RANGE 686, UNKNOWN 1,106; 363 on the
    new Fuji mounts; 626 on a real generation; mount certainty SURE
    12,342, PROBABLE 906, UNKNOWN 801); 81 filter systems on 4,170 version
    rows (SCREW_IN 4,037 incl. 89 "filter kind not given", DROP_IN 75,
    REAR 33, SLIP_ON 10, FRONT 6, SERIES 5, BUILT_IN 4; 37 unreadable
    values listed); 1,125 lens hoods on 1,719 versions; 8 focus drives;
    aperture mechanisms on 3,221 lenses; 1,214 lens notes (COATING 561,
    FINISH 387, EDITION 266); 568 order codes; 62 prices when new; 42
    converter factors; 826 shutter options; 11,281 key history rows.
  - **V0051** `V0051__versions_lenses_facts.py`: schema (version facts and
    `hood_id`, lens `aperture_mechanism` NOT NULL DEFAULT 'UNKNOWN' with
    CHECK, `focus_drive_id`, `stabilised`, `often_sold_as_kit` NOT NULL
    DEFAULT 0, model `converter_factor`, name `version_id`; tables
    `filter_system`, `camera_lens_version_filter_system`, `lens_hood`,
    `focus_drive`, `camera_lens_note`, `camera_lens_price` with CHECKs and
    unique indexes) and the importer's B3 writer on `lens.yaml` and
    `lens_model.yaml`; asserts the snapshot sums, the state before, the
    counts, review kinds and change summary, no lens deleted, models
    unchanged, shutter options, the numbers above, the CHECKs
    (rolled-back savepoints), foreign key and integrity checks.
  - **V0052** `V0052__version_lens_fact_screens.py` (Db helper copied):
    `lensVersionForm` gets the facts (weightG … smallestAperture,
    apertureScale, hood) after the dating block and, after `lenses`, the
    tables `filters` (row form `lensVersionFilterForm`), `orderCodes`
    (Code, Note; `lensVersionOrderCodeForm`) and `pricesNew` (Amount,
    Currency, Year, Market, Note; `lensPriceForm` with
    `lensPriceYearValid`); `lensForm` gets apertureMechanism (mandatory),
    focusDrive, stabilised, oftenSoldAsKit before `shutterOptions` and the
    table `notes` (Kind, From, To, Text; `lensNoteForm` with two year
    rules) after it; `lensModelForm` gets `converterFactor` after
    `imageCircleMm`, shown only for lens type CONVERTER (snippet
    `modelIsConverter`, reloaded on kind); group `grpMasterData` "Master data" with the lists
    `filterSystems`, `lensHoods`, `focusDrives` (forms
    `filterSystemForm`, `lensHoodForm`, `focusDriveForm`) before Cameras
    (only the group row `grpCameras` moved, V0041's way). 409 rows
    inserted, 205 moved, the same on both DBs.
  - Dry runs, then `tools/apply-migrations.sh` on both DBs with the backend
    stopped (backups `cyrodracs_db/backups/*_20261218_0639*_pre_V0051.db`);
    same output on both.
  - Java: `FilterSystem`, `CameraLensVersionFilterSystem`, `LensHood`,
    `FocusDrive`, `CameraLensNote`, `CameraLensPrice`, the enums
    `FilterSystemKind`, `ApertureMechanism`, `ApertureScale`,
    `CameraLensNoteKind`, their repositories, `DataFormEntityType` entries
    (frontend `_kEntityValues`, `descriptions.yaml`, GraphQL schema
    regenerated); the version facts, the lens facts, the model
    `converterFactor`, the name `version` (model and kind CODE set from
    the version on save). Importer: writer B3 (`phase_B3`; export helpers
    `parse_filter`, `filter_name`, `version_dating`, the RL maps; store
    helpers `update_row`, `insert_row`, `get_or_create`, `link_once`, the
    lens key index drop / restore; `Baseline.changed` compares columns the
    baseline lacks with their defaults). Tests: importer 31 (new
    B3 writer test: a lens updated in place with its history, a second
    lens on the same old lens and an unknown generation skipped, the
    version facts, filter, hood, order code, price, the lens mechanism,
    focus drive and note, a new version, a second run stores nothing);
    backend new `LensVersionsAndFactsTest` (data, the three forms, the
    converter factor's visibility, the Master data lists, an order code,
    filter, price and note saved on their parents, a price year refused),
    pinned the data and form tests of the earlier phases to the B3
    numbers; UI new `LensVersionsAndFactsTest` (a model with three
    versions, a version's facts, filter and price, a lens's mechanism,
    focus drive and notes, the Master data lists; with
    `B3_SCREENSHOTS=<folder>` it saves the forms), `LensListTest` menu
    with Master data and 14,049 lenses, the new lens forms choose the
    aperture mechanism; `EntityForm.save` wheels the save button into the
    window first (the lens form with its notes table is longer than the
    window); the importer's store and pilot tests put the Elmarit-R 35 back
    to its pre-B3 state on their DB copy. Checks: importer 31 tests,
    backend 396 (1 skipped), Flutter 89, UI 136 passed (the first UI run
    failed 7: the save button below the window and the Version column
    first planned for the model's name table, whose row form has no
    version field; both fixed). Docs:
    `domainEntities.md`, `domain-entities.puml`, the tutorial and
    framework-vs-app entity lists.
- **B4 Done 2026-12-18** (B-Run 3; open details decided by Claude's
  recommendation, AU = B, recorded here and in L18.33; the user can
  overrule them).
  - **Dry run** (copies of the dev DB and the snapshot, the same output;
    `--baseline` end of track A; report in the B-Run findings):
    `shutters.yaml` in 6 = stored 6 + skipped 0, its sizes in 25 = stored
    25 + skipped 0, `lens.yaml` lenses with `shutter_options` in 816 =
    stored 212 + skipped 604 (they already hold what the export gives: the
    unknown size, UNKNOWN). No rejected record, no dangling reference (every
    size of every option is in `shutters.yaml`; the producers Deckel, Copal
    and Gauthier are photracs companies since B6), no hand edit (the 625
    options of the end of track A unchanged, the 201 of B3 the SO
    placeholder). A second run stores nothing (UR).
  - **Decided here** (details in L18.33, SHO):
    - a lens whose options are still the one UNKNOWN option of A4a / B3
      gets the export's options in their order, the first **in place of**
      that row (its id stays), the others added; any other state is a hand
      edit, listed and not overwritten (IA);
    - `size: unknown` is the shared size `shutter:unknown:unknown` (US),
      with the export's certainty (113 lenses: PROBABLE);
    - every export shutter has a size "unknown" (`shutter:<slug>:unknown`);
      these are imported as sizes: the collection names them (B13, its
      sizes are not legible on the items);
    - the three producers get the shutter-producer role without years (as
      B1's lens-producer role for Fujifilm); the shutter record certainty
      and note ("years, producer and sizes from general knowledge") are not
      stored (no field, as B2, B3, B7);
    - the 10 Shutter lenses of the exporter's skipped list (Hasselblad F,
      Rollei SLX / PQ; B3) keep their unknown option (listed).
  - **Against the spec:** SR's "about 400 after B4" does not hold: the
    export names a shutter for only 99 of the 826 Shutter lenses; 731
    options stay on the unknown size (614 UNKNOWN, 117 PROBABLE).
  - **Numbers** (both DBs): 7 shutters (Compound 1902, Compur 1912,
    Synchro-Compur 1951 of Friedrich Deckel; Copal of Copal; Ibso 1912,
    Prontor-S 1951 of Alfred Gauthier; unknown), 4 shutter-producer roles,
    26 sizes (3 Copal sizes with cell thread, 7 "unknown"); 833 options on
    the 826 Shutter lenses (822 with one, 1 with two, 3 with three): Copal 0
    45, Copal 3 27, Copal 1 23, Compound III 3, Synchro-Compur 1 3,
    Synchro-Compur 0 1, unknown 731; no years (the export gives none).
  - **V0053** `V0053__shutter_options.py` (data only, no `Db` helper, no
    screen change: A4b's option table and Shutters list show the rows):
    checks the snapshot sums, the state before (one role, shutter and size,
    826 Shutter lenses each with only the UNKNOWN option, the three
    producers without a role), runs the importer's B4 writer on
    `shutters.yaml` and `lens.yaml` and asserts the counts, review kinds,
    skip reasons and change summary above, the shutters with producer and
    years, the sizes, the options by size and certainty, every Shutter lens
    with an option and none on another lens, no size twice on a lens, the
    CHECKs (rolled-back savepoints), foreign key and integrity checks. Dry
    runs, then `tools/apply-migrations.sh` on both DBs with the backend
    stopped (backups `cyrodracs_db/backups/*_20261218_06504*_pre_V0053.db`);
    same output on both.
  - Importer: writer B4 (`phase_B4`; store constants `SHUTTER_*_TABLE`,
    `UNKNOWN_SHUTTER_SIZE`). No Java, Flutter or `test-config.sql` change.
    Tests: importer 32 (new B4 writer test: a shutter with its producer
    role and sizes, a shutter of an unknown company skipped, the unknown
    option replaced in place plus a second one, a lens already the same, a
    hand-edited lens not overwritten, an unknown size skipped, a second run
    stores nothing); backend `LensShuttersTest` (the export shutters and
    producers, the options by size and certainty, lens 2061),
    `LensShutterScreensTest` (the Shutters list with 7 rows, lens 2061's
    option table, the Copal sizes), pinned `YearRulesTest`; UI
    `ShutterScreensTest` (the Shutters list with 7 rows; lens 2061
    "Color-Heliar 105 mm f/3.5" with Synchro-Compur 0 and unknown, the Copal
    sizes with cell thread; with `B4_SCREENSHOTS=<folder>` it saves both
    forms). Checks: importer 32 tests, backend 398 (1 skipped), UI 132
    passed and 5 failed in the first run: `ShutterScreensTest` chose the
    size "unknown · unknown", which is below the window in the list of 26
    sizes, and its open menu made the rest of the class fail; it now chooses
    "Compur · 1", and the class passes (5); no Flutter change.
- **B6b Done 2026-12-18** (B-Run 3, after B4; corrected export files v2 of
  `companies.yaml` and `brands.yaml`; open details decided by Claude's
  recommendation, AU = B, recorded here and in L18.33; the user can
  overrule them).
  - **Export v2** (knowhowAi, 2026-12-18; DELIVERY-v2.md): only
    `companies.yaml` and `brands.yaml` change (the other 12 files are v1's).
    Copied byte-identical with the delivery note into
    `cyrodracs/tools/importer/exports/full-2026-12-18-v2/` with its own
    `SHA256SUMS` (the three lines of knowhowAi's); `full-2026-12-18/` keeps
    the v1 files unchanged, so V0049's checksum check stays valid and no
    applied script changes. New in v2: the top-level field
    `relation_direction` (the record holding a relation is the acting
    party: TAKEOVER buyer → bought, SPIN_OFF parent → new firm, CONTRACT
    client → builder, DISTRIBUTION distributor → maker; MERGER and PARTNER
    without direction), 85 relations turned round, identical duplicates
    dropped, the 6 rebadging relations as CONTRACT client → builder, the
    four brands v1 left out.
  - **Dry run** (copies of the dev DB and the snapshot, the same output;
    report in the B-Run findings): `companies.yaml` in 215 = stored 99 +
    skipped 116 (12 records carry only sources), `brands.yaml` in 5 = stored
    4 + skipped 1 (Voigtländer the same). No rejected record, no dangling
    reference, no hand edit: companies, names, relations, brands and
    ownerships are exactly as V0049 left them (pinned by sha256 in V0054;
    against the end-of-track-A baseline the importer lists the 123
    companies of V0049 as "new rows", which are B6's own imports).
  - **Decided here** (RDR in L18.33):
    - the direction is stored as the order of the two companies plus a flag
      `company_relation.directed` (boolean, NOT NULL DEFAULT false):
      true = `company` acts on `otherCompany`; false = no direction
      (MERGER, PARTNER). The relation form has `directed` as a checkbox
      after `otherCompany`, and both tables of the company form a column
      Directed (✓): in `relations` the company acts, in `relationsTo` the
      other company acts on it;
    - a relation v2 holds the other way round than photracs is turned round
      in place (company and other company swapped, id, note and years
      kept); the flag is set by kind;
    - 5 photracs relations are one relation that v1 held from both sides
      (Agfa / Franka 1965, Agfa / Chinon 1980, Gundlach / Manhattan 1902,
      Ricoh / Pentax 2011, Rollei / Voigtländer 1972; v2 dropped the
      duplicate): the second row is removed, its note, where different
      (3), appended to the one kept with " · ". These are import rows of
      B6 (unchanged since V0049), not user data;
    - v2 still holds 10 MERGER / PARTNER relations from both sides (e.g.
      Konica / Minolta 2003, Olympus / Panasonic 2008), each side with its
      own note: stored as the export gives them (no direction), to merge by
      hand or in knowhowAi;
    - the brand note (Miranda: "From 1985 the Miranda brand (then held by
      the retailer Dixons) was used on cameras built by Cosina.") goes into
      `brand.note` (the field map gets `note` on brands.yaml);
    - `maker:emil-busch` has no record in v2 (its relation is now held by
      Carl Zeiss Jena: Zeiss takes over Emil Busch 1927, turned round): the
      company is a photracs company from before B6 (id 76, founded 1792),
      not B6's; it stays (listed here).
  - **Numbers** (both DBs): 454 companies (+5: Bell International Corp.,
    JK Imaging, MiNT Camera, Pho-Tak Corp. / United States Camera Corp.
    (`maker:usc`), Wittnauer), 867 company names (+6); 12 photracs companies
    got a v2 record only to hold moved relations (e.g. Leitz, Sony,
    Rodenstock); 313 relations (CONTRACT 138, TAKEOVER 58, PARTNER 52,
    MERGER 38, DISTRIBUTION 16, SPIN_OFF 11): 227 the same way round (137
    of them got the flag), 80 turned round, 6 new (Wittnauer → Braun 1957,
    Sears → USC 1957, Kmart → Ricoh 1967, Kmart → Petri 1974, Bell
    International → Kowa 1959, Promaster → Chinon 1978), 5 removed; 223
    directed; 5 brands with 10 ownerships: Voigtländer (3, unchanged),
    Contax (Carl Zeiss OWNER 1974–, Yashica LICENCE 1974–1983), Kodak
    (Kodak OWNER 1892–, JK Imaging LICENCE 2013–), Miranda (Orion / Miranda
    OWNER 1957–1976, the Dixons / Cosina use as note), Rollei (Rollei OWNER
    1920–, MiNT LICENCE 2024–). The 10 brand licences B6 listed as missing
    are now in: 4 as brands, 6 as rebadging relations.
  - **V0054** `V0054__company_relation_direction_and_brands.py`: schema
    (`company_relation.directed`) and the importer's B6 writer on the two
    v2 files (export v2 mode); asserts the snapshot sums, the state before
    (counts, three digests), the counts, review kinds, skip reasons and
    change summary, the old companies unchanged, the new ones, relations by
    kind and direction, only the 10 MERGER / PARTNER pairs held twice, the 6
    rebadging relations, Zeiss Jena / Emil Busch and Rollei / Voigtländer
    turned round, Emil Busch kept, the brands with their ownerships and
    note, the NOT NULL (rolled-back savepoint), foreign key and integrity
    checks.
  - **V0055** `V0055__company_relation_direction_screens.py` (Db helper
    copied): `companyRelationForm` gets `directed` (CHECKBOX) after
    `otherCompany`; the tables `relations` and `relationsTo` of
    `companyForm` get the column Directed after Other company / Company. 10
    rows inserted, 45 moved, the same on both DBs.
  - Dry runs, then `tools/apply-migrations.sh` on both DBs with the backend
    stopped (backups `cyrodracs_db/backups/*_20261218_071304_pre_V0054.db`);
    same output on both.
  - Java: `CompanyRelation.directed` (GraphQL schema regenerated). Importer:
    B6 writer in export v2 mode (`relation_direction` present):
    `store.place_company_relation` (same / direction set / turned round /
    stored), `DIRECTED_RELATION_KINDS`, `_relations_not_in_v2` (a relation
    held from both sides removed with its note kept, any other listed and
    kept), the brand note; field map: `relation_direction` (top level) and
    the brand `note` to B6. Tests: importer 33 (new B6b test: a relation
    turned round, one given its direction, a new one, a duplicate removed
    with its note kept, an undirected pair kept, a new brand with its note,
    a second run stores nothing); backend `LensCompaniesAndBrandsTest` (the
    direction by kind, the rebadging relations, Rollei / Voigtländer once,
    Emil Busch kept, the five brands, Contax's owners, the Directed column
    and checkbox, a directed relation saved), pinned `LensDataTest`,
    `LensConfigurationTest`, `YearRulesTest`; UI `CompaniesAndBrandsTest`
    (Vivitar's CONTRACT with Tokina directed, Hanimex's takeover of Vivitar
    in the "named by" table, 5 brands, Contax with Carl Zeiss and Yashica;
    with `B6_SCREENSHOTS` also `b6b-*.png`), `BooleanCellsTest` comment.
    Docs: `domainEntities.md`, `domain-entities.puml`. Checks: importer 33
    tests, backend 400 (1 skipped), UI 137 passed (also the B4 test fix in
    a full run); no Flutter change.
  - **B-Run 3 end** (B3, B4, B6b, all 2026-12-18; V0051–V0055): the full
    export is in for versions, lenses, lens facts, shutters and shutter
    options, and the corrected companies and brands with directed
    relations; open for the user: the 682 models whose dating is not the
    span of their versions (YK), the 10 MERGER / PARTNER pairs held from both
    sides, the `$3,9955` price and the Apo-Summicron-R 90 SUCCESSOR (B5, B7
    notes); next is B-Run 4 (B8 constructions and patents, B9 setup data,
    B10 lines).
- **B8 Done 2026-12-18** (B-Run 4, its first phase; open details decided by
  Claude's recommendation, AU = B, recorded here and in L18.33; the user can
  overrule them).
  - **Dry run** (copies of the dev DB and the snapshot, the same output;
    `--baseline` end of track A; report in the B-Run findings):
    `construction_types.yaml` in 53 = stored 53 + skipped 0,
    `patents.yaml` 1,244 = 1,244 + 0, `constructions.yaml` 5,276 = 5,276
    + 0, `lens_model.yaml` (`construction_type`) 53 = 53 + 0,
    `refuted_links` 56 = 56 + 0, photracs models (EG / NH) 4,960 = 4,960
    + 0. No rejected record, no dangling reference, no hand edit (the
    model count columns of the 7,789 old models equal the end-of-track-A
    backup, the model notes what B7 / B6 wrote; both pinned by sha256 in
    V0056). The 212 `bauart_lines` of `construction_types.yaml` are B10's
    (the export put their types on the constructions already, correction
    11). **Spec numbers against the export:** the spec's 1,637 patents
    and 1,755 designs were counted in the sources before the export merged
    them: the export gives 1,244 patents (69 written twice merged, XF P5;
    56 added because a source cites them) and 1,347 designs (43 merged
    several design ids) plus 3,929 bare constructions it made from the
    catalogue counts; imported as the files give them.
  - **Decided here** (CN, CTY, DSG, EVD, DTX, NHD, RFN in L18.33): a
    construction's `name` is its design id; the model-level
    `construction_type` sets the type of the model's own construction where
    it has none (GUESSED, 36), a model without one gets a bare
    construction for it (6); the designer is the export's person text; the
    link `evidence` (1,445) stays for B12; a model with counts, a type or a
    real design text but no own construction gets a bare
    `construction:bare:<catalogue id>` (EG: 60 with counts, 79 with only a
    design text, 6 with only a type); the 93 real design texts go into the
    note of the model's own construction(s) as "Old photracs design text:
    …" (85 constructions; shared ones once), "n/?" (65) and "unknown"
    (69) go; the 22 models whose counts differ from all their own
    constructions keep their old numbers in the note of their links ("Old
    photracs counts of the model: 6/5", 24 links), so the contract loses
    nothing; refuted links (PC) become "Refuted construction <name>
    (<evidence>)" in the model note (35 models got a first note, 41 in
    all).
  - **NH comparison** (the 22, on the review list with the 389 exporter
    conflicts of `lens_model.yaml` B7 routed here and the 828 of
    `constructions.yaml`): e.g. AF Nikkor 50 mm f/1.8 6/5 against the
    patent example 5/5; Canon EF 400 mm f/2.8L IS III 17/13 against
    `us20180095255_example02p` 7/3 (a partial example, to check in
    knowhowAi); Nikkor-H Auto 300 mm f/2.8 6/5 against 11/8; 5 models
    had no group count (Orestegor 200 / 300 / 500, Tele-Iscaron 135,
    Lithagon 35). The spec's example 2361 Elmarit-R 35 mm is 7/6 on both
    sides now (`fr1471493_example01p`).
  - **Numbers** (both DBs): 53 construction types (47 with a parent), 8
    features, 1,244 patents (261 with a kind code), 5,421 constructions
    (1,347 designs, 3,929 bare of the export, 145 bare for photracs
    models; type PROBABLE 1,141, GUESSED 243 + 36 + 6; 115 with a
    designer), 737 feature links (ASPHERICAL 503, ED 169,
    INTERNAL_FOCUSING 65), 1,276 patent links (289 with an example
    number), 5,633 model links (OWN_DESIGN 5,424, TYPE_EXAMPLE 209).
  - **V0056** `V0056__constructions_types_patents.py`: schema (the seven
    tables with the type-certainty, kind and certainty CHECKs, unique
    source keys and pairs, the eight features of VL seeded) and the
    importer's B8 writer on the four files; asserts the snapshot sums, the
    state before (two digests), the counts, review kinds and change
    summary, the model counts unchanged, rows per table, every model with
    counts has an own construction, every real design text in a
    construction note, the 22 differing models and their 24 link notes, the
    type tree, no dangling link, the CHECKs and unique pairs (rolled-back
    savepoints), foreign key and integrity checks.
  - **V0057** `V0057__construction_screens.py` (Db helper copied, with
    delete): `lensModelForm` loses `elements`, `groups`, `design` and gets
    the GRID `constructions` after `names` (Construction, Kind, Elements,
    Groups, Type, Certainty, Note; row form `lensModelConstructionForm`):
    the counts are read-only columns of the construction (NH); the rules
    lensModelElementsValid / lensModelGroupsValid become
    constructionElementsValid / constructionGroupsValid (same rows);
    forms `constructionForm` (name, counts, type, typeCertainty, designer,
    note; tables features, patents with example, models read-only),
    `constructionTypeForm` (parent, fromYear with
    constructionTypeFromYearValid), `patentForm`, `lensFeatureForm`, row
    forms `constructionFeatureForm`, `constructionPatentForm`; menu group
    Construction after Companies (Constructions, Construction Types,
    Patents; UN) and Lens Features at the end of Master data. 417 rows
    inserted, 16 deleted, 73 moved, the same on both DBs.
  - **V0058** `V0058__drop_model_counts_and_design.py` (NH contract, as
    V0034): asserts that nothing is lost (every model with counts has an
    own construction, 4,839 hold its counts, the 22 others keep theirs in
    every own link note, the 227 design texts are 65 "n/?" equal to the
    element count, 69 "unknown" and 93 in a construction note; no index,
    view, trigger or config row names the columns), then drops
    `element_count`, `group_count`, `elements_groups` (22 columns left).
  - Dry runs, then `tools/apply-migrations.sh` on both DBs with the backend
    stopped (backups `cyrodracs_db/backups/*_20261218_07455*_pre_V0056.db`);
    same output on both.
  - Java: `CameraLensConstruction`, `CameraLensConstructionType`,
    `CameraLensFeature`, `CameraLensConstructionFeature`, `Patent`,
    `CameraLensConstructionPatent`, `CameraLensModelConstruction`, the enum
    `CameraLensModelConstructionKind`, their repositories and
    `DataFormEntityType` entries (frontend `_kEntityValues`,
    `descriptions.yaml`, GraphQL schema regenerated); `CameraLensModel`
    without `elements`, `groups`, `design`. Importer: writer B8
    (`phase_B8`, `_photracs_models`, `store.construction_name`,
    `design_text_kind`, `type_ancestors`, `append_note`), field map: the
    patent `note`; the CLI refuses `--write B8` before V0056. test-config:
    the test field e2eVDesign binds `datingReason` (the design column is
    gone). Tests: importer 34 (new B8 writer test: type with parent,
    patent lists, a leading-zero number refused, a model not in photracs,
    a refuted link, a bare construction with counts, type and design
    text, an "unknown" text dropped, differing counts listed and kept, a
    second run stores nothing); backend new `LensConstructionsTest`
    (data, link notes, refuted note, the model's constructions table, the
    construction form, lists and menu, the count rule on the construction,
    a link saved), pinned `LensDataTest` (counts through the construction),
    `LensModelFormTest`, `LensModelDatingFormTest`,
    `LensVersionScreensTest`, `LensMarketPricesTest`,
    `LensModelTextsAndRelationsTest`, `YearRulesTest`,
    `StoredExpressionsCompileTest` (70), `ValidityRuleTest`,
    `LensEntitiesRoundTripTest`; UI new `ConstructionsTest` (model 284
    with its construction 7 / 6, construction 551 with type, feature,
    patent JP S61212814A and its two models, patent CH 314381; with
    `B8_SCREENSHOTS` also `b8-*.png`), `YearFieldsTest` (focus field
    `imageCircleMm` instead of `design` / `elements`); the menu grew past the window, so Flutter no longer builds the e2e group's nodes at the start: testkit `FlutterUi.menuNode` scrolls the menu down to a node (used by `EntityList.open` and `AppLoadsTest`), `LensListTest` lists the new menu nodes. Checks: importer 34,
    backend 404 (1 skipped), Flutter 89, UI 151 passed.
- **B9 Done 2026-12-18** (B-Run 4, its second phase; open details decided by
  Claude's recommendation, AU = B, recorded here and in L18.33 as SUD, SUM,
  SUV; the user can overrule them).
  - **Where the data is:** the full export (`full-2026-12-18`, sha256 of
    every file checked) carries **no** setup data: no file and no field of
    `constructions.yaml`, `lens.yaml` or `lens_model.yaml` holds surfaces,
    aspherics or zoom data. They are in the knowhowAi patents DB
    `lenses.sqlite` (L18.18 table: 37,105 surfaces, 11,561 aspheric
    coefficients, 2,906 zoom positions, 11,541 gaps), whose copy
    `cyrodracs/tools/migrations/lenses/lenses.sqlite` is in git since V0009
    and still byte-identical to knowhowAi's file (sha256 `876ece5e…`). The
    export's construction keys are the design ids of that DB
    (`construction:<design id>`, CN), so B9 copies by design id, as B0's field
    map had planned ("B9 copies setup data from lenses.sqlite"; L18.18
    "photracs can do itself: copy surfaces, aspherics and zoom data 1:1").
  - **Dry run** (copies of the dev DB and the snapshot, the same output;
    report in the B-Run findings): `lenses.sqlite design` in 1,755 = stored
    1,347 + skipped 408: 360 designs the export left out (no model link, so
    no construction in photracs) and 48 the export merged into another design
    (`merged_design_ids`; 42 of them with other surfaces). None rejected for
    its data; no dangling reference (every coefficient has its surface, every
    gap its position and surface). **Hand edits:** none possible: the four
    tables are new, and the constructions are as V0056 left them (id and key
    of all 5,421 pinned by sha256, the same in dev and snapshot).
  - **Decided here** (SUD, SUM, SUV in L18.33): the source is the sha-pinned
    `lenses.sqlite`; a merged design keeps only the setup of the design that
    names the construction (the other 48 stay in the source, listed); the
    design-level values (focal length, aperture, field, back focus of the
    patent example, the conic convention and the German check notes) are not
    stored: no field (LS: "no calculation results").
  - **Numbers** (both DBs): 28,733 surfaces, 9,391 aspheric coefficients,
    2,356 zoom positions, 9,430 gaps on the 1,347 design constructions (519
    with aspheric coefficients, 755 with zoom positions); bare constructions
    have none. Every construction has as many surfaces as its design.
  - **V0059** `V0059__lens_setup_data.py`: schema (`camera_lens_surface`
    with surface_index, radius, thickness, nd, vd, semi_diameter, stop and
    mirror NOT NULL DEFAULT 0, conic, extra; `camera_lens_aspheric_coefficient`
    with surface, power, coefficient; `camera_lens_zoom_position` with
    position, focal, back_focus, f_number; `camera_lens_zoom_gap` with
    zoom position, surface_index, distance; each with its unique pair) and the
    importer's B9 writer; asserts the export and `lenses.sqlite` sums, the
    constructions before, the counts, review kinds, skip reasons and change
    summary, rows per table, the surface count of every construction against
    its design, every column of three designs against the source, no dangling
    row, the unique pairs and NOT NULLs (rolled-back savepoints), foreign key
    and integrity checks.
  - **V0060** `V0060__lens_setup_screens.py` (Db helper copied):
    `constructionForm` gets the GRIDs `surfaces` (No., Radius, Thickness, nd,
    vd, Semi-diameter, Stop, Mirror, Conic; row form `constructionSurfaceForm`
    with the GRID `asphericCoefficients`, row form `asphericCoefficientForm`)
    and `zoomPositions` (Position, Focal, Back focus, f-number; row form
    `zoomPositionForm` with the GRID `gaps`, row form `zoomGapForm`) after
    `models`; providers and the renderers `surfaceCaption`,
    `zoomPositionCaption`; no list of their own. 249 rows inserted, the same on
    both DBs.
  - Dry runs, then `tools/apply-migrations.sh` on both DBs with the backend
    stopped (backups `cyrodracs_db/backups/*_20261218_0838*_pre_V0059.db`).
  - Java: `CameraLensSurface`, `CameraLensAsphericCoefficient`,
    `CameraLensZoomPosition`, `CameraLensZoomGap`, their repositories and
    `DataFormEntityType` entries (frontend `_kEntityValues`,
    `descriptions.yaml`, GraphQL schema regenerated). Importer: writer B9
    (`phase_B9`, `store.read_setup`, `write_setup`), CLI option `--setup`
    (warns when the file is not the pinned one). Tests: importer 35 (new B9
    writer test: a design stored with its coefficients and zoom data, a merged
    one and one without construction skipped, a second run stores nothing);
    backend new `LensSetupDataTest` (the counts, every column of a surface,
    the coefficients of a surface, the zoom data, the construction form and
    row forms, a surface with a coefficient saved), `LensConstructionsTest`
    (form keys); UI new `LensSetupTest` (construction 8 with surface 17 and
    its four coefficients, construction 11 with three zoom positions and the
    gaps of position 1; with `B9_SCREENSHOTS` also `b9-*.png`).
    `WalkThroughTest` gets hints for the four unique numbers (surface 99,
    power 98, position 99, gap 99: its default 1 collided with an imported
    row). Docs: `domainEntities.md`, `domain-entities.puml`, entity types in
    `descriptions.yaml`, tutorial and framework-vs-app. Checks: importer 35,
    backend 409 (1 skipped), Flutter 89, UI 152 of 155 in the full run (the
    walk-through's three add / delete rows on the new tables, the third a
    follow-on timeout), after the hints `WalkThroughTest` 72 of 72.
- **B10 Done 2026-12-18** (B-Run 4, its last phase and the end of the
  autonomous run; open details decided by Claude's recommendation, AU = B,
  recorded here and in L18.33 as LNP, LNS, LNB; Q2 applied).
  - **Dry run** (copies of the dev DB and the snapshot, the same output;
    report in the B-Run findings): `lines.yaml` in 382 = stored 382 + skipped
    0 (Q2: what the file gives; the spec's 573 lines and 143 `system` lines
    were counted in the sources before the export sorted them), `lines.yaml
    system_lines` 143 = 143 placed + 0. No rejected record, no dangling
    reference (every producer, parent, member and target exists). **Hand
    edits:** none possible: the tables are new; the models (id, key,
    producer) are as B8 left them (sha256 pinned, the same in dev and
    snapshot), and no lens-producer role had to be created.
  - **Decided here** (LNP, LNS, LNB in L18.33): a member whose model has
    another producer than the line is stored and listed (6: five Olympus
    M.Zuiko PRO models in OM Digital's line PRO, the Leitz Super-Angulon-R
    21 mm in Schneider's line Kleinbild); the `system_lines` need no row of
    their own: 34 are lines of the file (28 SYSTEM, 6 SERIES), 104 point to a
    mount and 5 to a Nikon F generation (Pre-AI, AI, AI-S, AF, AF-D), whose
    lenses are on them since B2 / B3 (XF P3); the 212 bauart lines are no
    lines (ML): 104 gave their type to the constructions in B8 (correction
    11), 108 mix several types and give nothing. The 46 line rules give
    nothing (LKD; the export does not carry them). The line's record
    certainty is not stored (as B8).
  - **Numbers** (both DBs): 382 lines (224 SERIES, 130 GROUP, 28 SYSTEM) of
    66 producers, 220 with a GROUP parent of the same producer (GROUP lines
    have no parent and no members), 251 with a from year, none with a to
    year; 3,154 members, 2,517 models in a line (340 in more than one).
  - **V0061** `V0061__lens_lines.py`: schema (`camera_lens_line` with name,
    producer, kind CHECK SERIES / SYSTEM / GROUP, parent, from_year,
    to_year, note, source_key; `camera_lens_line_member` with the unique pair
    line / model) and the importer's B10 writer on `lines.yaml` and
    `construction_types.yaml`; asserts the snapshot sums, the models before,
    the counts, review kinds and change summary, rows per table and per
    kind, every parent a GROUP line of the same producer, no dangling row,
    the CHECK and unique pair (rolled-back savepoints), foreign key and
    integrity checks.
  - **V0062** `V0062__lens_line_screens.py` (Db helper copied): list
    `lensLines` "Lens Lines" in the group Lenses after Lens Models (Name,
    Producer, Kind, Parent, From, To); form `lensLineForm` (producer, name,
    kind, parent, fromYear / toYear with the rules lensLineFromYearValid /
    lensLineToYearValid, note; tables `members` with row form
    `lensLineMemberForm` and `lines`, the lines of a group, read-only); the
    model form gets the table `lines` (Line, Kind, Parent) after
    `constructions` (L18.25), builders, relations and market prices move
    behind it. 162 rows inserted, 70 moved, the same on both DBs.
  - Dry runs, then `tools/apply-migrations.sh` on both DBs with the backend
    stopped (backups `cyrodracs_db/backups/*_20261218_0907*_pre_V0061.db`).
  - Java: `CameraLensLine`, `CameraLensLineMember`, the enum
    `CameraLensLineKind`, repositories and `DataFormEntityType` entries
    (frontend `_kEntityValues`, `descriptions.yaml`, GraphQL schema
    regenerated). Importer: writer B10 (`phase_B10`). Tests: importer 36 (new
    B10 writer test: a group with a series and its members, a rule kind and
    a member not in photracs refused, a member of another producer listed,
    system lines placed or skipped, a second run stores nothing; the B9 test
    builds its tables only when missing); backend new `LensLinesTest` (counts,
    the AF-I line, list, forms, the model's lines table, a membership saved),
    pinned `LensModelFormTest`, `LensVersionScreensTest`, `YearRulesTest`
    (two year pickers, 764 rule runs), `StoredExpressionsCompileTest` (72);
    UI new `LensLinesTest` (the AF-I line in the list and its six members,
    the group "F autofocus" with its four lines, the model's lines table;
    with `B10_SCREENSHOTS` also `b10-*.png`), `LensListTest` (menu, 29
    nodes), `WalkThroughTest` (line year hints); testkit `FlutterUi.menuNode`
    also scrolls up (the menu grew again: once scrolled to its end, Flutter
    drops the nodes at the top, and opening Lens Models timed out).
    Docs: `domainEntities.md`, `domain-entities.puml`, entity types in
    `descriptions.yaml`, tutorial and framework-vs-app, `dev/testing.md`
    (menuNode). Checks: importer 36, backend 412 (1 skipped), Flutter 89, UI
    162 of 162 (the first full run had 160 of 162: the menu test's count and
    the walk-through's Lens Models, fixed as above).
  - **B-Run 4 end** (B8, B9, B10, all 2026-12-18; V0056–V0062): the full
    export is in for constructions, types, features and patents, the lens
    setup data (from the patents DB) and the lens lines; this ends the
    autonomous run of track B (AU = B). Open for the user: the 22 differing
    model counts (NH comparison), the 48 merged designs whose own setup is not
    copied (SUM), the 6 members of another producer (LNP), and the earlier
    lists (YK, the MERGER / PARTNER pairs); next are B11–B13 with their
    topics (L18.1 status).
- **Order in track B** (corrected by review 11 F6): B0 first, then B5
  (small, visible; reads the price files directly and needs no export
  file, XF P6); with the full export B1, B2, B7 and B6; then B3 (needs
  B1 for the new models and B2 for the mounts and generations its lens
  keys name; it moves all children of merged models, also B5's
  prices) and B4; then B8 → B9 / B10; B11 after the cameras topic, B12
  after the framework concept, B13 after B3 and B12. The B-Runs below
  group them. Decisions NX / OR: lens phases first, the separation
  later.
- **Soonest visible:** A0 (menu groups), then A1b (mount kinds, the
  Unknown mount, the application area). After the export: B5.
- **Counts:** R0, R1, P1; 15 phases on today's data (A0–A4b, with A3c
  split into A3c-1 and A3c-2), 17 build phases with R0 and P1; 14
  phases after the export (B0–B13).

**Run layout** (decision Layout, round 108; parley topic
`lens-model-update`, section "Implementation layout"). Every user
action is pulled to a run boundary. Only four things can need the
user: visual choices (two mock-ups), sending R1 and relaying the other
Claude's answers, the commit and push words, and looking at visible
results. The first two are moved in front of Run 1 or to its end, the
commit word is given once per run up front (CO), and the looking is
batched at the run end.

- **T0, before Run 1** (one short session, no code): Claude finishes
  the export request R1 (0.5 h, the R1 phase); the user reads it and
  sends it to the photography Claude, and parley notes the date (R1
  done). The user approves this layout and ticks Run 1 in the Work tab
  (Start). The mock-ups are not made here: they come at the end of
  Run 1, so T0 stays short.
- **Every phase** does the fixed steps above (BK, dry run, both DBs,
  `./mvnw test`, `flutter test` if Flutter changed, `run.sh`, docs
  `build` and `check`, the snapshot line, findings, backend restart,
  herald `info`). A run ends with herald `done`, "ready to look".

| Run | Phases in order (h) | About | Stop points | The user looks at (end of run) |
|---|---|---|---|---|
| 1 Foundations | R0 (0.5), P1 (3), A0 (1), mock-ups without code: the A2c dating block and the A3a-2 model form with versions and lens tables, version form, generation table on the mount form; light and dark, one recommendation each (about 1) | 5.5 h | after R0, P1, A0 | T1: the **menu** with the four groups Lenses / Mounts and shutters / Companies / Cameras, every one of the 10 lists opens; **chooses both mock-ups** in parley; push word |
| 2 Mounts, area, certainty | A1a (2.5), A1b (1.5), A2a (1) | 5 h | after A1a (largest risk done), A1b, A2a | T2: the **mounts list** with 125 rows, "Unknown mount" with 666 lenses, no X-Mount; the **mount form** with kind, flange, from and to years; the **lens form** with the application area select, mount required, certainty SURE / PROBABLE / GUESSED / UNKNOWN; push word |
| 3 Model dating | pre-check of the R1 answer, then A2b (1.5), A2c (2, per chosen mock-up), A2d (1.5) | 5 h | after A2b, A2c | T3: the **model form dating block** (8 fields, mock-up order), the save rules (from earliest after to latest is refused), the **lensModels list** without the Doubtful column, the model caption; push word |
| 4 Versions, generations, lens key | A3a-1 (2), A3a-2 (2.75, per chosen mock-up), A3b-1 (1.5) | 6.25 h | after A3a-1, A3a-2, A3b-1 | T4: the **model form** with the versions table before the lens table and a Version column; the **version form**; the **mount form** generations table; the **lens form** with Version (filtered by model) and Generation (filtered by mount), both required; saving a lens without them is refused; push word |
| 5 Focal to the lens, contracts, shutters | A3b-2 (2), A3c-1 (1.5), A3c-2 (2), A4a (1.5), A4b (1.5) | 8.5 h | after A3b-2, A3c-1, A3c-2, A4a | T5: the **lens form and lenses list** with focal kind, focal from / to and apertures; the **model form** without focal fields, with a read-only lens overview; a lens added in a **version form**; the **lenses list** without "+"; a lens on mount "Shutter" with the **option table** and its "unknown" row; the **Shutters list** under Mounts and shutters with a sizes table; the **company form** with the shutter-producer role; push word. Track A done |

- **Why this grouping:** Run 1 depends on nothing open (P1 must come
  first, R0 makes the frozen counts equal in both DBs, A0 is the first
  visible result), and the mock-up choice lands on its end instead of
  blocking Runs 3 and 4. Run 2 is the lens-to-mount link (A2a turns
  A1a's empty certainty into UNKNOWN). Run 3 is one expand / switch /
  contract chain. Run 4 is one feature plus the invisible A3b-1. Run 5
  holds the last move and the two drops, then the shutters (AP: A4
  needs only A1a, A2a and A0; at the end, V0036 / V0037 are applied in
  number order). Total about 30 h plus T0.
- **Commits (decision CO, round 108):** the run's phases are ticked
  with the commit rule "commits itself" (`parley.sh phase <id>
  commit-rule self`, as for CW51A). Pressing Start for a run is the
  user's word for the commits of exactly that run's phases. Each phase
  commits locally, one commit per phase and repo (IB), only when all
  its checks are green; a red check means no commit, and the run stops
  at the previous safe point. **Push** stays a separate word, after
  the user has looked at the run result. A problem found when looking
  gets a fix phase on top (no history rewrite). Committing per phase is
  needed because the snapshot DB changes in every phase: a run's
  phases could not be split into separate commits afterwards.
- **Safe stops:** a stop point is any phase boundary after the phase
  has committed and the backend is restarted. Before each phase Claude
  checks the usage and starts it only if the session has more left
  than the phase needs plus a margin (rule of thumb: about 25 % left
  for phases of 2 h or more, 15 % for smaller ones; never below the
  10 % stop). It never stops inside a phase on purpose. Most critical
  not to interrupt: A1a (deletes), A3b-1 (key swap), A2d, A3c-1 and
  A3c-2 (drops). Resuming after a session or week limit needs only
  Start on the still-ticked phases (or "continue" in the chat).
- **Rollback:** if a limit still hits inside a phase, the rollback
  above applies (restore both `_pre_V00NN` backups, `git restore` in
  each repo, backend stays stopped); it is noted in the findings, and
  the phase restarts cleanly in the next session.
- **R1 and the wait:** R1 is sent at T0, so its lead time (about four
  working days) runs parallel to all of track A; no run waits for it.
  The user relays the answers into the parley topic whenever they
  arrive (pilot sample first, then the full export). Claude reads the
  topic at each run's pre-check. Before Run 3: if the `year_min` /
  `year_max` answer is there, A2b maps it directly; if not, A2b uses
  IB's mapping and the fallback correction script applies. The kinds
  of the small mounts and the Fuji X mounts are not needed in track A
  (B2).
- **Track B runs** (after Run 5: the script numbers V0022–V0037 belong
  to track A, and a B script in between would shift them; each B phase
  is one to three phases of the size above, so a B-Run is about 1.5 to
  6 h per phase; each B-Run has its own gate and end touch point):

| B-Run | Phases | Gate (before the run) |
|---|---|---|
| 1 | B0 importer (built on the pilot; the pilot import only on a DB copy, PL), B5 market prices (read directly) | pilot sample received and reviewed in a parley round; review 7's B0 points decided (how B0 stores `replaces`, one import per area against the phases) |
| 2 | B1 dating details and new models, B2 real mounts and generations (kind NOT NULL at its end, MKN), B7 names, texts and notes (LN), B6 companies and brands | full export received; brand rule for the 36 trade brands |
| 3 | B3 versions, lenses, facts, splits and merges (MV; moves all children of merged models), B4 shutter options | RF11 lists (aperture mechanism, focus drive, filter system) |
| 4 | B8 constructions and patents, B9 setup data, B10 lines (no LK, LKD) | Q2; values with no home (element / group counts next to bare constructions) |
| later | B11 (after the cameras topic), B12 (after the framework record link), B13 (after B3 and B12, with the camera-key step) | other topics |

- **Working on alone in track B** (decisions AU = B and PU = B, rounds
  121 / 125, L18.32): Claude decides new questions by its
  recommendation (recorded in this spec, the user can overrule them),
  starts the full export of all makers by itself if the pilot import is
  clean, and runs to the end of B-Run 4 under the usage rule. Push stays
  on the user's word.
- **Open points and when they are needed:** none blocks Runs 1–5. NX
  is answered at T0 by the start; the two mock-up choices at T1; the
  `year_min` / `year_max` meaning ideally before Run 3 (not blocking:
  fallback); the B-Run gates above. `ItemPrice` is not in track B: it
  is its own later topic (IP).

### L18.20 Open points

Open questions of the topic. Points marked **decided: ID** were
answered in rounds 72–75 (L18.23), 76–77 (L18.24), 79–86 (L18.26),
90–93 (L18.28), 97–99 (L18.29), 100–106 (L18.30), 108 (L18.31) or 119
(L18.32) and are kept so
that references stay readable; everything else is still open.

**Still open:**

- **NX** — next steps (below): since round 108 only the start (T0);
- **Q2** — decided 2026-12-18 (L18.33): the full export's count rules;
- **the rest of RF11** — the real mount for the 666 Unknown-mount
  lenses (export content) and the lists for aperture mechanism, focus
  drive and filter system (with the first export sample, VL). Settled
  in rounds 97–99: the area in the lens key (XP), the `system` lines
  (XF P3), the patent keys (XF P5) and the market prices (XF P6, read
  directly);
- **form key check on an edit** (found in A3b-1, 2026-12-17; not new,
  the A1a key behaved the same): editing a lens onto the key of another
  lens gives the raw SQLite error instead of "Duplicate: …", because
  `DataFormPersistenceService` loads the edited entity as managed and
  the key check's JPQL count flushes it first
  (`DataFormPersistenceService:609–668`). A3b-2's phase text does not
  cover the key check, so it stays open here; pinned by
  `LensFocalOnTheLensTest.anEditOntoTheKeyOfAnotherLensIsRefused`;
- **the read-only relay `company` stays empty after a focal kind
  change** (found in A3b-2, 2026-12-17; not new: the model form's chain
  of V0019 works the same way): choosing another focal kind empties the
  direct dependent `company`, the evaluation answers with its value
  ("Sony" for lens 233, `hasValue` true, seen in the UI test's network
  trace), yet the form keeps showing it empty until it is opened again
  (`form_renderer_view.dart` `_updateValue` / `_evaluateForm`). The
  "to" fields and their values are right; only the shown company is
  missing. Not fixed in A3b-2 (bugs are explained first, the user
  decides the fix);
- **delete in the model's read-only lens overview** (found in A3c-2,
  2026-12-17): `lensModelForm.lenses` has no "+" and no row form since
  V0035, but every GRID offers the delete icon
  (`form_renderer_view.dart`, `onDeleteAction` is set for every GRID), so
  a lens can still be deleted from the model form. A read-only GRID
  setting is a framework question (`gridElement.md` G9), not decided
  here;
- **pending rows of a hidden table** (seen in the code in A4b,
  2026-12-17, not tried in the app): on a new lens, options added in `shutterOptions` before the first save
  stay pending and are saved even when the mount is switched away from
  Shutter before saving (the save empties hidden fields, a GRID has no
  value of its own). Whether a hidden GRID drops its pending rows is a
  framework question (`gridElement.md` G9), not decided here;
- **version select after A3c-2** — **decided: VS** (round 106): no "+"
  on the `lenses` list after A3c-2; a new lens is added in its
  version's lens table. A version select with a computed caption may
  come later with CW51B I4;
- **smaller points of review 9** — **decided in round 108**
  (L18.31):
  - LK never applies as written → **decided: LKD** (LK dropped: the
    line kinds are rule filters, not data; B10 imports only lines;
    L18.11);
  - whether the mount kind becomes NOT NULL after B2 → **decided: MKN**
    (yes, at the end of B2, after an assert of 0 NULL kinds; L18.6);
  - when `ItemPrice` is built → **decided: IP** (later, in its own
    topic; L18.15, L18.16);
  - where the source notes lost in V0009 go (2,316 models, not "about
    2,200") → **decided: LN** (into their fields in the export, the
    rest as the English model `note`; L18.18);
- **review 7's track B points** — how B0 stores `replaces`, one import
  per area against the phases (review 11 F6 corrected the order, the
  run layout groups the phases), the brand rule for the 36 trade
  brands, values with no home: each is a gate of its B-Run (L18.19,
  run layout);
- **NX — next steps.** This spec is the first step; the phase plan,
  its order (IO) and the run layout (round 108) are decided (L18.19).
  No phase has started; the start is T0.

**Contradictions found, to be decided.** The spec gives two answers and
no decision settles it (review 5):

- **Q1 Serial number ranges: per maker or per model / line.** **Decided:
  SN** (company required, model or line optional, reference points and
  method TABLE / LINEAR; L18.11, L18.15). L18.11
  (decision SF) says "belong to a model or a line, not to the whole
  company"; L18.15 (decision IT) says "per maker"; the picture follows
  IT (`SerialNumberRange --> PhotoEquipmentCompany`). Real data is
  mostly company-wide with interpolation: knowhowAi `markings.yaml` has
  17 serial datings from espensusort.no, one says "Goerz-Stützpunkte
  30.000 = 1896, 100.000 = 1900, linear"; the Cooke Anastigmat 5.75 in
  f/4.5 is dated from comparison numbers 104857, 112510 and 122831
  ("Näherung"). Review 5 proposes: company required, model or line
  optional, anchor points (serial → year, with a source) and a method
  TABLE / LINEAR.
- **Q2 Number of series lines: 219 or 218.** **Decided by Claude under AU (2026-12-18, L18.33 Q2): the export decides** (224 SERIES lines in `lines.yaml`). L18.11 (review 3) says
  "series 219", the source table in L18.18 says "series 218". Review 5
  counted 219 (`grep "kind: series" _tools/maps/lines/*.yaml`).
- **Q3 One order code, filter and hood per version, but the spec's own
  example has two.** **Decided: VT** (order codes as names of kind CODE
  on the version, the filter as a list; L18.5, L18.11, L18.14; VT does
  not add a "built-in" hood choice). L18.5 and the picture give the version one
  `orderCode`, one filter system and a hood as a code (e.g. HN-1). The
  Elmarit-R 35 mm f/2.8 example in L18.5 has version 2 with "E48/Series
  7" and version 3 with two order codes "11231/11251" and a "built-in
  hood". Review 5 proposes several filter systems and order codes per
  version and a "built-in" choice for the hood.
- **Q4 Smallest aperture: lens or version.** **Decided: AN**
  (`largestApertureWide` / `largestApertureTele` on the lens,
  `smallestAperture` and an optional aperture scale on the version;
  L18.5, L18.14). The question was also about the old names of the
  aperture fields. VF lists the version and
  lens facts but not the smallest aperture (MD); the picture had the
  smallest aperture on the lens, next to the two largest apertures at
  the short and long end (today's model columns, e.g. "1 Nikkor
  11–27.5 mm f/3.5–5.6": `aperture_min` 3.5, `aperture_max` 5.6), with
  names that read as opposites. Review 5 proposed clearer names and the
  smallest aperture on the version.
- **Q5 Years on three levels.** **Decided: YL** (L18.5, L18.12). The model (DC), the version (VK, VF)
  and the lens ("years on that mount", VF) each have ranges, with no
  rule which one is the truth or whether lens years are stored or
  derived. The source has no per-lens years (0 of 11,312). Example:
  Elmarit-R 35 mm f/2.8 has versions 1964–74, 1974–79, 1979–96 and cam
  generations 1-cam 1964–68, 2-cam 1968–76, 3-cam 1976–88, R-cam only
  1988–96, ROM from 1996: every lens year would be an intersection.
  Review 5 proposes: lens years stored only when a source gives them,
  otherwise shown as the overlap (computed field, L18.21); model years
  = earliest / latest of its versions unless set.
- **Q6 Line kinds without a target.** **Decided: LK** (not lines; their
  members get the matching lens type where missing; L18.11, L18.18);
  *superseded by LKD* (round 108: the kinds exist only as rule
  filters, nothing is set).
  ML maps the series, system and
  bauart lines; the source also has lines of kind tele 20, enlarger 11,
  special 7, converter 6, wide 1 and macro 1 (review 5).
- **Q7 Year ranges now or with the export.** **Decided: YI** (phase
  A2, L18.18). Decision YR says the 1,691
  ranges come with the export; the export brief (parley topic
  lens-model-update, section Data readiness 2) corrects that they are
  already structured in the source (`year_min` / `year_max`) and could
  be imported without the export (phase A2 instead of B1). YR is not
  changed here.

**New findings of review 6 that need a decision** (L18.19 refers to them
as RFn):

- **RF1 Key collisions on the Unknown mount.** **Decided: UC** (merge,
  L18.5, L18.18), **replaced by UA** in round 86 (the application area
  is part of the lens key, no merge). The unique index
  (model, mount) breaks for models with two lenses that both land on the
  Unknown mount: 2614 "Fernbildlinse f/5" (Cine + Interchangeable),
  5476 "Kynor 1 : 3,5" (Cine + Enlarger), 7438 "Wray Supar 1 : 3,5"
  (Enlarger + Projection; only if projection lenses move too). All three
  are RANGE series models (100–800, 15–100, 51–127). Proposal: merge the
  lenses (−2 or −3), the export splits them again.
- **RF2 Application area: one value per model does not fit.**
  **Decided: AA** (on the lens, L18.4, L18.5). 31 of 34
  Cine models and 30 of 55 Enlarger models also have lenses on other
  mounts (mostly Barrel); 5476 has Barrel + Cine + Enlarger. Single or
  multiple values, on the model (MK) or on the lens?
- **RF3 Lens type ENLARGER (72 models) against application area
  ENLARGER.** **Decided: EK** (ENLARGER stays a lens type, L18.4). ZK keeps ZOOM, but L18.4 does not say which lens type an
  enlarger lens gets. If ENLARGER leaves the lens type list, that is
  another CHECK swap.
- **RF4 Mount "Projection/lantern"** (4 lenses). **Decided: PJ**
  (deleted, lenses to the Unknown mount, L18.6). The question was: keep it (which kind?)
  or delete it and move the lenses to the Unknown mount like EC?
- **RF5 Certainty of lenses moved to the Unknown mount.** **Decided:
  UM** (UNKNOWN, L18.6). The 89
  Enlarger / Cine lenses are CERTAIN today, which reads wrong on the
  Unknown mount. Proposal: UNKNOWN.
- **RF6 Lens → version only, or keep `model_id`?** **Decided: LV** (two
  steps, L18.5, L18.19). Proposal:
  expand-contract: add `version_id`, keep `model_id` for one phase, then
  drop it and rewrite the 13 `model.*` paths to `version.model.*`.
- **RF7 Years with one version per model.** **Decided: YL** (copied in
  phase A3a, L18.5; *superseded by VY*: the version years stay empty in
  A3a). The question was: are the model years copied
  to the version, or do they stay only on the model until the export?
- **RF8 Unknown shutter rows (US).** **Decided: SR** (about 400 rows,
  L18.8; *corrected*: 625 rows in A4a, about 400 only after B4). Every lens on the mount Shutter
  has a shutter by definition, so US means 625 option rows pointing to
  "unknown". Confirm (review 4 had proposed no rows).
- **RF9 Which cameras come in for FG.** **Decided: CM** (with CS:
  cameras get their own later topic; track B11 waits for it; L18.7,
  L18.19). `CameraBuiltInLens` needs
  camera rows; photracs has 503 cameras of 9 producers (Nikon 351, Mamiya
  76, Ernemann 55, …), knowhowAi 30,741 cameras with 9,589 fixed-lens
  entries. Import only fixed-lens cameras, all, or none?
- **RF10 Small.** **Decided: SM** for the kinds for Visoflex, Mamiya C,
  Ricoh GXR and X-Mount (set by the photography Claude in the export's
  mounts file; L18.6, L18.18; *superseded for X-Mount by XM*: it is
  deleted). The rest (is UNKNOWN hidden in the
  pickers like FIXED?) is **Decided: UP** (nothing hidden, round 86;
  L18.7, L18.19).
- **RF11 Export format details** needed before anything is imported: a
  stable version source key (today only models and lenses have
  `source_key`), the application area, the real mount for the 666
  Unknown-mount lenses, camera keys in `fixed_lenses.yaml`, lines with
  kinds SERIES / SYSTEM / GROUP (ML), construction–patent links with
  example number and dates (MP, NM), market prices (MU). **Partly
  decided:** the version key, the lens key and the camera key (KS), the
  application area on the lens (AA, VL), the value lists (VL); keys and
  file order in L18.18. **Decided in rounds 97–99:** the spelling of
  the area in the lens key (XP), the Unknown mount key (XU), the item
  keys (XI), the `system` lines, patent keys and market prices (XF).
  **Still open:** the real mount for the Unknown-mount lenses (export
  content) and the lists for aperture mechanism, focus drive and filter
  system (with the first export sample, VL). The fields of `cameras.yaml` (depended on RF9)
  move to the later cameras topic (CS, CM).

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
    it); applied to both DBs (backups `cyrodracs_db/backups/*_20261218_1504*_pre_V0063.db`).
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
    changed in place); applied to both DBs (backups
    `cyrodracs_db/backups/*_20261218_161924_pre_V0064.db`). As in BG1,
    after the last row is deleted the table stays on screen (empty) until
    the form is evaluated again. Tests: backend
    `LensMountsAndFormatsTest`
    (`aMountChangedAwayFromAdapterSystemShowsItsAdaptersUntilTheyAreGone`:
    Soligor T4 gets an adapter, its kind is changed to THREAD and saved,
    the table shows the row, the row is deleted, the table is hidden),
    UI `MountsAndFormatsTest` (the same on the Soligor T4 form, made and
    undone in the test since the snapshot has no adapters; the kind is
    set back at the end).

