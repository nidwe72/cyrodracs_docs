---
covers: {}
verified: {}
---

# How to read these docs

Names in cyrodracs come in different kinds: a word for an idea, a class in
the code, an element of the configuration, a record of data, a text on the
screen. These docs show each kind in its own style, so you can tell them
apart at a glance. **Hover over a name** to see what kind it is.

| Kind | Looks like | What it is |
|---|---|---|
| Concept | **entity provider** | an idea of the framework, in plain words. At its first mention on a page, the class that implements it follows in parentheses. |
| Class in the framework | {cls}`EntityProvider` | a Java class or Flutter class of the framework: blue, with background |
| Class in the application | {cls}`CameraProducer` | a class of the camera application, here an entity class: orange, with background |
| Attribute | {attribute}`producer.company.name <Camera>`, {attribute}`entityProviderRef <ViewNode>` | a field of a class: the colour of its class, without background. A dot follows a reference to the next class: {attribute}`producer.company.name <Camera>` is the name of the company of the camera's producer. |
| Configuration element | {cfg}`nikonCameras <EntityProvider>` | one stored element of the configuration: its code in green, after the colon its type, a framework class, so in blue. Created and changed in the config editor. |
| Fixed value | `ENTITY_LIST`, `CAMERA`, `EQUALS` | a value from a fixed list (an enum): capitals, on grey |
| Free value | {val}`Nikon` | a value the administrator typed in: in quotes, without background |
| Screen text | {ui}`Producer` | text exactly as it appears on the screen: typewriter font, without background |
| Data record | {rec}`Nikon <CameraProducer>` | one record of application data, a row of an entity class: plain text with a dotted underline |

Formulas are written part by part. The filter of the provider
{cfg}`nikonCameras <EntityProvider>` reads: {attribute}`producer.id <Camera>`
`EQUALS` {val}`3`: attribute, fixed operator, typed-in value.

**Links** have no colour, only a solid underline (a data record has a dotted
one). Colour in these docs always means a kind of name, never "clickable".

The colours are the same as in the pictures on {doc}`/dev/architecture`:
blue for framework code, orange for the application, green for configuration.

In diagrams of the real configuration, an element is written the UML way, as
*name : type* and underlined, e.g. <u>nikonCameras : EntityProvider</u>. A
box without underline is a type (a class), not a single element. The boxes
themselves are a neutral grey: the colours are in the names, as in the text.
