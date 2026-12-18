---
area: configuration-model
status: done
topic: "Camera and lens domain model (companies, producers, mounts, cameras, lenses)"
---

# Domain Entities

## Overview

This specification documents the JPA domain model entities in the `sciens.cyrodracs.camera` package.
All entities use `GenerationType.IDENTITY` for primary keys and reside in the `camera` sub-package.

The lens entities (`PhotoEquipmentCompany`, `CompanyName`,
`CameraLensProducer`, `CameraLensModel`, `CameraLensVersion`, `CameraLens`,
`CameraLensMountGeneration`, the shutter entities
`CameraLensShutterProducer`, `CameraLensShutter`, `CameraLensShutterSize`,
`CameraLensShutterOption`, the sources `Source` and `SourceKeyHistory`
(phase B0, V0039), the used-market prices `CameraLensMarketPrice` (phase
B5, V0040), the image formats `ImageFormat` and the adapters
`CameraLensAdapter` (phase B2, V0045), the model names and relations
`CameraLensModelName` and `CameraLensModelRelation` (phase B7, V0047),
the company relations, brands and builders `CompanyRelation`, `Brand`,
`BrandOwnership` and `CameraLensModelBuilder` (phase B6, V0049), the lens
facts `FilterSystem`, `CameraLensVersionFilterSystem`, `LensHood`,
`FocusDrive`, `CameraLensNote` and `CameraLensPrice` (phase B3, V0051), and the company
reference of `CameraProducer`) are designed in `lenses.md` L3 and were
added in the lens phases L1–L4b (2026-12-14); this page lists them as
they are now.

---

## Entities

### CameraProducer

Represents a camera manufacturer: the camera-making role of a company
(`PhotoEquipmentCompany`, lenses.md L3.4). Name and founding years belong to
the company; the producer's own `name`, `foundationYear` and `shutdownYear`
were dropped in lens phase L3c (migration V0012, 2026-12-14).

| Field    | Type                  | Column     | Description                                         |
|----------|-----------------------|------------|-----------------------------------------------------|
| id       | Long                  | id         | Primary key (auto-generated)                        |
| company  | PhotoEquipmentCompany | company_id | @ManyToOne -- the company with this role (nullable) |
| fromYear | Integer               | from_year  | Start of the role (nullable)                        |
| toYear   | Integer               | to_year    | End of the role; empty: ongoing                     |

**Table:** `CAMERA_PRODUCER`

**Example rows** (with the company's name and years):

| id | company_id | from_year | to_year | company.name | company.founded_year | company.closed_year |
|----|------------|-----------|---------|--------------|----------------------|---------------------|
| 6  | 314        | 1914      | 2008    | Zeiss Ikon   | 1926                 | 2012                |
| 7  | 210        | 1932      | NULL    | Pentax       | 1919                 | NULL                |
| 5  | 87         | 1948      | NULL    | Fujifilm     | 1934                 | NULL                |

---

### CameraLensMount

Represents a lens mount standard. A lens mount is originally designed by a specific producer
but may be adopted by other producers (see `CameraLensMount2CameraProducer`).

| Field    | Type            | Column      | Description                                       |
|----------|-----------------|-------------|---------------------------------------------------|
| id       | Long            | id          | Primary key (auto-generated)                      |
| name     | String          | name        | Mount name (e.g. "M42", "Pentax K")               |
| producer | CameraProducer  | producer_id | @ManyToOne -- the original creator of this mount (a camera-producer role); filled from the export where known (B2, V0045) |
| kind     | CameraLensMountKind | kind    | How the lens attaches (lenses.md L3.5, L18.6); NOT NULL, default `UNKNOWN` since V0045 |
| flangeMm | Double          | flange_mm   | Flange distance in mm, only where known           |
| threadSize | String        | thread_size | Thread of a `THREAD` mount, e.g. "M42×1" (since V0045) |
| defaultFormat | ImageFormat | default_format_id | @ManyToOne, optional (index): the format a lens on this mount usually covers (since V0045) |
| fromYear, toYear | Integer | from_year, to_year | Period of the mount                        |
| note     | String          | note        | Free text, up to 1000 (since V0045)               |
| sourceKey | String         | source_key  | `mount:<id>` for mounts from the lens source (unique) |

**Table:** `CAMERA_LENS_MOUNT`

**Relationships:**
- `producer` -> `CameraProducer` (@ManyToOne): The producer that originally designed this mount.

**Example rows:**

| id | name     | producer_id |
|----|----------|-------------|
| 1  | M42      | 6           |
| 2  | Pentax K | 7           |

**Example:** The CameraLensMount with name "M42" has the CameraProducer whose company is "Zeiss Ikon".

---

### CameraLensMount2CameraProducer

Mapping entity that associates a `CameraLensMount` with additional `CameraProducer`s that
also use (or have used) that mount. This is needed because a lens mount can be adopted by
producers other than its original creator.

For example, the M42 mount was created by ZeissIkon but is also used by Pentax and Praktica.

| Field          | Type             | Column              | Description                                      |
|----------------|------------------|----------------------|--------------------------------------------------|
| id             | Long             | id                   | Primary key (auto-generated)                     |
| cameraLensMount| CameraLensMount  | camera_lens_mount_id | @ManyToOne -- the lens mount                     |
| cameraProducer | CameraProducer   | camera_producer_id   | @ManyToOne -- a producer that uses this mount     |
| comment        | String           | comment              | Optional free-text note about why / when this producer adopted the mount (nullable, ~1000 chars) — see Task D4 |

**Table:** `CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER`

**Relationships:**
- `cameraLensMount` -> `CameraLensMount` (@ManyToOne): The lens mount being adopted.
- `cameraProducer` -> `CameraProducer` (@ManyToOne): The producer that uses this mount.

**Unique constraint:** (`camera_lens_mount_id`, `camera_producer_id`) -- each producer can be
linked to a given mount only once.

**Example rows:**

| id | camera_lens_mount_id | camera_producer_id |
|----|----------------------|--------------------|
| 1  | 1 (M42)              | 2 (Pentax)         |
| 2  | 1 (M42)              | 3 (Praktica)       |
| 3  | 3 (X-Mount)          | 4 (Fuji)           |
| 4  | 1 (M42)              | 4 (Fuji)           |

**Note:** Every producer that uses a mount gets a row here, including the original creator.
This gives a complete picture per producer (see `gridElement.md` Task G2 for the Fuji example).

---

### Camera

Represents a camera model.

| Field                          | Type                         | Column                            | Description                                              |
|--------------------------------|------------------------------|-----------------------------------|----------------------------------------------------------|
| id                             | Long                         | id                                | Primary key (auto-generated)                             |
| name                           | String                       | name                              | Camera model name (e.g. "K1000")                         |
| releaseYear                    | YearMonth                    | release_year                      | Release date (year-month via converter)                  |
| producer                       | CameraProducer               | producer_id                       | @ManyToOne -- the camera's manufacturer                  |
| photoEquipmentMarketSegment    | PhotoEquipmentMarketSegment  | photo_equipment_market_segment    | Market-tier segment (entry / enthusiast / prosumer / pro) |

**Table:** `CAMERA`

**Relationships:**
- `producer` -> `CameraProducer` (@ManyToOne): The manufacturer of this camera.


### PhotoEquipmentCompany

A company, independent of what it makes (lenses.md L3.2). Its roles are
`CameraProducer` (makes cameras) and `CameraLensProducer` (makes lenses);
its names over time are `CompanyName` rows, its relations to other
companies `CompanyRelation` rows. 325 companies from the lens source (lens
phase L2, migration V0009), the company "unknown" (V0036) and 123 companies
of the full knowhowAi export that photracs did not have (V0049, lens model
update B6) and 5 of its corrected v2 (V0054, B6b; 454 in all). The company form shows the note, the name history,
the roles, the relations both ways and the brand ownerships (V0050).

| Field       | Type    | Column       | Description                                          |
|-------------|---------|--------------|------------------------------------------------------|
| id          | Long    | id           | Primary key (auto-generated)                         |
| name        | String  | name         | Short current name for lists ("Nikon", "Leitz")     |
| fullName    | String  | full_name    | Full source name, with the part in brackets          |
| foundedYear | Integer | founded_year | Year founded                                         |
| closedYear  | Integer | closed_year  | Year closed; empty: active or unknown                |
| note        | String  | note         | Up to 4000: the rare relation kinds of the source that are no `CompanyRelation` ("design licence", "training" ...; decisions RK, NH), one per line (43 companies, since V0049) |
| sourceKey   | String  | source_key   | `maker:<id>` (unique); empty for rows not from the source |

**Table:** `PHOTO_EQUIPMENT_COMPANY`

### CompanyRelation

A relation between two companies (lenses.md L18.9; decisions MB, RK; since
V0049, lens model update B6; 313 relations since the export v2, V0054, B6b).
When `directed` is true, `company` acts on `otherCompany` (TAKEOVER buyer →
bought, SPIN_OFF parent → new firm, CONTRACT client → builder, DISTRIBUTION
distributor → maker; decision RDR, L18.33); MERGER and PARTNER have no
direction (`directed` false). The two differ (table CHECK, form rule `companyRelationOtherValid`). Shown
in the tables `relations` (parent `company`) and `relationsTo` (parent
`otherCompany`) of the company form (row form `companyRelationForm`, V0050).

| Field        | Type                  | Column           | Description                                 |
|--------------|-----------------------|------------------|---------------------------------------------|
| id           | Long                  | id               | Primary key (auto-generated)                |
| company      | PhotoEquipmentCompany | company_id       | @ManyToOne, not null (index)                |
| otherCompany | PhotoEquipmentCompany | other_company_id | @ManyToOne, not null (index)                |
| kind         | CompanyRelationKind   | kind             | Not null: TAKEOVER, MERGER, RENAME, CONTRACT, DISTRIBUTION, SPIN_OFF, PARTNER |
| fromYear, toYear | Integer           | from_year, to_year | Years of the relation                     |
| certainty    | Certainty             | certainty        | NOT NULL, default `UNKNOWN`                 |
| note         | String                | note             | Up to 1000                                  |
| directed     | Boolean               | directed         | NOT NULL, default false: `company` acts on `otherCompany` (V0054); checkbox on the form, column Directed in both tables (V0055) |

**Table:** `COMPANY_RELATION`

### Brand

A brand that is a pure label, not a company of its own (lenses.md L18.9;
decisions WM, MB, PB, BR; since V0049: Voigtländer; since V0054, B6b:
also Contax, Kodak, Miranda, Rollei). Trade
brands such as Vivitar stay companies and producers (BR). Brands list
`brands` in the menu group Companies, form `brandForm` with the table
`ownerships` (V0050).

| Field     | Type   | Column     | Description                                   |
|-----------|--------|------------|-----------------------------------------------|
| id        | Long   | id         | Primary key (auto-generated)                  |
| name      | String | name       | Not null                                      |
| note      | String | note       | Up to 1000                                    |
| sourceKey | String | source_key | `brand:<id>` (unique index)                   |

**Table:** `BRAND`

### BrandOwnership

A company that owned a brand or used it under licence for a period
(decision MB; since V0049: Voigtländer OWNER 1756–1972, Rollei OWNER
1972–1999, Cosina LICENCE from 1999). Shown on the brand form and in the
table `brandOwnerships` of the company form (row form `brandOwnershipForm`).

| Field     | Type                  | Column     | Description                       |
|-----------|-----------------------|------------|-----------------------------------|
| id        | Long                  | id         | Primary key (auto-generated)      |
| brand     | Brand                 | brand_id   | @ManyToOne, not null (index)      |
| company   | PhotoEquipmentCompany | company_id | @ManyToOne, not null (index)      |
| kind      | BrandOwnershipKind    | kind       | Not null: OWNER, LICENCE          |
| fromYear, toYear | Integer        | from_year, to_year | Years; empty to: still or unknown |
| certainty | Certainty             | certainty  | NOT NULL, default `UNKNOWN`       |
| note      | String                | note       | Up to 1000                        |

**Table:** `BRAND_OWNERSHIP`

### CompanyName

An official name of a company for a period (lenses.md L3.3), e.g. the
names of Leitz over time.

| Field    | Type                  | Column     | Description                       |
|----------|-----------------------|------------|-----------------------------------|
| id       | Long                  | id         | Primary key (auto-generated)      |
| company  | PhotoEquipmentCompany | company_id | @ManyToOne, not null              |
| name     | String                | name       | The name                          |
| fromYear | Integer               | from_year  | First year of the name            |
| toYear   | Integer               | to_year    | Last year; empty: still valid     |

**Table:** `COMPANY_NAME`

### CameraLensProducer

The role "makes lenses" of a company, with its period (lenses.md L3.4).

| Field    | Type                  | Column     | Description                  |
|----------|-----------------------|------------|------------------------------|
| id       | Long                  | id         | Primary key (auto-generated) |
| company  | PhotoEquipmentCompany | company_id | @ManyToOne, not null         |
| fromYear | Integer               | from_year  | Start of the role            |
| toYear   | Integer               | to_year    | End; empty: ongoing          |

**Table:** `CAMERA_LENS_PRODUCER`

### CameraLensModel

A lens design of a lens producer, independent of the mount (lenses.md
L3.6). 7,789 models from the source, plus 210 new ones of the full knowhowAi
export (V0042, lens model update B1; 7,999 in all). Focal kind, focal and apertures
are on the lens (`CameraLens` below); the model's fields and its focal /
aperture text columns were dropped in V0034 (lenses.md L18.19 A3c-1,
decision FT). Element / group counts and the design text are on the model's
construction (`CameraLensModelConstruction` below); the model's
`element_count`, `group_count` and `elements_groups` were dropped in V0058
(lens model update B8, decision NH).

| Field          | Type               | Column          | Description                                   |
|----------------|--------------------|-----------------|-----------------------------------------------|
| id             | Long               | id              | Primary key (auto-generated)                  |
| producer       | CameraLensProducer | producer_id     | @ManyToOne (index)                            |
| name           | String             | name            | Model name as in the source                   |
| kind           | CameraLensKind     | kind            | Kind of lens                                  |
| format         | ImageFormat        | format_id       | @ManyToOne, optional (index): the format the lens covers; empty = the mount's default (since V0045) |
| imageCircleMm  | Double             | image_circle_mm | Image circle in mm, only where known (since V0045) |
| soldUnder      | Brand              | sold_under_id   | @ManyToOne, optional (index): the pure brand the model is sold under (decisions WM, PB; since V0049, none set yet) |
| milestone      | Boolean            | milestone       | A milestone in the source (662 since V0047)   |
| milestoneReason | String            | milestone_reason | Why it is a milestone, up to 1000 (611 models; since V0047, lens model update B7) |
| summary        | String             | summary         | One English line without the facts kept as fields (all 7,999 models; since V0047, decisions DS, DS2) |
| description    | String             | description     | The English page intro, up to 4000 (2,701 models; since V0047) |
| note           | String             | note            | Free note up to 1000: the old focal / aperture text (V0018) and the English rest of the source notes (V0047, decision LN; refuted construction links since V0056; 1,545 models) |
| fromEarliest, fromLatest | Integer  | from_earliest, from_latest | Year of first appearance as a range; an exact year is earliest = latest (since V0027, lenses.md L18.12; they replaced `year`, `yearTo` and `doubtful`, dropped in V0029) |
| fromCirca      | Boolean            | from_circa      | The from years are approximate; NOT NULL, default false |
| toEarliest, toLatest | Integer      | to_earliest, to_latest | End year as a range |
| toOngoing      | Boolean            | to_ongoing      | Still made or sold (to years empty); NOT NULL, default false |
| datingCertainty | Certainty         | dating_certainty | How sure the dating is; NOT NULL, default `UNKNOWN` |
| datingReason   | String             | dating_reason   | Why these years (free text, up to 255) |
| sourceKey      | String             | source_key      | Source key (unique)                           |

**Table:** `CAMERA_LENS_MODEL`

### CameraLensModelName

A further name of a lens model: its name list (lenses.md L18.11, decision
ND; since V0047, lens model update B7: 579 names of 460 models). The
model's own `name` is the one the app shows. Shown in the table `names` of
the model form (row form `lensModelNameForm`, V0048).

| Field          | Type            | Column          | Description                                 |
|----------------|-----------------|-----------------|---------------------------------------------|
| id             | Long            | id              | Primary key (auto-generated)                |
| model          | CameraLensModel | model_id        | @ManyToOne, not null (index)                |
| name           | String          | name            | Not null, as written in the source          |
| kind           | CameraLensModelNameKind | kind    | Not null: ENGRAVED, CATALOGUE, REGIONAL, CODE, FORMER |
| fromYear, toYear | Integer       | from_year, to_year | Years of the name                        |
| note           | String          | note            | Up to 1000; e.g. "from c. 1976" when the source gives a range or circa |
| version        | CameraLensVersion | version_id    | @ManyToOne, optional: the version of an order code (kind CODE, decision VT; since V0051, 568 codes). Saved with a version, the name takes the version's model and, without a kind, CODE. Shown in the table `orderCodes` of the version form (row form `lensVersionOrderCodeForm`, V0052) |

**Table:** `CAMERA_LENS_MODEL_NAME`

### CameraLensModelRelation

A relation of a lens model to another model or only to a company (lenses.md
L18.11; decisions SG, WM, MV; since V0047: 419 relations). "From" is the
copy, licensee, rebadge or successor, "to" the original model, or only its
company when the source names no model; one of the two is required (table
CHECK, form rule `modelRelationTargetValid`). Shown in the table
`relations` of the model form (row form `lensModelRelationForm`, V0048).

| Field          | Type            | Column          | Description                                 |
|----------------|-----------------|-----------------|---------------------------------------------|
| id             | Long            | id              | Primary key (auto-generated)                |
| fromModel      | CameraLensModel | from_model_id   | @ManyToOne, not null (index)                |
| kind           | CameraLensModelRelationKind | kind | Not null: LICENSED, UNLICENSED_COPY, BRAND_ONLY, TAKEN_OVER, UNCLEAR, SUCCESSOR |
| toModel        | CameraLensModel | to_model_id     | @ManyToOne, optional (index)                |
| toCompany      | PhotoEquipmentCompany | to_company_id | @ManyToOne, optional (index); only when no model is known |
| certainty      | Certainty       | certainty       | NOT NULL, default `UNKNOWN`                 |
| note           | String          | note            | Up to 1000                                  |

**Table:** `CAMERA_LENS_MODEL_RELATION`

### CameraLensLine

A product line of one lens producer (lenses.md L18.11, decisions LM, ML;
382 since V0061: 224 `SERIES`, 130 `GROUP`, 28 `SYSTEM`). A `GROUP` line is
the parent of other lines of the same producer. List Lens Lines in the menu
group Lenses, form `lensLineForm` (V0062).

| Field     | Type               | Column      | Description |
|-----------|--------------------|-------------|-------------|
| id        | Long               | id          | Primary key |
| name      | String             | name        | NOT NULL |
| producer  | CameraLensProducer | producer_id | @ManyToOne (NOT NULL, index) |
| kind      | CameraLensLineKind | kind        | `SERIES`, `SYSTEM` or `GROUP` (NOT NULL) |
| parent    | CameraLensLine     | parent_id   | @ManyToOne (index): the GROUP line |
| fromYear  | Integer            | from_year   | |
| toYear    | Integer            | to_year     | |
| note      | String             | note        | Up to 1000 |
| sourceKey | String             | source_key  | `line:<maker>:<slug>` (unique) |

**Table:** `CAMERA_LENS_LINE`

### CameraLensLineMember

A model in a line (3,154 since V0061, 2,517 models): `line` and `model`
(@ManyToOne, NOT NULL; the pair is unique, index on the model). Tables
`members` of the line form and `lines` of the model form.

**Table:** `CAMERA_LENS_LINE_MEMBER`

### CameraLensModelBuilder

Who really built a lens model when it is not its producer (lenses.md L18.9;
decisions PB, WM; since V0049: 321 builders of 318 models, 113 of them
Cosina for Voigtländer). A company, or only a text when the source names
no company of photracs; one of the two is required (table CHECK, form rule
`modelBuilderCompanyOrTextValid`). Shown in the table `builders` of the
model form (row form `lensModelBuilderForm`, V0050).

| Field     | Type                  | Column     | Description                                 |
|-----------|-----------------------|------------|---------------------------------------------|
| id        | Long                  | id         | Primary key (auto-generated)                |
| model     | CameraLensModel       | model_id   | @ManyToOne, not null (index)                |
| company   | PhotoEquipmentCompany | company_id | @ManyToOne, optional (index)                |
| text      | String                | text       | The builder as the source writes it, when no company or more than its name ("Tamron (OEM)") |
| fromYear, toYear | Integer        | from_year, to_year | Years                               |
| certainty | Certainty             | certainty  | NOT NULL, default `UNKNOWN`                 |
| note      | String                | note       | Up to 1000                                  |

**Table:** `CAMERA_LENS_MODEL_BUILDER`

### CameraLensVersion

One version of a lens model, between model and lens (lenses.md L18.5,
since V0030). Each model has its version `<model key>/v1`; since V0051
(lens model update B3) the export's versions: 9,252 in all, 910 models
with more than one, with name, dating and the version facts (lenses.md
L18.14). The model dating stays the one to edit. The label shown to the user is
computed (model name, plus " · " and the name when it is not empty).

| Field          | Type            | Column          | Description                                    |
|----------------|-----------------|-----------------|------------------------------------------------|
| id             | Long            | id              | Primary key (auto-generated)                   |
| model          | CameraLensModel | model_id        | @ManyToOne, not null (index)                   |
| name           | String          | name            | Optional, English, e.g. "II"                   |
| note           | String          | note            | Plain text, e.g. a built-in hood (up to 1000)  |
| fromEarliest … datingReason | | from_earliest … dating_reason | The eight dating fields as on `CameraLensModel` (same NOT NULL and defaults) |
| weightG, diameterMm, lengthMm | Double | weight_g, diameter_mm, length_mm | Size and weight (since V0051, decision VF) |
| minFocusM      | Double          | min_focus_m     | Closest focus in m                             |
| maxMagnification | Double        | max_magnification | As a ratio, e.g. 0.17                        |
| apertureBlades | Integer         | aperture_blades | Number of blades                               |
| roundedBlades  | Boolean         | rounded_blades  | Empty = not known                              |
| smallestAperture | Double        | smallest_aperture | e.g. 22 for f/22 (AN)                        |
| apertureScale  | ApertureScale   | aperture_scale  | Optional: F_NUMBER, RELATIVE_EXPOSURE (AN; CHECK) |
| hood           | LensHood        | hood_id         | @ManyToOne, optional                           |
| sourceKey      | String          | source_key      | `<model key>/v<n>` (unique)                    |

**Table:** `CAMERA_LENS_VERSION`. Its lists: filter systems
(`CameraLensVersionFilterSystem`), order codes (`CameraLensModelName` of
kind CODE with the version), prices when new (`CameraLensPrice`); shown on
the version form (V0052).

### FilterSystem

A filter system: kind and size (lenses.md L18.14, decisions VT, RL; since
V0051: 81 rows, the values the export uses). Edited in the list "Filter
Systems" (menu group Master data, form `filterSystemForm`, V0052).

| Field | Type             | Column | Description                                    |
|-------|------------------|--------|------------------------------------------------|
| id    | Long             | id     | Primary key (auto-generated)                   |
| kind  | FilterSystemKind | kind   | Not null: SCREW_IN, DROP_IN, REAR, SLIP_ON, FRONT, SERIES, BUILT_IN (CHECK) |
| size  | Double           | size   | mm; for SERIES the Series number; empty when not given |
| name  | String           | name   | Not null, unique caption, e.g. "Screw-in 52 mm", "Series 7" |

**Table:** `FILTER_SYSTEM`

### CameraLensVersionFilterSystem

A filter system of a version (decision VT: the filter is a list on the
version; since V0051: 4,170 rows). Named join entity. Shown in the table
`filters` of the version form (row form `lensVersionFilterForm`).

| Field        | Type              | Column           | Description                  |
|--------------|-------------------|------------------|------------------------------|
| id           | Long              | id               | Primary key (auto-generated) |
| version      | CameraLensVersion | version_id       | @ManyToOne, not null         |
| filterSystem | FilterSystem      | filter_system_id | @ManyToOne, not null (index) |

Unique on version + filter system (`uk_camera_lens_version_filter_system`).

**Table:** `CAMERA_LENS_VERSION_FILTER_SYSTEM`

### LensHood

A lens hood by its code (lenses.md L18.14; since V0051: 1,125 codes on
1,719 versions). A built-in hood is text in the version note. Edited in the
list "Lens Hoods" (menu group Master data, form `lensHoodForm`).

| Field | Type   | Column | Description                         |
|-------|--------|--------|-------------------------------------|
| id    | Long   | id     | Primary key (auto-generated)        |
| code  | String | code   | Not null, unique, e.g. "HN-1"       |
| note  | String | note   | Up to 1000                          |

**Table:** `LENS_HOOD`

### FocusDrive

How a lens focuses (lenses.md L18.14, decision RL; since V0051: 8 rows,
e.g. "Stepping motor"). Edited in the list "Focus Drives" (menu group
Master data, form `focusDriveForm`).

| Field | Type   | Column | Description                         |
|-------|--------|--------|-------------------------------------|
| id    | Long   | id     | Primary key (auto-generated)        |
| name  | String | name   | Not null, unique                    |
| note  | String | note   | Up to 1000                          |

**Table:** `FOCUS_DRIVE`

### CameraLensPrice

A price when new of a version (lenses.md L18.16, decisions LF, VF; since
V0051: 62 prices). Shown in the table `pricesNew` of the version form (row
form `lensPriceForm`, year rule `lensPriceYearValid`).

| Field    | Type              | Column    | Description                          |
|----------|-------------------|-----------|--------------------------------------|
| id       | Long              | id        | Primary key (auto-generated)         |
| version  | CameraLensVersion | version_id | @ManyToOne, not null (index)        |
| amount   | Double            | amount    | Not null                             |
| currency | String            | currency  | Not null, ISO 4217, e.g. JPY         |
| year     | Integer           | year      | Year of the price                    |
| market   | String            | market    | Country or market, e.g. Japan        |
| note     | String            | note      | Up to 1000                           |
| source   | Source            | source_id | @ManyToOne, optional                 |

**Table:** `CAMERA_LENS_PRICE`

### CameraLensMountGeneration

A coupling generation of a mount, e.g. Nikon F Pre-AI, AI, AI-S
(lenses.md L18.6, since V0030). Every mount has one generation "unknown";
Leica R and Nikon F also have their real lists from the export (V0045).

| Field          | Type            | Column          | Description                                    |
|----------------|-----------------|-----------------|------------------------------------------------|
| id             | Long            | id              | Primary key (auto-generated)                   |
| mount          | CameraLensMount | mount_id        | @ManyToOne, not null (index)                   |
| name           | String          | name            | e.g. "AI-S", "unknown"                         |
| fromYear, toYear | Integer       | from_year, to_year | Period of the generation                    |
| note           | String          | note            | Free text, up to 1000 (since V0045)            |
| sourceKey      | String          | source_key      | `<mount id>#<slug>`, e.g. `nikon-f#unknown` (unique) |

**Table:** `CAMERA_LENS_MOUNT_GENERATION`

### ImageFormat

An image format, e.g. 35 mm full frame 24 × 36 (lenses.md L18.4, decision
OD; since V0045, phase B2): the master table for a mount's default format
and a model's format. 34 rows from the export's `image_formats.yaml`.
Edited in the list "Image Formats" (menu group Mounts and shutters, form
`imageFormatForm`, V0046).

| Field          | Type    | Column     | Description                                   |
|----------------|---------|------------|-----------------------------------------------|
| id             | Long    | id         | Primary key (auto-generated)                  |
| name           | String  | name       | Not null, e.g. "APS-C (about 23.6×15.6)"      |
| widthMm, heightMm | Double | width_mm, height_mm | Size in mm                         |
| note           | String  | note       | Up to 1000                                    |
| sourceKey      | String  | source_key | `format:<slug>`, e.g. `format:24x36` (unique) |

**Table:** `IMAGE_FORMAT`

### CameraLensAdapter

Which camera mount an adapter system fits, with years (lenses.md L18.6,
decision LM; since V0045). A lens keeps its mount = the adapter system
(e.g. T2). No source has adapter data; rows are entered in the table
`adapters` of the mount form, shown for a mount of kind `ADAPTER_SYSTEM`
(row form `lensAdapterForm`, V0046).

| Field          | Type            | Column          | Description                                 |
|----------------|-----------------|-----------------|---------------------------------------------|
| id             | Long            | id              | Primary key (auto-generated)                |
| system         | CameraLensMount | system_id       | @ManyToOne, not null: the adapter system    |
| cameraMount    | CameraLensMount | camera_mount_id | @ManyToOne, not null (index)                |
| fromYear, toYear | Integer       | from_year, to_year | Period                                   |
| note           | String          | note            | Up to 1000                                  |

Unique on system + camera mount (`uk_camera_lens_adapter`).

**Table:** `CAMERA_LENS_ADAPTER`

### CameraLens

A lens model for one mount: what a buyer gets (lenses.md L3.7). 14,049
lenses since V0051 (lens model update B3; 11,296 since V0024); every
stored lens has a mount, 801 of them the "Unknown mount" (mount 53, kind
`UNKNOWN`).

| Field          | Type            | Column          | Description                                    |
|----------------|-----------------|-----------------|------------------------------------------------|
| id             | Long            | id              | Primary key (auto-generated)                   |
| mount          | CameraLensMount | mount_id        | @ManyToOne (index); "Unknown mount" when not known |
| version        | CameraLensVersion | version_id    | @ManyToOne, not null (index; required since V0031, A3a-2); the lens reaches its model only through it (`version.model`): its own `model_id` was dropped in V0035 (A3c-2, decision LV) |
| generation     | CameraLensMountGeneration | generation_id | @ManyToOne, not null (index), a generation of `mount`; "unknown" when not known (required since V0031) |
| nameAddition   | String          | name_addition   | Optional addition to the computed name         |
| fromEarliest, fromLatest, fromCirca, toEarliest, toLatest, toOngoing, datingCertainty, datingReason | Integer / Boolean / Certainty / String | from_earliest … dating_reason | Dating of the lens on this mount, the eight fields of decision MDT as on the model and the version (lenses.md L18.12): circa and ongoing NOT NULL default false, `datingCertainty` NOT NULL default `UNKNOWN`. Since V0043 (lens model update B1), replacing the always empty `from_year` / `to_year`; empty until the export's lens rows (B3) |
| mountCertainty | Certainty       | mount_certainty | How sure the sources are about the lens on this mount; NOT NULL, default `UNKNOWN` (the 666 lenses on the Unknown mount) |
| applicationArea | ApplicationArea | application_area | What the lens is used for; NOT NULL, default `CAMERA` |
| apertureMechanism | ApertureMechanism | aperture_mechanism | NOT NULL, default `UNKNOWN` (CHECK; since V0051, decision RL) |
| focusDrive     | FocusDrive      | focus_drive_id  | @ManyToOne, optional (since V0051)             |
| stabilised     | Boolean         | stabilised      | Empty = not known                              |
| oftenSoldAsKit | Boolean         | often_sold_as_kit | NOT NULL, default false                      |
| focalKind      | FocalKind       | focal_kind      | UNIFOCAL, VARIOFOCAL, RANGE, UNKNOWN (V0032, copied from the model) |
| focalMin       | Double          | focal_min       | Focal length, or the first one (mm); part of the lens key |
| focalMax       | Double          | focal_max       | Last focal length: only for VARIOFOCAL and RANGE |
| largestApertureWide | Double     | largest_aperture_wide | Largest aperture at the short end, or the only one (copied from the model's `aperture_min`, dropped in V0034) |
| largestApertureTele | Double     | largest_aperture_tele | Largest aperture at the long end: only for VARIOFOCAL and RANGE (copied from the model's `aperture_max`, dropped in V0034) |
| sourceKey      | String          | source_key      | `<version key>@<generation key>[~<focal>][+<area>]` since V0051, e.g. `lens:elmarit-r-35mm-f2-8-1964/v1@leica-r#1-cam` (old keys in `source_key_history`; 15 lenses keep their old key `lens:<lens id>@<mount id>`) (unique) |

**Table:** `CAMERA_LENS`, lens key unique (`version_id`, `mount_id`,
`generation_id`, `focal_key`, `application_area`) (`uk_camera_lens_key`,
V0032, lenses.md L18.19 A3b-1). `focal_key` is a VIRTUAL generated column
`ifnull(focal_min,-1)`, not mapped in Java, so an empty focal counts as one
value (decision FK2); the entity's `@UniqueConstraint` names `focal_min`, so
a form save checks the key only when the focal is filled. Deleting a
mount that lenses use is refused (`ReferenceGuard`), e.g. "Barrel" with
1,156 lenses. A lens's dated notes are `CameraLensNote` rows.

### CameraLensConstructionType

A construction type (Bauart, lenses.md L18.10 CT) in a tree: e.g. Tessar
under Triplet derivatives. 53 since V0056 (lens model update B8; 47 with a
parent).

| Field     | Type                       | Column      | Description |
|-----------|----------------------------|-------------|-------------|
| id        | Long                       | id          | Primary key |
| name      | String                     | name        | Type name (NOT NULL) |
| parent    | CameraLensConstructionType | parent_id   | @ManyToOne, optional (index): the broader type |
| fromYear  | Integer                    | from_year   | Year the type appeared |
| note      | String                     | note        | Up to 4000 |
| sourceKey | String                     | source_key  | Source key (unique) |

**Table:** `CAMERA_LENS_CONSTRUCTION_TYPE`

### CameraLensConstruction

An optical construction: a computed design (a patent example, a catalogue
design) with its element and group counts (lenses.md L18.10, decisions CT,
NH, EG). Several models can share one. 5,421 since V0056: 1,347 designs,
3,929 bare ones the export made from catalogue counts, 145 bare ones for
photracs models (`construction:bare:<id>`).

| Field         | Type                       | Column         | Description |
|---------------|----------------------------|----------------|-------------|
| id            | Long                       | id             | Primary key |
| name          | String                     | name           | Name; imported: the design id (decision CN) |
| elementCount  | Integer                    | element_count  | Number of elements |
| groupCount    | Integer                    | group_count    | Number of groups |
| type          | CameraLensConstructionType | type_id        | @ManyToOne, optional (index) |
| typeCertainty | Certainty                  | type_certainty | How sure the type is; NOT NULL, default `UNKNOWN` |
| designer      | String                     | designer       | Person text (decision DSG) |
| note          | String                     | note           | Up to 4000; old photracs design texts (decision DTX) |
| sourceKey     | String                     | source_key     | Source key (unique) |

**Table:** `CAMERA_LENS_CONSTRUCTION`

### CameraLensFeature

A feature of a construction (decision VL; 8 seeded in V0056: SYMMETRIC,
AIR_SPACED, CEMENTED, CONVERTIBLE_SET, SOFT_FOCUS, ASPHERICAL, ED,
INTERNAL_FOCUSING). Fields `id`, `code` (unique), `name`, `note`.

**Table:** `CAMERA_LENS_FEATURE`

### CameraLensConstructionFeature

Link construction – feature (737 since V0056). Fields `id`, `construction`
(@ManyToOne), `feature` (@ManyToOne); the pair is unique.

**Table:** `CAMERA_LENS_CONSTRUCTION_FEATURE`

### Patent

A patent (lenses.md L18.10; 1,244 since V0056, double-written numbers merged,
XF P5).

| Field       | Type      | Column       | Description |
|-------------|-----------|--------------|-------------|
| id          | Long      | id           | Primary key |
| country     | String    | country      | Country code, e.g. "US" |
| number      | String    | number       | Number without country and kind code |
| kindCode    | String    | kind_code    | e.g. "A", "B1" (261) |
| rawNumber   | String    | raw_number   | The number as written in the source |
| assignee    | String    | assignee     | Applicants, joined with "; " |
| inventor    | String    | inventor     | Inventors, joined with "; " |
| filedDate   | String    | filed_date   | Filing date |
| grantedDate | String    | granted_date | Grant date |
| link        | String    | link         | Web link |
| note        | String    | note         | Up to 4000 |
| sourceKey   | String    | source_key   | Source key (unique) |

**Table:** `PATENT`

### CameraLensConstructionPatent

Link construction – patent (1,276 since V0056). Fields `id`,
`construction`, `patent` (both @ManyToOne, index), `exampleNumber`
(String: the example of the patent the construction is; 289).

**Table:** `CAMERA_LENS_CONSTRUCTION_PATENT`

### CameraLensModelConstruction

Link model – construction (5,633 since V0056): the model's own design
(`OWN_DESIGN`, 5,424) or a model named as an example of a construction type
(`TYPE_EXAMPLE`, 209). The model form shows the construction's counts
read-only through it (NH).

| Field        | Type                            | Column          | Description |
|--------------|---------------------------------|-----------------|-------------|
| id           | Long                            | id              | Primary key |
| model        | CameraLensModel                 | model_id        | @ManyToOne |
| construction | CameraLensConstruction          | construction_id | @ManyToOne (index); the pair is unique |
| kind         | CameraLensModelConstructionKind | kind            | `OWN_DESIGN` or `TYPE_EXAMPLE` (NOT NULL) |
| certainty    | Certainty                       | certainty       | NOT NULL, default `UNKNOWN` |
| note         | String                          | note            | Up to 4000; differing old model counts (decision NHD) |

**Table:** `CAMERA_LENS_MODEL_CONSTRUCTION`

### CameraLensSurface

One surface of a construction's lens setup, front to back (lenses.md
L18.10, decision LS; 28,733 since V0059, copied 1:1 from the knowhowAi
patents DB for the 1,347 design constructions). Shown in the table
`surfaces` of the construction form (row form `constructionSurfaceForm`,
V0060).

| Field        | Type                   | Column          | Description |
|--------------|------------------------|-----------------|-------------|
| id           | Long                   | id              | Primary key |
| construction | CameraLensConstruction | construction_id | @ManyToOne (NOT NULL); unique with surfaceIndex |
| surfaceIndex | Integer                | surface_index   | 1 = front (NOT NULL) |
| radius       | Double                 | radius          | Empty = plane or the stop |
| thickness    | Double                 | thickness       | Distance to the next surface |
| nd, vd       | Double                 | nd, vd          | Glass behind the surface; empty = air |
| semiDiameter | Double                 | semi_diameter   | |
| stop, mirror | Boolean                | stop, mirror    | NOT NULL, default false |
| conic        | Double                 | conic           | Conic constant; empty = spherical |
| extra        | String                 | extra           | The source's further values as JSON (glass name, diffractive surface) |

**Table:** `CAMERA_LENS_SURFACE`

### CameraLensAsphericCoefficient

An aspheric coefficient of a surface (9,391 since V0059): `surface`
(@ManyToOne, NOT NULL), `power` (Integer, 4 for A4 …, NOT NULL; unique with
the surface), `coefficient` (Double, NOT NULL). Table `asphericCoefficients`
of the surface form.

**Table:** `CAMERA_LENS_ASPHERIC_COEFFICIENT`

### CameraLensZoomPosition

A zoom position of a construction (2,356 since V0059): `construction`
(@ManyToOne, NOT NULL), `position` (Integer, 1 = first in the patent, NOT
NULL; unique with the construction), `focal`, `backFocus`, `fNumber`
(Double). Table `zoomPositions` of the construction form.

**Table:** `CAMERA_LENS_ZOOM_POSITION`

### CameraLensZoomGap

A variable gap of a zoom position (9,430 since V0059): `zoomPosition`
(@ManyToOne, NOT NULL), `surfaceIndex` (Integer: the gap after that
surface, NOT NULL; unique with the position), `distance` (Double, NOT
NULL). Table `gaps` of the zoom position form.

**Table:** `CAMERA_LENS_ZOOM_GAP`

### CameraLensNote

A dated small change of a lens: coating, finish or edition (lenses.md
L18.5, decision VA; since V0051: 1,214 notes). Shown in the table `notes`
of the lens form (row form `lensNoteForm`, V0052).

| Field    | Type               | Column    | Description                          |
|----------|--------------------|-----------|--------------------------------------|
| id       | Long               | id        | Primary key (auto-generated)         |
| lens     | CameraLens         | lens_id   | @ManyToOne, not null (index)         |
| kind     | CameraLensNoteKind | kind      | Not null: COATING, FINISH, EDITION (CHECK) |
| fromYear, toYear | Integer    | from_year, to_year | Years                       |
| text     | String             | text      | Not null, up to 1000                 |

**Table:** `CAMERA_LENS_NOTE`

### CameraLensShutterProducer

The role "makes shutters" of a company, with its period, like
`CameraLensProducer` (lenses.md L18.8, since V0036, decisions SH, WM).
One row today: the company "unknown" (`maker:unknown`, decision USP).

| Field    | Type                  | Column     | Description                  |
|----------|-----------------------|------------|------------------------------|
| id       | Long                  | id         | Primary key (auto-generated) |
| company  | PhotoEquipmentCompany | company_id | @ManyToOne, not null (index) |
| fromYear | Integer               | from_year  | Start of the role            |
| toYear   | Integer               | to_year    | End; empty: ongoing          |

**Table:** `CAMERA_LENS_SHUTTER_PRODUCER`

### CameraLensShutter

A leaf shutter type, e.g. Compur or Copal (lenses.md L18.8, since V0036).
It always belongs to a shutter producer. One row today: the shared shutter
"unknown" (`shutter:unknown`, decision US) of the company "unknown".

| Field    | Type                      | Column      | Description                  |
|----------|---------------------------|-------------|------------------------------|
| id       | Long                      | id          | Primary key (auto-generated) |
| producer | CameraLensShutterProducer | producer_id | @ManyToOne, not null (index) |
| name     | String                    | name        | e.g. "Copal", "unknown"      |
| fromYear, toYear | Integer           | from_year, to_year | Period of the shutter  |
| sourceKey | String                   | source_key  | `shutter:<slug>` (unique)    |

**Table:** `CAMERA_LENS_SHUTTER`

### CameraLensShutterSize

One size of a shutter, with its cell thread (lenses.md L18.8, since
V0036). One row today: the size "unknown" of the shutter "unknown"
(`shutter:unknown:unknown`).

| Field      | Type              | Column      | Description                    |
|------------|-------------------|-------------|--------------------------------|
| id         | Long              | id          | Primary key (auto-generated)   |
| shutter    | CameraLensShutter | shutter_id  | @ManyToOne, not null (index)   |
| size       | String            | size        | e.g. "0", "3", "unknown"       |
| cellThread | String            | cell_thread | Thread of the lens cells       |
| sourceKey  | String            | source_key  | `shutter:<slug>:<size>` (unique) |

**Table:** `CAMERA_LENS_SHUTTER_SIZE`

### CameraLensShutterOption

A shutter size a lens on the mount Shutter was sold in (lenses.md L18.8,
since V0036, decisions SH, SR). A lens whose shutter is not known has one
option to the size "unknown"; no option means no shutter information. 625
rows today, one per lens on the mount Shutter, all to the size "unknown"
with certainty `UNKNOWN` and empty years.

| Field     | Type                  | Column    | Description                  |
|-----------|-----------------------|-----------|------------------------------|
| id        | Long                  | id        | Primary key (auto-generated) |
| lens      | CameraLens            | lens_id   | @ManyToOne, not null (index) |
| size      | CameraLensShutterSize | size_id   | @ManyToOne, not null (index) |
| fromYear, toYear | Integer        | from_year, to_year | Period of this option |
| certainty | Certainty             | certainty | How sure the sources are; NOT NULL, default `UNKNOWN` |

**Table:** `CAMERA_LENS_SHUTTER_OPTION`

### Source

A source of facts: a book, a catalogue, a web page (lenses.md L18.13,
decisions ND, SK; since V0039, phase B0, without claims). One `Source` per
URL with the key `url:<URL>`; other sources `source:<id>`. Filled by the
export importer (`cyrodracs/tools/importer`): since V0040 (phase B5) the
3,874 thelensdb pages of the market prices (3,765 of V0040, 109 of V0044), kind `DATABASE`. Edited in the
list "Sources" (menu group Sources, form `sourceForm`, V0041).

| Field     | Type       | Column     | Description                  |
|-----------|------------|------------|------------------------------|
| id        | Long       | id         | Primary key (auto-generated) |
| title, author | String | title, author | varchar(1000)             |
| link      | String     | link       | URL, varchar(1000)           |
| kind      | SourceKind | kind       | Optional; CHECK on the list  |
| sourceKey | String     | source_key | `url:<URL>` / `source:<id>` (unique) |

**Table:** `SOURCE`

### CameraLensMarketPrice

A used-market price range of a lens model (lenses.md L18.16, decisions MD,
MU; since V0040, phase B5). 3,875 rows from knowhowAi's thelensdb prices (V0040, and V0044 for the new models of B1),
one per model, each with the `Source` of its thelensdb page; 272 with a
version text (entries marked `variant`). Shown in the table `marketPrices`
on the model form (row form `lensMarketPriceForm`, V0041).

| Field       | Type            | Column       | Description                  |
|-------------|-----------------|--------------|------------------------------|
| id          | Long            | id           | Primary key (auto-generated) |
| model       | CameraLensModel | model_id     | @ManyToOne, not null (index) |
| low, high   | Integer         | low, high    | Not null; whole units of the currency |
| currency    | String          | currency     | Not null; ISO code, e.g. `USD` |
| priceDate   | String          | price_date   | ISO date `YYYY-MM-DD` as text (the spec's "date") |
| versionText | String          | version_text | Optional, varchar(1000): the price is for this version only |
| source      | Source          | source_id    | @ManyToOne, optional (index) |

**Table:** `CAMERA_LENS_MARKET_PRICE`

### SourceKeyHistory

One source key an import changed or retired (lenses.md L18.32, decision
RP; since V0039). The lens, version or model keeps its id and only its
current key; a later import looks the old knowhowAi key up here. No
foreign key: `recordType` names the table.

| Field      | Type                | Column      | Description                          |
|------------|---------------------|-------------|--------------------------------------|
| id         | Long                | id          | Primary key (auto-generated)         |
| recordType | SourceKeyRecordType | record_type | `LENS`, `VERSION`, `MODEL`; not null |
| recordId   | Long                | record_id   | Id of that row; not null (index with record_type) |
| oldKey     | String              | old_key     | Not null (index)                     |
| newKey     | String              | new_key     | Empty when the key was retired (MV)  |
| phase      | String              | phase       | Import phase, e.g. `B3`; not null    |
| changedAt  | String              | changed_at  | UTC time                             |

**Table:** `SOURCE_KEY_HISTORY`

---

## Enumerations

### PhotoEquipmentMarketSegment

Market-tier segmentation for photo equipment. The four-tier breakdown
matches the canonical photography-press taxonomy (entry → enthusiast →
prosumer → professional) and has no internal overlap.

This is **one shared enum across photo-equipment types** that have a
real market-tier story — cameras (initial consumer; this spec) and
later tripods, lenses, flashes (any product line that's segmented by
target user). Equipment types whose nature is *standards / parts /
formats* — `CameraLensMount` is the obvious example, since a mount is
a coupling standard, not a tier — do **not** get a segment field.
That distinction is intentional: only attach
`PhotoEquipmentMarketSegment` where the four constants meaningfully
classify the entity.

Field-naming convention follows the project's "members reflect their
type" rule, and because the enum is shared the field name is the
same on every consuming entity:
`Camera.photoEquipmentMarketSegment`,
`Tripod.photoEquipmentMarketSegment`, and so on.

| Constant       | Description                                                                  |
|----------------|------------------------------------------------------------------------------|
| `ENTRY_LEVEL`  | Beginner / kit-lens consumer bodies (e.g. Canon Rebel, Nikon D3xxx).         |
| `ENTHUSIAST`   | Serious-amateur bodies (e.g. Nikon D7xxx, Fuji X-T30).                       |
| `PROSUMER`     | High-end semi-pro bodies (e.g. Canon 5D, Nikon D850, Fuji X-T5).             |
| `PROFESSIONAL` | Flagship working bodies (e.g. Canon 1D-X, Nikon D6, Sony a1, Fuji X-H2S).    |

**Java location:** `sciens.cyrodracs.camera.PhotoEquipmentMarketSegment`
(same package as the only current consumer, `Camera`). When a second
consumer arrives outside the camera package — a `Tripod` entity, for
instance — relocate to a shared `sciens.cyrodracs.photoequipment`
package so both consumers reference one canonical location.

**Used by:**
- `Camera.photoEquipmentMarketSegment` (this spec, Task D3).
- Surfaced as a column on the `cameras` ENTITY_LIST — see
  `viewIntegration.md` V1.3 (`col_photoEquipmentMarketSegment`).
- Canonical example for the future ENUM picker-restriction work
  flagged in `columnFilters.md` CF3.4.3 *Known limitations*. With this
  field in place, filtering the `cameras` ENTITY_LIST by producer
  produces a meaningfully-restricted segment set (e.g. Polaroid →
  mostly `ENTRY_LEVEL`; Hasselblad → mostly `PROFESSIONAL`; Fuji
  spans 3–4 tiers), exposing the asymmetry the future feature is
  meant to fix.

### CameraLensKind

The kind of a lens model: the 11 values of the source's `kind` (lenses.md
L3.6): `NORMAL`, `WIDE`, `TELE`, `ZOOM`, `MACRO`, `FISHEYE`, `MIRROR`,
`CONVERTER`, `ENLARGER`, `SPECIAL`, `OTHER`.

### CameraLensMountKind

How a lens attaches (lenses.md L3.5, L18.6; since V0024): `BAYONET`
(Nikon F, Canon EF), `THREAD` (M39, M42, T2), `BARREL`, `SHUTTER`,
`ATTACHMENT` (front elements, Canon EX), `FIXED`, `UNKNOWN` (the one
"Unknown mount"), `ADAPTER_SYSTEM` (Adaptall, Visoflex). Visoflex, Ricoh
GXR and Mamiya C were empty until the export gave their kind; since V0045
(lenses.md L18.19 B2, decision MKN) the column is NOT NULL.

### ApplicationArea

What a lens is used for, on the lens (lenses.md L18.6, since V0024):
`CAMERA` (default), `ENLARGER`, `CINE`, `PROJECTION`.

### Certainty

The one certainty list of the app (lenses.md L18.12, since V0026; it
replaced `MountCertainty`): `SURE`, `PROBABLE`, `GUESSED`, `UNKNOWN`
(default). On the lens it says how sure the sources are that the lens
existed for its mount (`CameraLens.mountCertainty`; formerly `CERTAIN`,
`PARTLY`, `UNCLEAR` from the source's `lens_mount.status`, empty when the
source said nothing). On the lens model it says how sure the dating is
(`CameraLensModel.datingCertainty`, since V0027: not doubtful → `SURE`,
doubtful with a year → `PROBABLE`, with a year range → `GUESSED`,
without any year → `UNKNOWN`).

### SourceKind

Kind of a `Source` (lenses.md L18.13, decision SK, since V0039): `BOOK`,
`ALMANAC`, `CATALOGUE`, `DEALER`, `EXHIBITION`, `WEBSITE`, `DATABASE`,
`OWN_OBSERVATION`. No `PATENT`: a claim can point to a patent instead (B12).

### SourceKeyRecordType

The record a `SourceKeyHistory` row belongs to (decision RP, since V0039):
`LENS`, `VERSION`, `MODEL`.

### CompanyRelationKind

Kind of a `CompanyRelation` (decisions MB, RK; since V0049): `TAKEOVER`,
`MERGER`, `RENAME`, `CONTRACT`, `DISTRIBUTION`, `SPIN_OFF`, `PARTNER`. No
licence kind: a brand licence is a `BrandOwnership`, a design licence a
model relation.

### FilterSystemKind

SCREW_IN, DROP_IN, REAR, SLIP_ON, FRONT, SERIES, BUILT_IN (lenses.md
L18.33 RL).

### ApertureMechanism

MANUAL, CAMERA_CONTROLLED, PRESET, AUTOMATIC, ROTATING_DISC,
ELECTROMAGNETIC, WATERHOUSE, IN_SHUTTER, UNKNOWN (lenses.md L18.33 RL).

### ApertureScale

F_NUMBER, RELATIVE_EXPOSURE (lenses.md L18.14, decision AN).

### CameraLensNoteKind

COATING, FINISH, EDITION (lenses.md L18.5).

### CameraLensModelConstructionKind

`OWN_DESIGN` (the model's own construction), `TYPE_EXAMPLE` (the model is
named as an example of the construction's type). Since V0056.

### CameraLensLineKind

Kind of a `CameraLensLine` (decision ML; since V0061): `SERIES`, `SYSTEM`,
`GROUP`.

### BrandOwnershipKind

Kind of a `BrandOwnership` (decision MB; since V0049): `OWNER`, `LICENCE`.

---

## Entity Relationship Diagram

```
CameraProducer
  |
  |--- 1:N ---> Camera.producer
  |
  |--- 1:N ---> CameraLensMount.producer  (original creator)
  |
  |--- N:M ---> CameraLensMount           (via CameraLensMount2CameraProducer)


CameraLensMount
  |
  |--- N:1 ---> CameraProducer            (original creator)
  |
  |--- 1:N ---> CameraLensMount2CameraProducer


CameraLensMount2CameraProducer
  |
  |--- N:1 ---> CameraLensMount
  |--- N:1 ---> CameraProducer


PhotoEquipmentCompany
  |
  |--- 1:N ---> CompanyName.company
  |--- 1:N ---> CameraProducer.company      (role: cameras)
  |--- 1:N ---> CameraLensProducer.company  (role: lenses)
  |--- 1:N ---> CameraLensShutterProducer.company  (role: shutters)
  |--- 1:N ---> CompanyRelation.company / .otherCompany
  |--- 1:N ---> BrandOwnership.company      (owner or licensee of a brand)


Brand
  |
  |--- 1:N ---> BrandOwnership.brand
  |--- 1:N ---> CameraLensModel.soldUnder


CameraLensProducer
  |
  |--- 1:N ---> CameraLensModel.producer


CameraLensModel
  |
  |--- 1:N ---> CameraLensVersion.model
  |--- 1:N ---> CameraLensModelBuilder.model
  |--- 1:N ---> CameraLens.model            (until the lens reads it via its version)


CameraLensVersion
  |
  |--- 1:N ---> CameraLens.version
  |--- 1:N ---> CameraLensVersionFilterSystem.version  (N:M to FilterSystem)
  |--- 1:N ---> CameraLensModelName.version  (order codes)
  |--- 1:N ---> CameraLensPrice.version      (prices when new)
  |--- N:0..1 -> LensHood


CameraLensMount
  |
  |--- 1:N ---> CameraLensMountGeneration.mount


CameraLens
  |
  |--- N:1 ---> CameraLensModel
  |--- N:0..1 -> CameraLensMount            (empty: mount unknown)
  |--- N:0..1 -> CameraLensVersion
  |--- N:0..1 -> CameraLensMountGeneration
  |--- 1:N ---> CameraLensShutterOption.lens  (only on the mount Shutter)
  |--- 1:N ---> CameraLensNote.lens
  |--- N:0..1 -> FocusDrive


CameraLensModelConstruction  (kind OWN_DESIGN / TYPE_EXAMPLE)
  |
  |--- N:1 ---> CameraLensModel
  |--- N:1 ---> CameraLensConstruction
                  |--- N:0..1 -> CameraLensConstructionType (tree: parent)
                  |--- 1:N ---> CameraLensConstructionFeature --- N:1 ---> CameraLensFeature
                  |--- 1:N ---> CameraLensConstructionPatent  --- N:1 ---> Patent
                  |--- 1:N ---> CameraLensSurface --- 1:N ---> CameraLensAsphericCoefficient
                  |--- 1:N ---> CameraLensZoomPosition --- 1:N ---> CameraLensZoomGap


CameraLensLine  (kind SERIES / SYSTEM / GROUP)
  |
  |--- N:1 ---> CameraLensProducer
  |--- N:0..1 -> CameraLensLine            (parent: a GROUP line)
  |--- 1:N ---> CameraLensLineMember --- N:1 ---> CameraLensModel


CameraLensShutterProducer
  |
  |--- 1:N ---> CameraLensShutter.producer


CameraLensShutter
  |
  |--- 1:N ---> CameraLensShutterSize.shutter


CameraLensShutterSize
  |
  |--- 1:N ---> CameraLensShutterOption.size
```

---

## Tasks

### Task D1 -- Add `producer` relationship to CameraLensMount

**Goal:** Extend `CameraLensMount` with a `@ManyToOne` reference to `CameraProducer`,
representing the original creator of the lens mount.

#### D1.1 Entity change

```java
@Entity
@Table(name = "CAMERA_LENS_MOUNT")
public class CameraLensMount {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "name")
    private String name;

    @ManyToOne
    @JoinColumn(name = "producer_id")
    private CameraProducer producer;

    // getters / setters
}
```

#### D1.2 DataFormEntityType

`CAMERA_LENS_MOUNT` is already registered in `DataFormEntityType`.

---

### Task D2 -- Create CameraLensMount2CameraProducer mapping entity

**Goal:** Introduce a new JPA entity that maps a `CameraLensMount` to additional
`CameraProducer`s that use that mount (beyond the original creator).

#### D2.1 Entity

```java
@Entity
@Table(name = "CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER",
       uniqueConstraints = @UniqueConstraint(
           columnNames = {"camera_lens_mount_id", "camera_producer_id"}))
public class CameraLensMount2CameraProducer {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne
    @JoinColumn(name = "camera_lens_mount_id")
    private CameraLensMount cameraLensMount;

    @ManyToOne
    @JoinColumn(name = "camera_producer_id")
    private CameraProducer cameraProducer;

    // getters / setters
}
```

#### D2.2 DataFormEntityType

Add new entry:

```java
CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER("sciens.cyrodracs.camera.CameraLensMount2CameraProducer")
```

---

### Task D3 -- Add `PhotoEquipmentMarketSegment` enum and `Camera.photoEquipmentMarketSegment` field

**Goal:** Introduce a market-tier enum for camera bodies and add a
`photoEquipmentMarketSegment` attribute on `Camera`. See *Enumerations
→ PhotoEquipmentMarketSegment* above for constants and rationale.

The field name fully echoes the enum type — per the project's
"members reflect their type" convention. Because the enum is shared
across photo equipment (see *Enumerations →
PhotoEquipmentMarketSegment*), every consuming entity carries the
same field name: `Camera.photoEquipmentMarketSegment`,
`Tripod.photoEquipmentMarketSegment`, and so on.

#### D3.1 Enum

```java
package sciens.cyrodracs.camera;

public enum PhotoEquipmentMarketSegment {
    ENTRY_LEVEL,
    ENTHUSIAST,
    PROSUMER,
    PROFESSIONAL
}
```

#### D3.2 `Camera` entity change

```java
@Entity
@Table(name = "CAMERA")
public class Camera {

    // existing fields ...

    @Enumerated(EnumType.STRING)
    @Column(name = "photo_equipment_market_segment")
    private PhotoEquipmentMarketSegment photoEquipmentMarketSegment;

    // getter / setter
}
```

`EnumType.STRING` chosen over `EnumType.ORDINAL` so that:
- The DB column carries human-readable values (`PROSUMER`, not `2`).
- Reordering or inserting future constants does not silently shift
  existing rows.

#### D3.3 Test data

Backfill existing camera seed rows with a plausible
`photoEquipmentMarketSegment` value each, chosen so that filtering
the `cameras` ENTITY_LIST by producer visibly restricts the segment
set (the asymmetry the future ENUM picker-restriction feature in
`columnFilters.md` CF3.4.3 *Known limitations* is meant to fix).
Concrete assignments are seed-only; no constraint that every constant
be represented per producer.

#### D3.4 No DataFormEntityType change

`PhotoEquipmentMarketSegment` is an enum, not a `@Entity`; the
`DataFormEntityType` registry covers JPA entities only. No entry is
added.

#### D3.5 Surface on the `cameras` ENTITY_LIST

The new field is added as a column on the `cameras` ViewNode — see
`viewIntegration.md` V1.3 (`col_photoEquipmentMarketSegment`, key
`photoEquipmentMarketSegment`, header `"MarketSegment"`). With CF3 in
place the column auto-resolves to `ColumnFilterType.ENUM`, giving
users a dropdown filter populated from the enum constants. This also
enables the canonical demo for the future ENUM-restriction work
(CF3.4.3 *Known limitations*).

---

### Task D4 -- Add `comment` field to `CameraLensMount2CameraProducer`

> **Status: Done** — entity field, `col_comment` GridTableColumn on
> `lensMountMappings`, and seed data are in place (dev DB and the UI-test snapshot).

**Goal:** Extend the mapping entity with an optional free-text
`comment` field capturing the historical / contextual note about why
or when a producer adopted a foreign lens mount. The field is
nullable; most rows can leave it blank.

This task is also the **testability enabler** for `columnFilters.md`
CF1.5.1 — the `lensMountMappings` GRID's existing columns are all
ENTITY_REF (cameraLensMount, cameraProducer, cameraLensMount.producer),
which makes pending-row client-side filtering hard to demonstrate
end-to-end (before CF3.4.4 shipped, the picker was empty in create-new mode).
A free-text STRING column adds a directly-typeable filter input that
exercises CF1.5.1's STRING predicate path on pending rows on day one.

#### D4.1 Entity change

```java
@Entity
@Table(name = "CAMERA_LENS_MOUNT_2_CAMERA_PRODUCER",
       uniqueConstraints = @UniqueConstraint(
           columnNames = {"camera_lens_mount_id", "camera_producer_id"}))
public class CameraLensMount2CameraProducer {

    // existing fields ...

    @Column(name = "comment", length = 1000, nullable = true)
    private String comment;

    // getter / setter
}
```

`length = 1000` is generous for the kind of historical paragraphs
expected (the canonical Fuji-M42 seed below is ~280 chars). Nullable
because most mappings won't carry a note.

#### D4.2 Surface on the `lensMountMappings` GRID

The new field is added as a column on the GRID (`gridElement.md` G2)
with key `comment` and header `"Comment"`. With CF3 in place the
column auto-resolves to `ColumnFilterType.STRING`, giving users a
free-text filter input that exercises CF1.5.1's STRING predicate
on both committed and pending rows.

Long comments are visually truncated with a hover tooltip showing
the full text — the existing `defaultCellRenderer` in
`trina_grid_adapter.dart` already wraps cell text with
`Tooltip(message: text, child: Text(... overflow: ellipsis))`. No
renderer changes needed.

#### D4.3 Seed data

The canonical seed for Fuji's mapping to the M42 mount carries:

> Fujifilm adopted the M42 screw mount in 1970 to give their Fujica
> ST701 instant compatibility with the industry's most popular
> "universal" lens standard. They eventually moved away from it in
> 1979 to transition to a faster bayonet mount that allowed for more
> advanced electronic communication between the lens and camera.

Other seeded mappings can leave `comment` null; one rich example is
enough to demonstrate the truncate-with-tooltip rendering and to
exercise CF1.5.1's STRING predicate on a real value (e.g. typing
"1970" into the Comment column filter narrows to this row).

#### D4.4 No DataFormEntityType change

`comment` is a scalar field on an existing entity; no
`DataFormEntityType` registry change.

---

## Implementation Order

```
D1  (add producer to CameraLensMount)
 |
 v
D2  (create CameraLensMount2CameraProducer mapping entity)
 |
 v
D3  (PhotoEquipmentMarketSegment enum + Camera.photoEquipmentMarketSegment field)
 |
 v
D4  (add comment String field to CameraLensMount2CameraProducer + Fuji-M42 seed)
```

## Cross-References

- **GRID element** displaying CameraLensMount2CameraProducer in editor: `gridElement.md`
- **Expression system** for dynamic filtering by current editor entity: `expressions.md`
- **DataFormEntityType** enum registration: `dataForms.md`
- **EntityProvider / FilterNode** for querying mapping rows: `dataBinding.md` Task 6
- **`cameras` ViewNode** that surfaces `Camera.photoEquipmentMarketSegment`
  as a column: `viewIntegration.md` V1.3 (`col_photoEquipmentMarketSegment`).
- **Future ENUM picker restriction** that will use
  `Camera.photoEquipmentMarketSegment` as its canonical example:
  `columnFilters.md` CF3.4.3 *Known limitations*.
