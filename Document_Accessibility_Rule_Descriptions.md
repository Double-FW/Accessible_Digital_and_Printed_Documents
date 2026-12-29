# Document accessibility rule descriptions

**43 guide rules · Source snapshot:** `475901a007e6192cb3da7c640dc73667ed432da6` · editorial selection view, not a new requirement or independent ingestion source.

Use the [full design guide](Accessible_documentation_design.md) and [agent instructions](AGENTS.md) to determine exact conditions, obligations, evidence and exceptions. The selection text is the opening source sentence, not the entire rule. MUST/SHOULD describe guide policy only when locally adopted and applicable. Preserve the guide's stated reconstruction and eleven unavailable historical attachments; SOURCE attribution is not renewed verification.

For each rule, select a suitable method and record evidence for the delivered edition: use [QA02 release checks](Accessible_documentation_design.md#qa02-apply-the-release-checks) and QA01/QA03. Technical inspection, human review, physical proof and reader evaluation answer different questions; no test results are supplied. The scope column is from the main guide, not a reconciliation or change to AGENTS wording.

## Contents

- [1 Define the reading experience](#1-define-the-reading-experience) (3)
- [2 Build structure before appearance](#2-build-structure-before-appearance) (4)
- [3 Select and set type](#3-select-and-set-type) (6)
- [4 Use colour and space to support reading](#4-use-colour-and-space-to-support-reading) (3)
- [5 Preserve language and information in images](#5-preserve-language-and-information-in-images) (4)
- [6 Design tables forms and specialist content](#6-design-tables-forms-and-specialist-content) (4)
- [7 Deliver a usable digital edition](#7-deliver-a-usable-digital-edition) (4)
- [8 Make screen content work on paper](#8-make-screen-content-work-on-paper) (4)
- [9 Design physical documents and books](#9-design-physical-documents-and-books) (4)
- [10 Verify the delivered editions](#10-verify-the-delivered-editions) (3)
- [11 Translate the guide into LLM instructions](#11-translate-the-guide-into-llm-instructions) (4)

## 1 Define the reading experience

| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |
| --- | --- | --- | --- |
| [PLAN01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L90) | Establish the audience and task | ALL • MUST • SOURCE and SYNTHESIS. | Before styling, record the purpose, intended readers, languages and scripts, expected reading duration, delivery formats, devices or paper sizes, viewing conditions and actions the reader needs to complete. |
| [PLAN02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L96) | Choose formats deliberately | ALL • SHOULD • SYNTHESIS. | Prefer a reflowable reading edition for screen use. |
| [PLAN03](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L102) | Evaluate three separate outcomes | ALL • MUST • SOURCE. | Assess the emotional, functional and technical lenses of the reading experience separately. |

## 2 Build structure before appearance

| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |
| --- | --- | --- | --- |
| [STRUCT01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L110) | Preserve a meaningful sequence | ALL • MUST • SOURCE and SYNTHESIS. | Write content in a logical order before applying layout. |
| [STRUCT02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L116) | Make navigation useful | ALL • SHOULD • SYNTHESIS. | Long documents need a table of contents, informative chapter or section names and predictable page or location references. |
| [STRUCT03](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L122) | Keep layout and reading order aligned | DIGITAL • MUST; PRINT • SHOULD • SOURCE and SYNTHESIS. | The programmatic sequence must preserve the meaning conveyed visually. |
| [STRUCT04](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L128) | Write for comprehension | ALL • SHOULD • SYNTHESIS. | State purpose and required actions early. |

## 3 Select and set type

| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |
| --- | --- | --- | --- |
| [TYPE01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L136) | Evaluate actual letterforms | ALL • MUST • SOURCE and TEST. | Evaluate each proposed body font at its intended sizes, weights and output conditions. |
| [TYPE02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L142) | Do not select by category or marketing claim alone | ALL • MUST NOT • SOURCE and TEST. | Do not claim that serif, sans serif, humanist, a particular brand font or a “dyslexia font” is accessible to everyone. |
| [TYPE03](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L148) | Size for the reader and the medium | ALL • SHOULD • SYNTHESIS and TEST. | Use the starting values below, then assess the actual font and conditions. |
| [TYPE04](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L162) | Balance measure and leading | ALL • SHOULD • SOURCE and SYNTHESIS. | For Latin-script prose, aim initially for about 50 to 70 characters per line including spaces; around 65 is a useful working target. |
| [TYPE05](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L168) | Preserve regular spacing and emphasis | ALL • SHOULD • SOURCE. | Begin with the font's designed letter spacing. |
| [TYPE06](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L174) | Use predictable alignment | ALL • SHOULD • SOURCE and TEST. | Align prose to the reading start edge: left for ordinary left-to-right text, right for ordinary right-to-left text. |

## 4 Use colour and space to support reading

| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |
| --- | --- | --- | --- |
| [VIS01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L182) | Maintain contrast without relying on colour | DIGITAL • MUST • STANDARD; PRINT • MUST • SYNTHESIS. | For WCAG 2.2 AA, ordinary text requires 4.5:1 contrast; qualifying large text requires 3:1. |
| [VIS02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L190) | Support personal presentation | DIGITAL • MUST where supported • SOURCE and SYNTHESIS. | Do not obstruct font replacement, zoom, spacing changes or reader colour preferences. |
| [VIS03](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L196) | Create clear visual grouping | ALL • SHOULD • SOURCE. | Use space and alignment to show relationships. |

## 5 Preserve language and information in images

| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |
| --- | --- | --- | --- |
| [LANG01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L204) | Support the complete language | ALL • MUST • SOURCE. | Verify glyph coverage, diacritics, contextual shaping, punctuation, numerals and direction for every supported language. |
| [IMAGE01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L212) | Keep text as text | DIGITAL • MUST • SOURCE and SYNTHESIS. | Use actual text for prose, headings, instructions, labels and data. |
| [IMAGE02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L218) | Choose alternatives by purpose | DIGITAL • MUST; PRINT • MUST for essential meaning • SOURCE and SYNTHESIS. | Provide concise alternative text for informative images, describing their information or purpose in context. |
| [IMAGE03](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L226) | Handle charts and media explicitly | ALL • MUST • SYNTHESIS. | Charts need a clear title, labelled axes, units, understandable series identification and a statement of the important finding. |

## 6 Design tables forms and specialist content

| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |
| --- | --- | --- | --- |
| [DATA01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L234) | Use tables for real relationships | ALL • SHOULD • SYNTHESIS. | Use a table when readers need to compare repeated attributes, values or records. |
| [DATA02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L242) | Keep tables readable across pages | PRINT and HYBRID • MUST • SOURCE and SYNTHESIS. | Repeat column headings on continuation pages and preserve column order. |
| [FORM01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L248) | Make response tasks operable | DIGITAL • MUST • SYNTHESIS. | Forms need persistent labels, instructions, identified required fields, meaningful field names, logical keyboard order and understandable errors. |
| [SPECIAL01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L254) | Keep specialist notation recoverable | DIGITAL • SHOULD • SYNTHESIS. | Use structured equations where supported and test how they are spoken or navigated. |

## 7 Deliver a usable digital edition

| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |
| --- | --- | --- | --- |
| [DIGITAL01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L262) | Preserve adaptability | DIGITAL • MUST within the applicable standard scope • STANDARD. | Check WCAG text resizing to 200 percent and reflow at 320 CSS pixels for vertically scrolling web content, applying the criteria's exceptions. |
| [DIGITAL02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L268) | Author word-processing documents semantically | DIGITAL • MUST • SYNTHESIS. | Use named styles, logical headings, real lists, meaningful link text, document language and an informative title property. |
| [DIGITAL03](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L274) | Export PDF as a separate quality gate | DIGITAL PDF • MUST • SYNTHESIS supported by V3. | Use an export route that preserves tags and structure. |
| [DIGITAL04](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L282) | Prepare electronic books for reading systems | DIGITAL BOOK • SHOULD • SYNTHESIS supported by V5. | Prefer reflowable EPUB for continuous prose. |

## 8 Make screen content work on paper

| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |
| --- | --- | --- | --- |
| [HYBRID01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L290) | Keep meaning equivalent across editions | HYBRID • MUST • SOURCE and SYNTHESIS. | Maintain a shared structured source and compare each output against it. |
| [HYBRID02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L296) | Make references usable offline | PRINT and HYBRID • MUST • SOURCE and SYNTHESIS. | Provide a meaningful destination for essential external links: a readable URL, a numbered reference with its URL, or another usable contact route. |
| [HYBRID03](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L302) | Define and test print layout | HYBRID • SHOULD • SOURCE and SYNTHESIS. | In web publishing, scope print-specific rules to print media. |
| [HYBRID04](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L308) | Test ordinary printing conditions | HYBRID • MUST • SOURCE and SYNTHESIS. | Inspect preview and a physical sample with backgrounds disabled, greyscale enabled and normal printer margins. |

## 9 Design physical documents and books

| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |
| --- | --- | --- | --- |
| [PRINT01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L316) | Specify paper ink and binding together | PRINT • SHOULD • SYNTHESIS and TEST. | Use a plain, low-glare stock with enough opacity to minimise distracting show-through. |
| [BOOK01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L324) | Optimise for sustained reading | BOOK • SHOULD • SOURCE and SYNTHESIS and TEST. | Test a representative chapter or substantial continuous passage, not only a title page or specimen sentence. |
| [BOOK02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L332) | Control composition without shrinking text | PRINT BOOK • SHOULD • SYNTHESIS. | Review widows, orphans, isolated headings, awkward page turns and repeated hyphens. |
| [PRINT02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L338) | Offer appropriate alternative editions | PRINT • MUST where needed to deliver equivalent access • SYNTHESIS. | Plan how readers obtain large print, accessible digital text, audio, braille or other appropriate formats. |

## 10 Verify the delivered editions

| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |
| --- | --- | --- | --- |
| [QA01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L346) | Combine automated manual and reader checks | ALL • MUST • SOURCE and SYNTHESIS. | Automated tools detect some structural problems. |
| [QA02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L352) | Apply the release checks | ALL • MUST • SYNTHESIS. | For each relevant row below, record `pass`, `fail`, `unknown`, `not_tested` or `not_applicable`, with evidence and an actual reviewer where known. `unknown` means the available evidence does not establish a result; `not_tested` means the specified check did not run. `not_applicable` needs a scoped rationale. |
| [QA03](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L368) | Keep an honest release record | ALL • MUST • SYNTHESIS. | Record document version, source revision, output files, applicable standard and edition, tested software, devices or print conditions, dates, methods, results, exceptions and unresolved limitations. |

## 11 Translate the guide into LLM instructions

| Rule ID | Rule name | Guide scope, obligation and evidence basis | Selection description |
| --- | --- | --- | --- |
| [AI01](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L376) | Preserve scope obligation and evidence | LLM WORKFLOWS • MUST • SYNTHESIS. | An AGENTS.md version should preserve each stable rule ID, its scope, obligation and test. |
| [AI02](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L382) | Use a repeatable execution sequence | LLM WORKFLOWS • MUST • SYNTHESIS. | The instruction file should require this sequence: |
| [AI03](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L394) | Make every rule operational | LLM WORKFLOWS • MUST • SYNTHESIS. | Represent a rule with the fields below. |
| [AI04](https://github.com/Double-FW/Accessible_Digital_and_Printed_Documents/blob/475901a007e6192cb3da7c640dc73667ed432da6/Accessible_documentation_design.md?plain=1#L411) | Set explicit stop and escalation conditions | LLM WORKFLOWS • MUST • SYNTHESIS. | Flag missing essential content, broken script shaping, unreadable text, absent required alternatives, an unusable form, loss of digital structure or contradictory requirements. |

## Maintenance

Run `python scripts/render_document_rule_descriptions.py --check`. If the guide changes, review its source context and update the revision and pin before regenerating. Do not add this view to the export allowlist. Preserve original scopes, authority and IDs.
