# Country research

Continue adding commercial data centres globally. Give each contributor a bounded
regional pass using local primary sources. Each pass finds missing sites,
checks later reports for existing sites and resolves known corrections. Share the same record
format and check names and campus aliases across assignments before adding a site.

The [IEA](https://www.iea.org/reports/energy-and-ai/energy-supply-for-ai) identifies the US and
China as the largest markets. [Synergy's August 2026 research](https://www.srgresearch.com/articles/us-rises-again-as-synergy-updates-its-ranking-of-hyperscale-data-center-locations)
also places most large hyperscale locations in these two countries. [CBRE's UK outlook](https://www.cbre.com/insights/books/uk-real-estate-market-outlook-2026/data-centres)
identifies the UK as Europe's largest commercial data-centre market. Operator filings and
government records support individual records; market reports provide background.

Before the initial country pass, the Atlas held 66 US, one mainland China, five UK, 17 German and two Japanese
sites. These are Atlas coverage counts, not national totals. China and Japan need considerably
more local-language research.

## Coverage and updates

Prioritize new commercial data centres globally. Future passes set standalone university
and institutional supercomputer leads aside; existing institutional records remain in the Atlas.
Small experimental installations used only to demonstrate or test equipment are outside the Atlas
scope. Shinkiba's MIRAIT ONE test container is excluded on that basis; this does not imply a change
to its physical status.

Catalogue announced, permitted, under-construction, completed and operating projects distinctly. An
announcement needs a dated primary source naming the project. Permitted status needs issued
consent for the data-centre development itself, with authority, date and approved work recorded;
utility, microgrid or air permits alone are insufficient. Physical work, completion and operation
each need supporting evidence. An opening target or elapsed time cannot establish any of them.

Keep sites when they complete, open, pause, close or change status. Update the existing record
and retain its earlier evidence. New admissions need a sourced site location and status evidence
from the 90 days before the data update. Review later reports and keep the date the evidence
actually supports; a new research pass does not make an old observation current. Publish supported
additions and updates as they are ready.

Page modification times and retrieval dates do not date physical observations. If one was
selected incorrectly, correct the existing record using the dated source statement. For an
affected metric, `metric_date_corrections` must match the complete prior observation and change
only its date and evidence reference; its value, stage and scope remain unchanged.
When a status update draws on several documents, cite the dated observation in `status.source_id`
and list supporting evidence for the site or phase in `context_source_ids` (v2).

For two records of the same phase on one campus, a v2 withdrawal can name the surviving
project by stable key in `duplicate_of`. Cite evidence already linked to the survivor and check
that it retains every observation and source on the duplicate. The selection report records
the retired and surviving project IDs.

In a v2 update, add facility-level power figures to `power_observations`. Give each entry its
`project_stable_key`, reviewed `source_id`, and the typed observation fields from
`power_observations_json`, omitting `evidence_id`. Record the source's observation date, the
capacity stage and the facility or phase covered in `notes`. A reported single value has equal
`low`, `base` and `high` values in MW. For example, planned IT capacity uses `critical_it_mw`
and `planned`. Portfolio totals, ownership-share figures and unspecified MW belong in source
notes until a source identifies the facility-level quantity.

Use `efficiency_observations` for facility-reported efficiency. PUE uses the metric `pue` and
the unit `ratio`. Water usage effectiveness uses `wue` and `L/kWh`, litres of facility water
per kilowatt-hour of IT energy over the reporting period. Preserve reported zeroes at source
precision and omit missing observations. Cite the facility return and identify the period
in the observation notes. For a calendar-year return, use December 31 as the measurement date.

Record annual facility water volumes in `annual_water_observations`. Use
`annual_water_withdrawal_m3` for the volume drawn, `annual_water_discharge_m3` for the
volume discharged and `annual_water_consumption_m3` for the amount reported as consumed.
All use `m³/year`. Record which water sources the report covers or excludes. When converting
units, keep the reported value, unit and precision in the notes. A dash or an empty cell
supplies no observation.

Use `operating_model_updates` in a v2 update when primary evidence identifies the operating
model of a specific project whose model is unknown. Each entry takes `project_stable_key`,
`operating_model`, `source_id` and an `identity_review` explaining how the source supports
that model at the named property or phase. For example, an operator’s facility sheet offering
rack space to customers supports `colocation`. The action also works on a project admitted
in the same update. A previously published source can be cited again using its original capture.

Take each location from what the operator, developer, landlord or a public authority publishes:
their own coordinates, addresses, site plans or maps, or permit, planning, cadastral, parcel and
address records. Do not copy coordinates from map apps or facility directories whose terms forbid
reuse, such as Google Maps or PeeringDB; from updates dated 7 November 2026 the builder rejects them.
For an OpenStreetMap locator, match the feature name or civic address to the operator’s
facility and record the object ID and version. Set the geometry evidence license to
`ODbL-1.0` and credit © OpenStreetMap contributors so the downloads carry the attribution.
If a developer's plan supplies a marker, cite the plan and retain its original terms. Use regional
extracts for bulk research and follow the service’s usage limits for individual queries.
See the [OSM data access policy](https://operations.osmfoundation.org/policies/api/)
and [Overpass usage guidance](https://dev.overpass-api.de/overpass-doc/en/preface/commons.html).

When a map download combines features from different providers, cite the individual
feature. In a v2 source, set `source_feature_id` and `extraction.feature_id` to its native ID,
and include that ID in the title or hash scope for people using the CSV. Keep the URL and
SHA-256 of the original download. Take the attribution and licence from the feature and, when
it specifies a licence code, record it in both `license` and `extraction.source_license`.
For Overture Places, the provider determines the licence. See [Overture’s attribution table](https://docs.overturemaps.org/attribution/#places).

Use `locator_corrections` to replace restricted map-service coordinates and imported town,
county or state points as better documented facility locations become available.

Use `datacenter-atlas-update-input-v2` for new updates. On a new project with an
explicit point, list reviewed documents that connect the facility to that address or
parcel in `locator.identity_source_ids`. The builder links those documents to the
project as identity evidence. The source of the coordinates belongs in `locator.source_id`.

When two buildings or phases first enter the atlas together on one campus, give them separate
project keys, status observations and a `site_identity_review` on each addition. Use one
`physical_site_stable_key`, site name and country, and give every member the same explicit
`campus_locator` with its full set of location evidence. Omit `existing_site_id` for a new
campus. A later update can reference the published site ID and inherit its reviewed locator.

For an existing government civic address recorded as a `reviewed_site_locator`, v2 can
reuse that exact point after a project-specific `campus_address_review`. Pin the donor
project, complete geometry evidence bundle and original scope in the inherited locator.
The review supplies `civic_address`, the donor's `baseline_identity_evidence_id`, and a
separate primary `project_identity_source_id` establishing the new project's place on that
campus. The new source's `extraction.shared_campus_address` records the same civic address,
baseline identity and geometry evidence IDs, and both the project and physical site stable
keys. Preserve the donor's precision and uncertainty in full.

`verified_construction_core/2026-10-29-research-hundredeighteenth` adds two sites and two projects:
**932 sites and 1,000 projects in 87 countries**. CRA DC Tower Žižkov in Prague and STTGDC SIN6
(STT Singapore 6) in Loyang record existing commercial data-centre operation.

The original September 23 issuer report states that the Žižkov extension houses servers for
CRA's cloud business. Current physical hosting supports operation; contracted sales and forecast
utilisation do not establish a new opening, commissioning or capacity. The June 30 financial
tables are distinct from the later business narrative. Native PeeringDB facility 215 and original
CRA material identify DC TOWER within the Žižkov transmitter compound at Mahlerovy sady. The
historical TIA registry retains the expanded street-number form. December 2017 identity, October
2025 expansion and August 2026 reporting keep their dates; no separate new phase is inferred.
The expired certificate supports identity only.

The original October 1 STTGDC post explicitly describes STT Singapore 6 as operational, separately
reporting a visit the previous day. The current SIN6 Loyang card directly links the operator
factsheet titled STT Singapore 6. Native PeeringDB facility 14099 supplies 1 Loyang Close and the
point; the card and factsheet do not supply that street address. Both PDF pages were inspected,
without deriving a publication day from the asset path or copyright. Digital Realty's nearby
Loyang campus is a distinct property. No new opening, capacity, comparative size, certification,
cooling performance or measured AI workload is inferred.

All 930 prior sites, 998 projects and 5,142 evidence records remain unchanged. Eleven evidence
records and eleven source/project associations are added; both imported JSON snapshots remain
byte-identical. Both named facility points retain PeeringDB attribution, terms and unknown
positional accuracy. Nested organization headquarters are excluded. Raw publisher material
stays outside Git, and unresolved holds remain held.

`verified_construction_core/2026-10-29-research-hundredseventeenth` adds two sites and two projects:
**930 sites and 998 projects in 87 countries**. Ilkari DC North in Varaždin brings Croatia into
the Atlas; TSTT Mausica brings Trinidad and Tobago. Both record existing commercial operation.

DC North uses Ilkari's original September 9 account of current operation at the Varaždin host.
The original facility location page matches the native PeeringDB facility's name, domain and
Ivane Brlić-Mažuranić 30 address. The separate CRATIS organization address and null organization
coordinates are excluded. June corporate integration, the September interview and October recap
retain their original chronology. Internal rooms, CIX equipment and future cloud integration do
not add sites; reported power figures do not become measured load or new capacity.

Mausica uses TSTT's original October 20 account of the named campus supporting customers and
services, with managed operations and trained staff. The certification award and generic standards
descriptions alone are not its status basis. EPI's registry identifies #1 Pineapple Drive; its
certificate dates do not establish a publication date or a current-compliance guarantee. The
exact named Google facility point retains its broader telecommunications-provider category and
official domain. Waze's nearby named data-centre-and-exchange feature supplies identity context
only. The reported road variants do not prove identical entrances. The October 21 VideoObject
contributes its written description only; no audio, video or transcript was used.

All 928 prior sites, 996 projects and 5,131 evidence records remain unchanged. Eleven evidence
records and exact source/project associations are added; both imported JSON snapshots remain
byte-identical. The two native named facility points retain their separate licences, attributions
and unknown positional accuracy. No new opening, capacity, surveyed boundary or whole-building
ownership is inferred. Raw publisher material stays outside Git, and unresolved holds remain held.

`verified_construction_core/2026-10-29-research-hundredsixteenth` adds four sites and four projects:
**928 sites and 996 projects in 85 countries**. The additions are MK Netzdienste FRA2 in Frankfurt,
Germany; Patmos KC1 Tracy Avenue in Kansas City, United States; Datacentre220 in Auckland,
New Zealand; and Rack Centre's Jagal Close campus in Lagos, Nigeria. Each records an existing
commercial operation.

MK uses xTom's original September 29 report of an opened node at Wilhelm-Fay-Straße 23. The
original tenant facility list directly links the exact native PeeringDB host, and MK identifies
its Frankfurt facility as FRA2. Buildings 1 and 2 form one campus, separate from nearby Colt.
The operator's August account and October republication retain their explicit 2025 work chronology.

Patmos's October 11 incident reports restored power and all affected servers powered back on at
KC1 Tracy Avenue. Its acquisition history and KCIX's own internal cross-connect listing identify
the former Joe's Datacenter at 1325 Tracy Avenue. The root-cause report supersedes the initial
backup-system statement; corrective maintenance remains ongoing and testing prospective. KC2 at
McGee Street is a separate campus despite the native database's organizational grouping.

DC220 uses the original September 10 supplier account of hardware and customer operations inside
the named host. The operator's contact page explicitly combines First Floor, 220 Queen Street with
customer-equipment access, matching the native facility record. The report date does not invent
an installation or interview day. No video or audio was used to establish the observation.

Rack Centre's October 15 original post reports commenced internships in a live data-centre
environment. Its original specification sheet gives the exact Plot 18 Jagal Close campus address
and DMS coordinate, visually verified and converted arithmetically. The internship start day and
individual LGS1/LGS2 building are unstated. Historical brochure construction labels and later
marketing do not establish new commissioning or operating expansion capacity.

All 924 prior sites, 992 projects and 5,109 evidence records remain unchanged. Twenty-two evidence
records and exact source/project associations are added; both imported JSON snapshots remain
byte-identical. Three native facility points and one operator-published coordinate retain licensing,
attribution and unknown positional accuracy. Raw publisher material stays outside Git. No new
opening, capacity, current certification guarantee, whole-building ownership or surveyed boundary
is inferred. Historical data and unresolved holds remain unchanged.

`verified_construction_core/2026-10-29-research-hundredfifteenth` adds two sites and two projects:
**924 sites and 992 projects in 85 countries**. The additions are nexspace Graz GRZ1 in Austria
and Liquid Web Lansing DC3 in the United States.

Graz uses the original builder's August 26 account that the extension moved from planning into
construction. The extension remains one project within one physical campus; its forecast opening
and capacity are not treated as achieved. The operator's GRZ1 facility table gives Alte Poststraße
390, matching the named native Google data-centre feature. The operator's selected directions
corroborate that address. Footer number 376 is disclosed separately. The point locates the parent
campus, not the extension footprint or a surveyed boundary.

Liquid Web's September 23 original incident reports a physical PSU replacement and restored
operating servers at DC3-LAN. A firsthand property-assessment account identifies 2703 Ena Drive
within its Liquid Web data-centre portfolio, matching the exact native PeeringDB DC3 facility.
The record's CMN-RUS/Metronet organization field is retained literally without inferring ownership
or a maintenance role. Its postal-code discrepancy is disclosed. September 25 completed maintenance
is later context; October 31 scheduled work remains future work. The operator's Lansing A/B labels
are not assigned to DC2 or DC3 without evidence.

All 922 prior sites, 990 projects and 5,098 evidence records remain unchanged. Eleven evidence
records and eleven exact source/project associations are added. Both imported JSON snapshots
remain byte-identical. Both facility points retain licensing, attribution and unknown positional
accuracy. Raw publisher material stays outside Git. No capacity, new opening date, current
certification guarantee or property-ownership claim is inferred. Historical data and unresolved
holds remain unchanged.

`verified_construction_core/2026-10-29-research-hundredfourteenth` adds five sites and five projects:
**922 sites and 990 projects in 85 countries**. The additions are CMC Tân Thuận in Vietnam;
365 Data Centers Chicago CH6, Philadelphia University City PH2 and Herndon VA1 in the United
States; and PAIX ACC-1 Accra in Ghana. All five projects record existing commercial operations.

CMC uses the original October 9 account of practical operating review, shift monitoring,
maintenance and current customer infrastructure. The certification label alone is not its
status evidence. A historical original tender explicitly places the data centre within CMC
Creative Space; the current Street 19 address corroborates the named native facility record.
The selected point locates the mixed-use campus, not a particular data hall or building.
Conflicting historical construction-start dates and forecast opening dates are not adopted.

The original September 22 joint 365/Megaport release reports completed deployments and current
customer access at Chicago, Philadelphia (Market Street) and Herndon. Current physical-host
pages match the exact native facility addresses. Chicago's 427 South LaSalle host remains
distinct from the nearby 400 South LaSalle conversion. Philadelphia is scoped to 3701 Market
Street, separate from Downtown at Spring Garden Street. Herndon's current name and exact
address establish identity; its native record's dead Atlantic Metro URL is disclosed, with
the original acquisition account retained as historical context. Network equipment creates
no additional site, and no new opening date or whole-building exclusive occupancy is inferred.

PAIX's September 15 original report describes Ashesi visitors observing operating power and
cooling systems. Its same-day original X post identifies that event at ACC1. The current official
ACC-1 Accra page gives 42 Ring Road Central, matching the named native facility point. The actual
visit day is unstated. The separate October 15 tour remains later context and does not renew
the selected operating-systems observation.

All 917 prior sites and 985 projects remain unchanged. All 5,079 prior evidence records retain
every substantive field; exactly two shared 365 evidence rows gain only the three new host
project links each. Nineteen evidence records are added, with 27 exact source/project
associations across 21 selected source objects. Both imported JSON snapshots remain
byte-identical. All five native facility points retain licensing, attribution and unknown
positional accuracy; nested organization headquarters coordinates are excluded. Raw publisher
material stays outside Git. No capacity, measured load, current compliance guarantee or
surveyed boundary is inferred. Historical data and unresolved holds remain unchanged.

`verified_construction_core/2026-10-29-research-hundredthirteenth` adds six sites and six projects:
**917 sites and 985 projects in 85 countries**. The additions are BroadBand Tower New Otemachi
in Japan; maincubes FRA03 in Germany; Stellanor London North, Goswell Road, in the United Kingdom;
365 Data Centers Richardson TX1 and Smyrna GA2 in the United States; and Cirion SAN2 Quilicura
in Chile. All six projects record existing commercial operations.

New Otemachi uses the original August 6 CEO statement of continuing stable operation. The
October 27 equipment tests remain later context. Its exact native facility record distinguishes
the Otemachi Place West Tower host from the corporate office and separately connected NTT DATA
facility. FRA03 records first-module operation on August 3. The operator's original factsheet
and native feature identify Am Kronberger Hang 6; the nearby FRA02 campus and corporate office
remain separate. Goswell remained operational through the completed September chiller lift;
subsequent connection and commissioning are not recorded as completed.

The original September 22 joint 365/Megaport release explicitly reports completed deployments
and current customer access at Richardson and Smyrna. Exact operator street addresses match
native facility points. The equipment does not add separate sites, and Smyrna's hosting and
business-continuity functions remain one campus.

Cirion's September 2 original report describes SAN2 cooling hosted equipment and an on-site
media visit. The actual visit day is unstated; the October 19 recap does not renew it. The
native SAN2 feature matches the facility code, operator domain and Quilicura locality. Its
broad data-recovery-service category is disclosed. Address 2259 appears in the current operator
page's map iframe, while a historical official PDF reports 2290; these are not asserted to be
identical entrances. Historical availability forecasts, schematic maps and research-only OSM
features establish neither current operation nor selected geometry.

All 911 prior sites and 979 projects remain unchanged. The 5,056 prior evidence records retain
every substantive field; exactly two shared 365 sources gain only the Richardson and Smyrna
project links. Twenty-three evidence records are added, with 27 exact source/project associations
across the 25 selected source objects. Both imported JSON snapshots remain byte-identical.
All six actions and 25 source objects retain their independently approved regional contents;
the frozen five-campus preview and its reviews remain unchanged. All selected sources preserve
exact original response bytes, with raw publisher material excluded from Git. Source licensing,
attribution and unknown positional accuracy are retained. No new capacity, occupancy, measured
load, current certification, opening date or surveyed boundary is inferred. Unresolved holds
and historical data remain unchanged.

`verified_construction_core/2026-10-29-research-hundredtwelfth` adds eleven sites and eleven projects:
**911 sites and 979 projects in 85 countries**. The additions are Lightedge Altoona DSM1/DSM2,
DC BLOX Atlanta West, and 365 Data Centers Fort Lauderdale, Detroit/Southfield and Commack in
the United States; NorthC Munich 1 and DMO Greven in Germany; Netwise London East in the
United Kingdom; STT Singapore 5 Tai Seng in Singapore; and Arise IDC North Muangthong and
East Bangna in Thailand.

Ten projects record existing commercial operations. DC BLOX ATL1-B remains under construction
on the September 9 contractor tour report; historical move-in forecasts do not establish
completion. The original operator plan joins ATL1-A and ATL1-B at Atlanta West. Lightedge's
adjacent DSM1 and DSM2 buildings form one campus. Its September 11 inspection report is
attributed to the economic-development corporation that conducted it, with its prospective
Boone project role distinguished from the Altoona operator.

The original 365/Megaport joint release explicitly reports completed deployments and current
customer access at the named physical hosts. Its future aggregate footprint is not recorded
as achieved. Native facility points match the operator's exact street addresses, with the
Detroit postal-code discrepancy disclosed. Network equipment and Commack's internal pods
do not add separate sites. DMO and Netwise have first-party tenant reports of their own
physical hosting; those tenants and their cloud services are not additional campuses.

NorthC Munich 1 uses the coordinate explicitly selected in the operator's directions PDF.
The broader airport address is excluded for DMO Greven. STT Singapore 5 is the underlying
commercial host of its AI tenant. Arise's current physical-host identities scope its September
26 incident report to two existing campuses. An employer-attributed worksite listing supplies
only the North campus alias and exact address; recruitment does not establish physical status.
Broad native Google categories are disclosed, and alternative points, headquarters, developing
North 2 and EEC sites remain excluded.

All 900 prior site rows, 968 project rows and 5,012 evidence rows remain unchanged. Forty-four
evidence records are added and shared only with their intended projects. Both imported JSON
snapshots remain byte-identical. The eleven addition objects and 44 source objects retain the
final contents of six independently reviewed regional packets. The earlier five-campus preview
and all its source, action and review files remain unchanged.

Forty-two selected sources preserve exact response bytes. Two status sources retain complete
original-page tool text with explicit representation provenance and hash scopes; neither is
labelled publisher HTTP response bytes. Raw publisher material remains excluded from Git.
Unknown positional accuracy is retained. No capacity, occupancy, measured load, current
certificate validity, new commissioning date or surveyed boundary is inferred. Historical
data and unresolved holds remain unchanged.

`verified_construction_core/2026-10-29-research-hundredeleventh` adds nine sites and nine projects:
**900 sites and 968 projects in 85 countries**. Belgium enters through Penta Infra BRU01 Zellik
and LCL Brussels-North Diegem, Botswana through Digital Delta Gaborone, Costa Rica through
Navégalo Centro Colón, and Ethiopia through Wingu ETH1 Addis Ababa. The other additions are
PDG PE1 Pekanbaru and the single JC1/JC2 Cibitung campus in Indonesia, DartPoints CAE01 Columbia,
and DC BLOX MYR1 Myrtle Beach in the United States.

Eight projects record existing commercial operations. DartPoints' August 26 report identifies
physical expansion work underway; its September completion target does not establish completion.
No announced capacity is recorded as achieved. The Myrtle Beach operator's October 13 post
reports the current cable-landing campus function, while its facility page identifies commercial
colocation and supplies the exact facility coordinate. The fibre route and hosted customers do not
add separate sites.

The PDG enterprise operation report applies to PE1 and JC1. JC1 and JC2 remain one physical
campus; no independently refreshed JC2 status or completed enterprise-sale ownership transfer
is inferred. Three exact sources already used by the Bandung, Bintaro and Surabaya projects are
reused. Their existing evidence rows gain only associations with the two new PDG projects.

Digital Delta uses BoFiNet's explicit named facility visit coordinate in its historical tender,
with fresh October operating evidence. The tender's headquarters point and conflicting PeeringDB
point are excluded. Wingu ETH1 uses its exact named facility feature; the broader ICT Park point
is excluded. Navégalo's July 31 original operating statement is exactly 90 days old on October 29;
its later country-level service post and certificate validity dates do not renew that observation.
Penta's institutional tenant is hosted by a commercial campus. LCL's operator explicitly identifies
its colocated head office as the Brussels-North customer-server host, and its October 9 report
supports current physical hosting. The October opening recap does not establish a new phase.

All prior 891 site rows and 959 project rows remain unchanged. Of 4,975 existing evidence rows,
4,972 are unchanged and three gain only the two PDG project associations; every other field is
preserved. Thirty-seven evidence records are added. Both imported JSON snapshots remain
byte-identical. All 40 source objects and nine addition objects retain their independently
reviewed regional content. Historical data, holds and release inventories remain frozen.

The scoped PDG, Wingu ETH1 and LCL Brussels-North holds are resolved. Other PDG and Wingu campuses,
Navégalo Ultimapark, Stellarix Senegal, Lomé Data Centre and the other held candidates remain
excluded until their own status, identity and locator evidence is complete. Unknown positional
accuracy remains explicit; no surveyed boundary, measured load, occupancy, current certification
validity or new commissioning date is asserted.

`verified_construction_core/2026-10-29-research-hundredtenth` adds eight sites and eight projects:
**891 sites and 959 projects in 81 countries**. Ghana enters through Onix Accra and Djibouti
through Wingu's original Haramous DDC. The other additions are FPT Fornix HCM02 in Vietnam,
Tigo Villa Elisa in Paraguay, NxN NX03 Évora in Portugal, and PDG's Bandung BD1, Bintaro JB1
and Surabaya SB1 campuses in Indonesia.

Each admission has dated evidence of existing commercial operations and a precise named
facility locator. PDG's October 12 report explicitly identifies five operating enterprise
facilities; its current portfolio and historical ESG report identify the three admitted regional
campuses. Shared evidence is associated with each correct project. The announced sale remains
subject to closing and does not establish a completed ownership transfer. FPT's earlier opening
and cloud-service start dates remain historical context.

Wingu's original Haramous DDC is distinguished from the newer T07 campus. The October 28 visit
report mentions TO7 collaboration without identifying the physical campus, so it does not refresh
either facility's status. The operator-selected Haramous map and the October 20 current-operation
report support this admission. Onix's conflicting postal-address point and other headquarters or
city-centre points are excluded. Native map categories and unknown positional accuracy remain
explicit; no building boundary, measured load, occupancy or certification validity is inferred.

All prior 883 sites, 951 projects and 4,947 evidence records remain unchanged, including their
observation dates and calculated ages. Twenty-eight evidence records are added. The imported
source snapshot and identity mapping remain byte-identical. Independent reviews preserve all
regional source and action objects and verify 69 original response/metadata pairs plus 18
failure or derived artifacts. Historical datasets, holds and release inventories remain frozen.

The scoped Onix Accra, three PDG regional and Haramous holds are resolved. Onix Senegal,
Wingu T07 and other country facilities, PDG JC1/JC2 and Pekanbaru remain excluded pending their
own complete status, identity and locator reviews.

`verified_construction_core/2026-10-29-research-hundredninth` adds five sites and five projects:
**883 sites and 951 projects in 79 countries**. Pakistan enters through SKY47 Karakoram-01,
Armenia through Firebird DC-1 Hrazdan, Jordan through Aqaba Digital Hub South Beach, and Uruguay
through Google Canelones. Puntonet Epicentro Quito is the fifth addition.

SKY47, Firebird and Aqaba have dated evidence of existing operations. Epicentro and Google
Canelones have dated reports of physical construction. Each admission covers one campus;
future phases, service plans and commissioning forecasts are excluded. Aqaba's South Beach
campus is distinguished from its older downtown City Data Center. All five use exact named
map features with scoped campus identity and unknown ground accuracy.

All prior 878 sites and 4,926 evidence records are unchanged. The 946 prior projects retain
every underlying fact and observation date; their calculated evidence ages advance by one day
with the October 29 review date. Twenty-one evidence records are added, and the imported source
snapshot and identity mapping remain byte-identical. Independent reviews preserve all regional
source and action objects and verify 59 original captures plus one explicitly labelled partial
search-text capture of Canelones' September 11 municipal construction report. The latter is not
represented as original HTML. Historical datasets and release inventories remain unchanged.

Emtel Arsenal remains held for an eligible dated status report, and Kumul Cloud Infinity for
an exact physical-host identity. Their certificates, service launches and map leads do not
establish the missing admission facts.

`verified_construction_core/2026-10-28-research-hundredeighth` adds seven sites and seven projects:
**878 sites and 946 projects in 75 countries**. El Salvador enters through DataTrust,
Curaçao through Blue NAP Americas, Panama through Tigo IDC Clayton, Cameroon through
ST DIGITAL DLA01 Douala, Côte d’Ivoire through ST DIGITAL Grand-Bassam, and Zambia through
Paratus Lusaka. DCI Indonesia H1 Cibitung is the seventh addition.

All seven admissions cover existing operations. H1 is one campus encompassing its five operating
buildings. Its evidence retains the original analyst-report classification and the explicitly dated
September 23 visit by the named author. The validator applies the existing strict firsthand-statement
requirements to analyst reports as well as news reports; forecasts and ordinary analysis remain
ineligible. The other admissions use dated operator statements. Native named facility records and
operator-published maps locate the campuses, with unknown ground accuracy retained.

All 871 prior sites, 939 projects and 4,894 evidence records are unchanged. Thirty-two evidence
records are added; the imported source snapshot and identity mapping remain byte-identical.
Independent reviews pin the regional packets and combined preview. Existing release inventories
and downloadable historical assets remain unchanged. ST DIGITAL Nkok remains held for an unresolved
facility location; prospective services, future H1 buildings and historical certification context do
not establish achieved capacity or current certification.

`verified_construction_core/2026-10-28-research-hundredseventh` adds six sites and six projects:
**871 sites and 939 projects in 69 countries**. Peru enters through Gtd Lurín, and Namibia
through Paratus Armada. The other additions are Tet DC7 in Salaspils, Gtd Panamericana in
Conchalí, L&T Vyoma Chennai MAA 01 and Gtd El Poblado in Medellín.

All six admissions cover existing operations supported by dated primary evidence. MAA 01's
operational 30 MW facility is distinct from its separate 52 MW groundbreaking announcement.
Armada's two buildings form one campus. The Panamericana point comes from the named regulator
facility record; Tet DC7 uses the exact official cadastral parcel. The other points retain their
mapped facility scope and unknown ground accuracy. No headquarters or city point is substituted.

All 865 prior sites, 933 projects and 4,868 evidence records are unchanged. Twenty-six evidence
records are added; the imported source snapshot and identity mapping remain byte-identical.
Independent reviews pin regional and combined source hashes. El Poblado's operator address bridge
is explicitly linked in project evidence, and Panamericana uses the existing official-source
classification. VAN2, Surco, CTN Lilongwe and TNM Kanengo remain held for insufficient fresh status
or unresolved exact facility locations.

`verified_construction_core/2026-10-28-research-hundredsixth` adds three sites and three projects:
**865 sites and 933 projects in 67 countries**. Algeria enters through OneCloud's inaugurated
Akbou facility. Its completed status is supported by the 2 October participant report and
the sponsor's 1 October inauguration account. The operator's October pilot and planned January
2027 national rollout do not establish full commercial operations. The named map feature matches
the operator-labelled data-centre address, separately from its Algiers office and hotel event venue.

The other additions resolve earlier location holds: Hillwood Reguły service complex 3 uses an
interior point of the exact municipal project parcel, and Tecto TGRU1 uses a reviewed registration
of its municipal project plan to five surrounding road controls. Reguły remains announced while
its environmental decision procedure awaits an impact report; that is not a physical construction
pause. TGRU1 retains the operator's 3 September construction observation and planned capacity.
Neither point is a surveyed building position, and registration residuals are not absolute accuracy.

All 862 prior sites, 930 projects and 4,852 evidence records are unchanged. Sixteen evidence
records are added; the imported source snapshot and identity mapping remain byte-identical.
Independent reviews pin the final source and action hashes. Centum, Risti and the Paraguay
Iguazú proposal remain held; no city point or unproven neighbouring campus is substituted.

`verified_construction_core/2026-10-28-research-hundredfifth` adds eight sites and eight projects:
**862 sites and 930 projects in 66 countries**. It adds SK Broadband's Janghang Ilsan, Siksa
Ilsan, Yangju and Pangyo facilities; Elea POA1 in Porto Alegre; Tecto TFOR3 in Fortaleza;
Konza National Data Centre in Kenya; and the announced CGE Data Center Konin campus in Poland.

Independent reviews checked every status, location and identity before integration. The two
Ilsan facilities are six kilometres apart. Pangyo's former operator address is linked through
its completed transfer to SK Broadband. RNP's Ceará environment is hosted within TFOR3 and
does not create another site. Konza's October expansion funding supports preparation only;
the record covers existing operations confirmed in August. Konin's historical permit identifies
the exact parcel, while its September campus announcement forecasts construction in 2027.

All 854 prior sites and 922 projects are unchanged. Three reused evidence records gain links
or roles; the other evidence fields, imported source snapshot and identity mapping are preserved.
Centum, Reguły, Risti, TGRU1 and the Paraguay Iguazú AI proposal remain held for unresolved
precise locations. Weak map registrations and substation-adjacency guesses are not admissions.

`verified_construction_core/2026-10-28-research-hundredfourth` adds seven sites and seven projects:
**854 sites and 922 projects in 66 countries**. Ecuador and Serbia enter through Telconet Cloud
Center III at Guayaquil's Telcocity campus and NINET's commercial facility in Niš. The other
additions are SK Broadband's Gasan, Seocho and Bundang centres, ZONER DC Brno, and the proposed
Boreal Phase 1 near Keephills, Canada. Boreal remains announced; zoning and grid arrangements
do not establish a data-centre development permit or construction.

All seven additions received independent source, locator and identity review. NINET's 30 July
operating statement is exactly 90 days before this update. Its marker locates the explicitly
named host building, not its internal room or the whole mall as a data centre. MasterDC's
generic healthy-state calendar remains insufficient dated evidence. All prior sites, projects
and evidence rows are unchanged, and the imported source snapshot and identity mapping remain
byte-identical.

`verified_construction_core/2026-10-28-research-hundredthird` adds nine sites and nine projects:
**847 sites and 915 projects in 64 countries**. Uzbekistan enters the Atlas through DataVolt
TAS-1 at Tashkent IT Park, with power and cooling installation reported on 16 October. Its
environmental plan identifies the data-centre plot; a reviewed point is derived from that plan
and georeferenced imagery, with unknown positional accuracy and no surveyed-boundary claim.

The other additions are Digital Realty's shared SIN11/SIN12 Loyang campus, Keppel Gore Hill in
Artarmon, Hetzner's Tuusula, Falkenstein and Nuremberg campuses, Bitdeer's announced Tydal AI/HPC
conversion, and Claro's announced expansions at Triara Funza and Megacenter Medellín. Loyang's
two buildings count as one site. Gore Hill is a separate property from NEXTDC S3. The three
announced projects do not imply new sites physically under construction or completed capacity.

All 838 earlier sites, 906 projects and 4,753 evidence records remain. Status ages advance with
the review date; observation dates stay fixed. Three reused evidence records gain links to new
projects, while the imported source snapshot and identity mapping remain byte-identical.
Every regional packet received an independent review before integration; source hashes,
geometry scope, unresolved holds and review findings accompany the update.

Retention does not reverse corrections to unsupported claims. The removed Scala records stay
removed unless new primary evidence supports their identity, location and status. A withdrawal
does not assert completion or cancellation.

## 13 October 2026

- Added Edinburgh's Advanced Computing Facility CR4 extension: steel-frame observation dated
  22 September and a named campus-building map feature matched to the university's address.
- Updated Oracle Project Jupiter from a 27 May observation to the operator's 14 September
  report of building construction. The adjacent microgrid permitting case is a different scope.
- Corrected the inherited Scala source-date issues and three locations whose geometry represents
  surrounding industrial estates. Full change lists and source projections accompany the data.
- After consolidating the 231 source records, added NorthC FRA01 using its 18 September
  preparatory-work statement and the exact Frankfurt municipal building-address point for
  Mainzer Landstraße 695. The point locates the address; it is not a construction boundary.
- Refreshed the existing Frontier record from Oracle's construction media dated 8 September
  and the existing Saline Barn record from Oracle's 28 September current-work statement.
  Frontier retains its explicitly labelled county locator; neither refresh adds another site.
- The China/Japan continuation adds TECRA's Ome Takinouecho building B as permitted, using the
  September 15 approval-status report and the exact permit bridge from original DC5B to OME07.
  It adds Ome Shinmachi9-A from the July 15 building-construction report, exactly 90 days before
  this review. Both markers locate the developer's parent property, not a new building footprint.
- Adds China Telecom Guizhou B5/B6 **civil works** as completed on September 20. Equipment
  commissioning and operation remain unverified. The official campus reference is approximate,
  published to two decimal places with no datum stated.
- Adds China Telecom Shaotang as announced on September 21. Its source point identifies the
  proposed substation inside the named campus; the commencement ceremony does not establish a
  particular physical work stage. Refreshes Haidong Phase 2 construction to the September 2
  official site visit without inferring completion of any individual building.
- Adds JERA/RHAELM's Chiba development as announced on October 1, with the operator-selected
  host power-station address feature. The AI plot remains unknown. Refreshes SoftBank Tomakomai
  to August 4 from a separate dated operator article that explicitly makes its information current
  at publication; the September annual report is not used to invent a later observation.

## Candidate queue

- **United States:** Microsoft Silver Springs and Lyle Creek are resolved in the thirty-first
  update: each construction page carries a dated modification, bounded by an archived copy, so
  neither observation day is invented. Frontier's status has been refreshed; its exact campus
  locator remains unresolved, so the imported county-centre point retains its administrative
  precision. A locator replacement needs a separate reviewed geometry correction.
- **China:** the [GDS second-quarter results](https://investors.gds-services.com/index.php/news-releases/news-release-details/gds-holdings-limited-reports-second-quarter-2026-results)
  are an operator lead; aggregate construction area does not identify individual sites. Review
  the [China Mobile Beijing No.6 parcel procurement](https://ggzyfw.beijing.gov.cn/jyxxzbhxrgs/20260901/5692101.html)
  for a named proposal and location. The procurement does not itself establish development consent
  or physical work. Start with Beijing, Shanghai and Guangdong operator portfolios and local records.
  Earlier follow-up found no additions; the subsequent resolution pass admits Guizhou B5/B6 and
  Shaotang as described above. VNET's August results report June observations; the GDS Langfang
  pair still needs individual project identities.
  Beijing No6 is now admitted with a clearly labelled marker inside the broader existing campus;
  its exact C18 parcel remains unresolved, including conflicting northeast/southeast descriptions.
  China Mobile Shaoguan C/D is now admitted. Its site plan states no survey coordinate system, so
  the point rests on an inferred CGCS2000 zone checked against imagery and is labelled as a
  compiled coordinate transform; the same applies to the neighbouring Telecom and Unicom phases.
- **United Kingdom:** keep Edinburgh's CR4 extension on the existing ACF campus as its status
  changes. Kao Manchester has evidence of site preparation and electrical enabling works; confirm
  its precise site location and obtain a later primary observation than 1 July, now 104 days old.
  The operator expects building construction in 2027 and operations in 2028; those are forecasts.
- **Germany:** NorthC FRA01 is admitted. VIRTUS Wustermark still needs a newer observation of
  data-centre building works. The UVP record identifies Wustermark1 module5 backup power,
  not the whole development; its administrative bounding box is not a precise locator.
  October 7 utility evidence now attaches to Wustermark as grid context only: its June 1
  data-centre observation remains unchanged, and the 300 MW / 300 MVA source discrepancy remains.
  The current operator pages conflict on 204 versus 300 MW IT and retain inconsistent one-campus
  versus two-location descriptions, so source-specific claims remain separate.
- **Japan:** Zeus OSA1's December 2025 start predates the new-admission window. Look for later
  primary evidence of its actual status and exact campus location, including any completion or
  opening. Keep IIJ Shiroi and Tomakomai updates separate from new campuses.
  The follow-up also checked CyrusOne OSK1 and DayOne Kodaira. A lease or ceremony does not
  establish physical work; later evidence and exact phase identity remain necessary.
  SoftBank's September annual report discusses construction but does not give an exact observation
  date for those statements within its mixed reporting period; publication alone does not refresh
  Sakai's observation. Tomakomai instead has the distinct August 4 source described above.
  Ishikari Renewable Energy Data Center No.1 is now admitted with achieved August 1 operations
  and an exact campus-parcel match. Miyagi AI DC has achieved completion and a live network node,
  but only municipality-level location evidence; do not assume the Sendai power-station site.
  The October 6 Kobe tunnel announcement is a fresh lead requiring the exact leased tunnel
  segment to be tied to geometry. Hosted tenants and prospective GPU installations are not new sites.

The country packets under `sources/research-countries-2026-10-13-*` retain checked candidates,
sources and the missing fact for each hold. The Scala audit is in
`sources/research-scala-status-2026-10-13.json`. A held candidate does not count as a site.
The exact-day successor is defined in `definitions/atlas-research-2026-10-13.json` and published
as `verified_construction_core/2026-10-13-research`: 414 projects across 390 sites. Its three
actions preserve the complete consolidated source snapshot and identity mapping. Oracle's
Frontier caption date is stored as an explicit observation date; the undated containing page
retains an unknown publication date.

The China/Japan continuation is defined in `definitions/atlas-research-asia-2026-10-13.json` and
published as `verified_construction_core/2026-10-13-research-asia`: **419 projects across 395 sites**.
It adds five sites and refreshes two existing projects. Both the 231-record consolidated source
snapshot and its identity mapping remain byte-identical. Its integration review records why
Google's exact selected address features replace map viewport centres, with compiled-reference
authority and explicit parent-campus precision.

The next continuation, `definitions/atlas-research-followup-2026-10-13.json`, publishes
`verified_construction_core/2026-10-13-research-followup`: **423 projects across 399 sites**.
It adds Beijing No6/C18 (September 1 announcement), Datum FRN2 (September 4 construction),
Ishikari No.1 (August 1 operations), and NTT Munich 2 (October 7 confirmation of current operations).
Munich 2's original 2017 opening remains separate from its hosted 2026 AI Factory opening;
Portus MUC2 is a different campus. Each new marker states its campus scope and source authority.
Pure DC Brent Cross B2 advances to the September 2 piling report. Wustermark gains utility
evidence without changing status, location or capacity. The 231 original source records and
identity mapping remain byte-identical, with all earlier evidence retained.

The third continuation, `definitions/atlas-research-third-2026-10-13.json`, publishes
`verified_construction_core/2026-10-13-research-third`: **426 projects across 402 sites**.
China and Japan remain the priority, with clearly labelled campus and parent-property markers.

- China Unicom's Tianjin south-zone DC1/DC2 is one operating project, confirmed by the
  participating consultant's September 9 report and the certifier's named facility registry.
  September 9 is neither the original opening nor an inferred certification grant date.
  The named community-mapped campus point does not distinguish individual buildings;
  north-zone fit-out and its planned 108 MW do not transfer to this south-zone record.
- Kobe's former conveyor-tunnel project is announced on October 6. Its approximate marker
  comes from the D4 machine-room symbol in the city's exact leased-section map, registered
  to GSI tiles. The source symbol spans about 219 metres; image-registration residuals do
  not establish total ground accuracy. The output explicitly records a georeferenced source
  map with compiled-reference authority, not direct surveyed coordinates. The distant coastal
  marker for the full historic conveyor system is excluded.
- Aligned's Project Phoenix at Shippingport is announced on September 10. The park's
  selected map supplies a parent-property entrance point; it is not a DC building or campus
  boundary. The park's 128 Ferry Hill Road address differs from Aligned's 100 Church Lane;
  identity rests on the explicitly named park. October 8 commencement filing, reported permit
  numbers and an undated future blasting schedule do not establish an exact achieved work day.

The latest China operator packet identifies GDS's Langfang Qihan ceremony label and a VNET
Phase 3 contractor article pointer, but still lacks the remaining evidence needed for admission.
Boda Langfang Phase 1 and Qianhai No.1 have fresh operating reports and named campus markers;
their Baidu BD-09 coordinates await a verified WGS84 location bridge. Wujiang has a fresh
September 2 supervision tender but no resolved campus marker. Miyagi retains achieved
completion and network-service evidence, but its exact host property remains unresolved.
All holds, native coordinates and capture limitations are retained in the new `*-third` packets.
The 231 original source records and identity mapping remain byte-identical.

## Commercial research continuation

The published addition, `verified_construction_core/2026-10-15-research-twentyeighth`, adds
SCSK netXDC Chiba No.3 (SI3) at its Inzai campus: **436 sites and 462 projects**. The operator’s
October 1 report describes continuing operations; that date is not the inspection day or an
opening milestone. May 2022 remains the service-start month, and April 2022 the contractor’s
completion month. SI3’s 12,919-square-metre gross floor area, eight server rooms and capacity
equivalent to 1,600 racks remain facility specifications rather than occupancy or measured IT load.
The selected named SI3 map feature links the official operator campus page and is labelled as
a facility point, not a surveyed boundary.

Commercial candidates at Chindata Lingqiu, China Telecom Taihu and Wujiang, and Zeus OSA1 remain
queued. Lingqiu’s newly recovered contractor signage designs contain no georeferenced site plan;
Taihu and Wujiang need an exact named-property locator and original status-context confirmation.
OSA1’s September 30 power-allocation and completed-design report does not establish a newer
physical-construction milestone, and its property marker remains unresolved. Their research
captures and precise reopening conditions remain in the local country packets.

The following update, `verified_construction_core/2026-10-15-research-twentyninth`, refreshes
Goodman HKG10 in Tsuen Wan from the operator’s September 15 construction report. The report
describes converting an existing warehouse and forecasts first service in early 2028. It also
explains that partnership equity will predominantly fund HKG10’s mechanical and electrical
fit-out. September 15 is the report date, not a photograph date or a fit-out commencement
milestone. The prior June 30 evidence and reviewed site geometry remain intact; HKG09 and
partnership-wide capacity remain separate. Counts stay at **436 sites and 462 projects**.

New-site research continues with commercial facilities in China and Japan. Guangzhou Hengsuan
has a captured municipal energy review and exact street address, but its selected mainland map
feature still needs a documented coordinate datum or an independent property location. The
Lhasa district plans do not identify the Mobile or Unicom plots. AT TOKYO CC1 and CC3 still
need original status evidence and named-facility geometry; CC1’s corporate-office map result
is excluded. Demonstration-only and standalone university facilities are outside future additions.

The next commercial addition, `verified_construction_core/2026-10-15-research-thirtieth`, adds
Kai Shin’s Satsumasendai AI campus at Circular Park Kyushu: **437 sites and 463 projects**.
The July 18 location agreement supports announced status. The proposed cumulative 350 MW
scale, March 2033 target and roughly JPY 850 billion investment remain forecasts; the source
does not identify the capacity as IT load. The initial pilot remains context within the
commercial development. The prefecture separately identifies the proposed facility’s host
property, and the property owner’s access map selects its exact named Google feature.
That point is labelled as a parent-property marker and does not locate the proposed AI plot.
The city’s October concept allocates about 15 hectares to AI use within the 25-hectare host
property; this remains a conceptual allocation. The adjacent Karahama land and prospective
1 GW regional concept are excluded. All inherited records and earlier evidence are retained.

## 16 October 2026

Two research waves ran in parallel: eight regional lanes (United States, China, United Kingdom
and Ireland, continental Europe, Japan, India with the Middle East and Africa, other Asia-Pacific
and other Americas) and twelve wider lanes (Africa, eastern Europe, Korea and Taiwan, Mexico and
Central America, the Middle East, Russia and Central Asia, Southeast Asia, sovereign programmes,
and sweeps of hyperscaler, neocloud and investor disclosures and US permit records). A synthesis
per wave rehashed every relied-on capture, re-read each decisive status statement, recomputed the
locators and screened every candidate against the full Atlas and the other wave.

`verified_construction_core/2026-10-16-research-thirtyfirst` publishes the result:
**516 sites and 543 projects in 60 countries**. It adds 79 sites and 80 projects, refreshes 18
projects and attaches context to 6. The six new countries are the Democratic Republic of the
Congo, Uganda, Mozambique, Angola, Tanzania and Taiwan, and the first Chilean records come from
the national environmental assessment register. New South Wales planning records add eleven
consented or proposed developments, and Texas building registrations add seven announced
buildings in the Austin and Dallas areas and the Rio Grande Valley.

The update is dated 16 October because several observations leave the 90-day window after
18 October. Galaxy Helios Phase II was proposed by both waves from the same letter; one action
is kept. Firmus Bell Bay's planning permit was granted, but a lodged appeal means it has not taken
effect, so the project is announced until the tribunal decides. Microsoft Vaughan records
completed building construction only. Page modification dates, inferred datums and inferential
parcel links are disclosed in the records that rely on them.

The 461 candidates reviewed but not admitted are listed with their reasons and reopening
conditions in
[`sources/research-countries-2026-10-16-thirtyfirst-holds.json`](../sources/research-countries-2026-10-16-thirtyfirst-holds.json).
They include Raxio Ethiopia and Côte d'Ivoire (portfolio statements only), Global Switch London
and AdaniConneX Chennai (no present-tense operating statement), a second Soluna Kati project and
locator corrections for existing records, which the update format cannot yet express.

## 19 October 2026

The 17 October research wave ran fourteen lanes at once and was interrupted before any lane was
synthesised; its captures remain in the local country packets. Work resumes one lane at a time,
starting with the northern United States.

`verified_construction_core/2026-10-19-research-thirtysecond` adds Sabey's SDC Umatilla campus in
Northeast Oregon: **517 sites and 544 projects**. The 16 October update held it for want of a
locator. Umatilla County's tax-lot service now supplies one: tax lot 5N28130000200 at 31266
Wanapa Rd, 55.7 acres, owned by SDC Umatilla I LLC in care of Sabey Corporation. Sabey's
22 July release reports the first steel rising after a 15 July Going Vertical ceremony, so the
project is under construction as of the release date; the ceremony day itself is outside the
90-day window. The status is not carried forward into completion or operation.

`verified_construction_core/2026-10-19-research-thirtythird` adds the proposed Carbon Node East
campus in Nesquehoning, Carbon County, Pennsylvania: **518 sites and 545 projects**. On
19 August the state Department of Environmental Protection announced a public meeting and hearing
on its pending water-encroachment and stormwater permit applications, which establishes the
announced project. Every permit is still pending, so no consent, site work or construction is
asserted. The point is the centroid of the two county parcels owned by Carbon Node East Property
LLC on Industrial Road. No capacity is published.

## 22 October 2026

The 17 October wave resumed on 22 October, after a session limit stopped eleven of its fourteen
lanes; the three finished lanes were reused and every date was re-checked against the new
window. A synthesis per wave (east: China, Japan, India and Asia-Pacific holds; west: the United
States, the United Kingdom and Ireland, Germany and its neighbours, the rest of Europe, Latin
America and western holds) rehashed the captures, re-read each decisive statement, recomputed
every new locator and screened against the full Atlas and the other wave.

`verified_construction_core/2026-10-22-research-thirtyfourth` publishes the result:
**542 sites and 575 projects in 61 countries**. It adds 24 sites and 30 projects, refreshes 14
projects and attaches context to one. Colombia is new, with Equinix BG2 in Bogotá. Zhongwei's
planning permits add China Mobile and China Unicom data-centre buildings in Ningxia; their points
are substation centres from environmental reports that state no datum and were checked against
imagery. German records add Liederbach, Hofheim, Bedburg and Trebbin; French, Spanish and Dutch
records add Blyes, Petit-Landau, two Zaragoza campuses and Alphen aan den Rijn. Texas building
registrations, county records and operator releases add Edged Fort Worth, Project Longhorn,
Google's GreenPoint campus in Columbia County, Georgia, Aligned Pataskala and Yondr Allegro in
Loudoun. New projects at existing sites include Soluna Kati 1, the Meta Eagle Mountain expansion,
Telehouse West 2, Key Point Vladivostok's second phase and Digital Realty Garland DFW39.

GreenPoint is announced: the county schedules blasting but names no completed work stage. Trebbin
is announced because its permits have no published authority, date or reference. Project
Longhorn's parcel matches the registration's owner, a private individual who is not named here.
China East and Japan West admitted nothing: regional hosts were unreachable or blocked, map routes
are robots-disallowed, and the session's web-search budget was exhausted. The 389 candidates not
admitted are listed with their reasons and reopening conditions in
[`sources/research-countries-2026-10-22-thirtyfourth-holds.json`](../sources/research-countries-2026-10-22-thirtyfourth-holds.json).

## Continuous additions

From 22 October 2026 sites are added continuously: researchers each work a narrow beat, an independent verifier re-checks every find against its captures, the rules and the current data, and each batch of verified finds is published as its own dated update.

`verified_construction_core/2026-10-22-research-thirtyfifth`: **543 sites and 576 projects in 61 countries**. Adds Tritax Manor Farm Data Centre, Slough - 107 MW Phase 1 (appeal APP/J0350/W/25/3366043).

`verified_construction_core/2026-10-22-research-thirtysixth`: **549 sites and 582 projects in 61 countries**. Adds CloudHQ Project Asahi Technology Campus — planned data-centre buildings at BIG HOP Garden Mall Inzai; Colovore Alliance Data Center — planned building; Compass DFW III Building 8 — interior/tenant fit-out; CyrusOne DFW8 interior fit-out (data halls and generator yard); Bogle Drive Data Center Facility — two two-storey data centre buildings (site plan SP-2024-00038, 14901 Bogle Dr); ADP Appomattox Data Hub — proposed data center facilities (AVAIO Project Hercules, tax parcel 63 A 80).

`verified_construction_core/2026-10-22-research-thirtyseventh`: **551 sites and 584 projects in 61 countries**. Adds Colovore RNO01 — first data center; Aligned PHX-05 Data Center — core and shell.

`verified_construction_core/2026-10-22-research-thirtyeighth`: **553 sites and 586 projects in 61 countries**. Adds GDS (Wanguo Data) Zhongwei Integrated Green Advanced Demonstration Data Center Industrial Park — A-Zone Phase 1; Volcano Engine Ningxia Zhongwei Xuanhe Compute Centre — Phase 1 (C1/C2 Super-Core Buildings).

`verified_construction_core/2026-10-22-research-thirtyninth`: **561 sites and 594 projects in 61 countries**. Adds Gießen Katzenfeld — planned data centre in the Sondergebiet Rechenzentrum; Portus IPHH4 — two data-centre buildings (Baugenehmigung M-BP-2262-2025); R44 Vision DC data centre — proposed development with 111.8 MW emergency-power plant; Amazon Data Services Ireland Clonshaugh data storage facility — existing Buildings W, X and Y; Microsoft Huntstown Data Centre Campus — data hall Buildings A and B; Pulsant Birmingham WM-1 - existing data centre operations; CX Technology Campus - proposed eight-building data centre campus (planning permission in principle application, 29 September 2026); Sembcorp Wilton International Data Centre - data centre campus (Redcar and Cleveland R/2026/0337/FFM).

`verified_construction_core/2026-10-22-research-fortieth`: **566 sites and 599 projects in 61 countries**. Adds AtlasEdge STR001 Stuttgart — operating data centre; AtlasEdge LEV002 — new data centre adjacent to LEV001; Polarise Amberg (Unterallgäu) AI Factory — conversion of the former Wertachtal transmitter building; Statesboro Burkhalter Road proposed data center (4AM Development, RZ 26-07-05); QTS Bessemer data center campus (Project Marvel) - site preparation. Refreshes Digi Power X Columbiana Purpose-Built Flagship Vertical Build (under construction).

`verified_construction_core/2026-10-22-research-fortyfirst`: **572 sites and 605 projects in 61 countries**. Adds SenseTime Lingang AIDC — Phase 2; Project Cannoli — proposed Google data center campus (Buildings 1-3, network service building and office); J5 LLC hyperscale data center campus — planned facility on 607.7 acres at Farrington and Washington roads; Project Bedrock — 54,070 sq ft data center building (Major Site Plan, Resolution 2026-209, 5890 Carmen Avenue); Monticello Tech — proposed ~3 million sq ft data center technology campus (DCPUD rezoning, CUP and preliminary plat, PC File 2026.34); Horizon 1 Kearney data center — Conditional Use Permit 2026-04 (Ordinance No. 8823), Lot 1 Tech One Third and Lot 1 Tech One Fifth Subdivisions. Refreshes China Telecom Lingang Information Park Phase 2.1 (shell); Sakura Ishikari Data Center Existing Operations (operational).

`verified_construction_core/2026-10-22-research-fortysecond`: **577 sites and 610 projects in 61 countries**. Adds NDC Paris 1 — 7 MW IT data centre (permit PC 078 640 24 V1008); NDC Noyal (Rennes) — existing 3 MW IT proximity data centre operations; Telehouse TH3 Paris Magny — campus data-centre operations (23 MW available after the new 3 MW AI module); Project Thunderbird West Campus — proposed data center on the western tract (rezoning A to I-3); OKC2 — GPU computing data center with on-site gas-engine power (proposed new facility). Refreshes IIJ Matsue Existing Operations (operational).

`verified_construction_core/2026-10-23-research-fortythird`: **580 sites and 613 projects in 61 countries**. Adds Data Center Nostrum Evergreen (DC Badajoz) - planned data centre with 300 MW grid access; Meta Fort Worth Data Center — operating campus; Apple Prineville Data Center Campus — existing operations. Refreshes Start Campus SINES data center campus (partially operational); Crusoe and Tallgrass AI data center campus near Cheyenne (Project Jade) (permitted).

`verified_construction_core/2026-10-23-research-fortyfourth`: **594 sites and 629 projects in 63 countries**. Adds STT Navi Mumbai — proposed further data-centre expansion (SEAC-2 statement 593234); Digital Edge BOM1; Digital Edge BOM3; Data Center Edificio A and Edificio B — proposed two-building data-centre campus (MASE ID_VIP 13213 / 14760); Data Center MIL03 — proposed single-building data centre (MASE ID_VIP 10873); MIL07 — proposed 12 MW IT data centre replacing an existing industrial building (Data Center Stack Campus Siziano VIA, ID_VIP 14473); LuxConnect Bettembourg — existing DC 1.1, DC 1.2 and DC 1.3 data-centre operations; LuxConnect DC 2 Bissen — existing data-centre operations; NorthC Münchenstein (Basel) 3 — planned AI data centre on the uptownBasel campus; Pure DC SJK01 Phase 1 — three data-centre buildings (Seinäjoki permit 3024006057, Flinkinsuora 3); EcoDataCenter Smedjebacken — third data-centre campus (option on about 51.6 ha of Västansjö 2:7); ecoDC Hoa Lac (Evolution VN01) — operating data centre; GSA01 Data Centre — operating 25 MW data centre; The HIVE Hybrid Data Center — operating data centre; WhiteFiber NC-1 — initial 40 MW colocation phase (phased delivery and commissioning); Keel Moses Lake — HPC/AI data center build on the former Bitfarms 18 MW mining site. Refreshes Bulk N01 Current New Facility Construction (under construction); Monarch Point Pleasant Current Site Preparation (under construction).

`verified_construction_core/2026-10-23-research-fortyfifth`: **596 sites and 631 projects in 63 countries**. Adds CtrlS Hyderabad Financial District datacenter — existing operations (operator-mapped facility, DC2 or DC3); CtrlS Bengaluru Datacenter — existing operations. Refreshes Sify Chennai 02 data center campus, Siruseri (partially operational).

`verified_construction_core/2026-10-23-research-fortysixth`: **601 sites and 636 projects in 63 countries**. Adds Beyond.pl Data Center Campus — existing operations (Data Center 2 and AI Factory); Alter GPU Center Stargard — data processing centre building (building permit 785/2026); SUNeVision MEGA-i — operating carrier-neutral connectivity-hub data centre; SUNeVision MEGA Two — operating data centre; SUNeVision MEGA Gateway — operating data centre. Refreshes DataVolt Oxagon AI data centre campus (NEOM) (under construction).

`verified_construction_core/2026-10-23-research-fortyseventh`: **602 sites and 637 projects in 63 countries**. Adds Digital Realty Athens Campus — ATH1, ATH2 and ATH3 data-centre operations.

`verified_construction_core/2026-10-23-research-fortyeighth`: **604 sites and 640 projects in 63 countries**. Adds Cologix MTL8 — existing data-centre operations; Cologix VAN4 — existing data-centre operations; Microsoft Vaughan — second phase (second datacentre building).

`verified_construction_core/2026-10-23-research-fortyninth`: **609 sites and 645 projects in 63 countries**. Adds 192 Narellan Road Data Centre (Project Genesis) — proposed 100 MW two-building data centre (SSD-150514738); Road 1 Data Centre — approved 49 MW data centre (SSD-80814238); ODATA DC SP01 — existing data centre operations; ODATA DC SP02 — existing data centre operations; ODATA DC RJ01 — existing data centre operations. Refreshes NEXTDC S4 Initial Development (under construction).

`verified_construction_core/2026-10-23-research-fiftieth`: **615 sites and 651 projects in 63 countries**. Adds iXAfrica NBOX1 — existing campus operations; Teraco Isando Campus — JB1 East and West, JB3 and JB5 data-centre operations; Teraco CT2 Brackenfell — existing data-centre operations; ODATA DC QR03 — existing campus data-centre operations; ODATA DC QR01 — existing data-centre operations; ODATA DC QR02 — existing data-centre operations.

`verified_construction_core/2026-10-23-research-fiftyfirst`: **618 sites and 654 projects in 63 countries**. Adds AirTrunk SYD2 Sydney North — existing hyperscale campus operations (1 Sirius Road); MIL08A — planned 20 MW IT data-centre building on the MIL08 campus (Data Center Stack Campus Siziano VIA, ID_VIP 14473); ML10x (formerly ML10 and ML11) — proposed single-building data centre with 32 standby generators (VIA ID_VIP 14381).

`verified_construction_core/2026-10-23-research-fiftysecond`: **626 sites and 663 projects in 63 countries**. Adds GDS (Wanguo Data) Zhongwei Integrated Green Advanced Demonstration Data Center Industrial Park — A-Zone Phase 2; Zhonglian Zero-Carbon Intelligent Computing (Xuanhe) Industrial Park — Park Development (A-Zone and B-Zone, Data-Centre Buildings 1#–8#); CIDC Zhongwei Green Intelligent Computing Industrial Base (Xuanhe) — Phases 1–2 Development; ODATA DC BG01 — existing data-centre operations; ODATA DC ST01 — existing data-centre operations; ODATA DC ST02 — existing data-centre operations; Digital Realty DFW44 — data hall 4 shell addition (Project Gold Phase 2); EdgeConneX EDCAUS13 — planned 729,537 sq ft data center building (6682 FM 535); QTS DFW1-DC1 data hall 1.2 fit-out (Project Atlas).

`verified_construction_core/2026-10-23-research-fiftythird`: **632 sites and 669 projects in 63 countries**. Adds Telehouse Frankfurt Building N — new 3.6 MW IT data centre; VIRTUS Saunderton Campus - LONDON15 to LONDON18 (four data centres, 78 MW IT planned); Graven Hill D1 Data Centre Campus - eight data-centre units (Cherwell reserved matters 25/03310/REM); Cologix ASH2 — two-storey data centre under construction (21673 Beaumeade Circle); DataBank Ashburn Campus — existing IAD1 and IAD3 data-centre operations; QTS Ashburn 1 DC2 — data centre under construction (22280 Randolph Drive).

`verified_construction_core/2026-10-23-research-fiftyfourth`: **632 sites and 669 projects in 63 countries**. Refreshes dataR Rellingen Current Construction (under construction).

`verified_construction_core/2026-10-23-research-fiftyfifth`: **633 sites and 671 projects in 63 countries**. Adds (仮称)江東区千石三丁目計画 — planned five-storey data-centre building, Sengoku 3-chome, Koto; SCSK netXDC Chiba Center (SI1) and Chiba No.2 Center (SI2) Existing Operations.

`verified_construction_core/2026-10-23-research-fiftysixth`: **639 sites and 679 projects in 63 countries**. Adds BONC Horinger Intelligent Computing Centre — existing operations; China Mobile Hohhot Data Center — existing intelligent computing centre operations; Echelon DUB10 — operating data-centre installation (Energy Centre and data centre buildings; build-out continuing); Microsoft Dublin Data Center Campus — existing operations of DUB6, DUB7, DUB8, DUB9, DUB10, DUB12 and DUB13 (EPA IE licence P1191-01); EdgeConneX EDCDUB04 and EDCDUB05 data centres with ESSDUB97 energy centre (EPA IE licence P1204-01); Colovore RNO01 — second data center; 1G Servers LaSalle Data Center — data-center remodel (City of Phoenix permit 26000895); NV LAS NAP 17 & 18 site — single-storey closed-loop water-cooled data center (Clark County permit BD24-61043).

`verified_construction_core/2026-10-23-research-fiftyseventh`: **642 sites and 682 projects in 63 countries**. Adds Cologix JAX2 — existing data-centre operations; Cologix JAX1 — existing data-centre and meet-me-room operations; QTS Suwanee campus — existing data-centre campus operations (DC1 and DC2).

`verified_construction_core/2026-10-23-research-fiftyeighth`: **645 sites and 686 projects in 63 countries**. Adds China Telecom Innovation Incubation (South) Base — AIDC computing infrastructure in Buildings A1, A3 and A4; Keli Xinneng Efficient Low-Carbon Intelligent Computing Centre — Data-Centre Building 2#, floors 1-3; Pazhou Suangu Xinyue Intelligent Computing Center — Building 2 fit-out; QTS Cambois Phase 2 - two data centre buildings (Northumberland reserved matters 26/03028/REM). Refreshes Microsoft Skelton Grange datacentre campus, Leeds (announced). Attaches context to 1 existing project(s).

`verified_construction_core/2026-10-23-research-fiftyninth`: **645 sites and 686 projects in 63 countries**. Refreshes KDDI Osaka Sakai Existing Operations (operational); Ishikari Renewable Energy Data Center No.1 (operational).

`verified_construction_core/2026-10-23-research-sixtieth`: **650 sites and 692 projects in 63 countries**. Adds AtlasEdge DUS001 Düsseldorf — operating data centre; noris network München Ost (MUC5) — existing data-centre operations; AtlasEdge LEV001 — operating data centre; Google New Albany — existing data-centre campus operations; HJS — new 189,378 sq ft data building (2565 Harrison Road); DataBank Orangeburg LGA3 — existing data-centre operations.

`verified_construction_core/2026-10-23-research-sixtyfirst`: **653 sites and 695 projects in 63 countries**. Adds TierPoint Little Rock (LIT) — existing data-centre and colocation operations; TierPoint Tulsa - Archer (TUL) — existing data-centre and colocation operations; TierPoint Tulsa - State Farm (TL2) — existing data-centre and colocation operations.

`verified_construction_core/2026-10-26-research-sixtyfifth`: **667 sites and 709 projects in 63 countries**. Adds Edged Kansas City — data-center building (final certificate of occupancy CICO-2026-00896, 3500 N Arlington Ave); TierPoint St. Louis - Olive (SLO) — existing data-centre and colocation operations; TierPoint Chicago (Polk St.) — existing data-centre and colocation operations.

`verified_construction_core/2026-10-26-research-sixtysixth`: **675 sites and 717 projects in 63 countries**. Adds Global Switch Paris — existing data-centre operations; Paris Digital Park — PAR8, PAR9, PAR10 and PAR11 data-centre operations; Rovaltain Sesterce Campus — proposed 40 MW AI supercomputer campus (permit PC 026 004 25 00020, implementation suspended); Data Tank Nordic Utajärvi — four-building data-centre campus (permit 26-0014-RL, Prosessitie); Lahti Kujala data centre (ecogrid.energy / Peab) — planned data centre at Vartiokallionkatu 2; Keppel DC Singapore 1 — existing colocation data-centre operations; Keppel DC Singapore 5 — existing colocation data-centre operations; DC1 — existing single-tenant data-centre operations. Refreshes Bulk DK01 Current New Building Construction (under construction).

`verified_construction_core/2026-10-26-research-sixtyseventh`: **676 sites and 719 projects in 63 countries**. Adds Applied Digital Jamestown — 106 MW data-center hosting facility, existing operations (APLD Hosting LLC); Applied Digital Ellendale 180 MW data-center hosting facility — existing operations.

`verified_construction_core/2026-10-26-research-sixtyeighth`: **684 sites and 728 projects in 63 countries**. Adds AWS PHX065 — two single-storey data-centre buildings under construction (Mesa permits PMT24-15709 and PMT25-13554); Google Mesa Red Hawk — Phase 3 (PH03) data hall building; Digital Realty Astra North Phase One (Project Jayhawk) — proposed two-storey 450,000 sq ft data center with private and Evergy substations; DataBank MSP2 — existing data-centre and carrier-hotel operations; Digital Realty ATL13 — existing data-centre and interconnection-hub operations; Project Delta — proposed data center campus (conditional rezoning R-A to M-2-CZ, about 1,848.74 acres); Switch The Keep 2 Campus (Keep 2.0) — data-center campus under construction; DataBank ATL2 and ATL3 — existing West End data-centre operations; Equinix HO1 — conversion of an interior storage room to additional data hall space (TABS2027004299). Refreshes Meta Mesa Data Center (expansion).

`verified_construction_core/2026-10-26-research-sixtyninth`: **691 sites and 737 projects in 63 countries**. Adds VNET Ulanqab Zero-Carbon Computing Center — building A1 mechanical, electrical and fit-out works; DataBank LAS1 — existing data-centre operations; DataBank Granite Point Campus — existing SLC2–SLC6 data-centre operations; NV LAS NAP 17 — single-storey closed-loop water-cooled data center with office (Clark County permit BD25-00549); Google Mayes County (Pryor) — existing data-centre campus operations; Google Muskogee County (Acacia House) — new data-centre campus in development (Acacia Facility, DEQ permit application 2026-0090-C); Potomac Church Data Center — Building 1 (complete and occupied); Accokeek Center — proposed two-building 590,000 sq ft data center campus (rezoning RC24155981); Northeast Creek Technology Campus 2 — proposed campus phase (major site plan SP20-2026, tax parcel 58-30).

`verified_construction_core/2026-10-26-research-seventieth`: **696 sites and 742 projects in 63 countries**. Adds Silverdale Road data centre, Hayes - new data centre building with emergency generator (Hillingdon 49261/APP/2024/2904); Charlton data centre proposal - 100,000 sq m GEA data centre with ancillary offices and substations (Royal Greenwich EIA scoping 26/2370/EIA); DataBank PIT2 Summit Park Data Center — existing data-centre operations; TierPoint Allentown - TekPark (TEK) — existing data-centre and colocation operations (Building 4); TierPoint Valley Forge — existing data-centre and colocation operations. Refreshes Telehouse West 2 (TW2) Data Centre (permitted).

`verified_construction_core/2026-10-26-research-seventyfirst`: **708 sites and 754 projects in 63 countries**. Adds Rechenzentrum Alteno — planned hyperscale data centre (B-Plan Nr. 04.1.02, Industriegebiet Alteno); MIL05 — planned 60 MW IT two-building data-centre campus (MIL05A and MIL05B; VIA decree DM 411/2026, ID_VIP 13497); MIL06 — second datacenter building (north building) with emergency generators (VIA decree DM 633/2026, ID_VIP 10891); Data Center D — conversion of an existing building into a data centre with 30 emergency generators (campus expansion, VIA decree DM 592/2025); Crag Digital Avoca DUB20 — three ICT facility (data centre) buildings with 60 emergency generators (Wicklow 23/72 as amended by 25/60806; EPA IE licence application P1240-01); SDC-EN Meath I — four two-storey data storage buildings DC1-DC4 (An Bord Pleanála ABP-307546-20 / Meath RA191593; EPA IE licence application P1239-01); DataBank Centennial Campus — existing DEN2 and DEN5 data-centre operations; DataBank DEN1 — existing data-centre operations; DataBank DEN3 — existing carrier-hotel data-centre operations; 934 Central Data Center — proposed 384-foot structure with ground-floor retail and a data center (development plan CD-CPC-2026-00074, Ordinance No. 260870); TierPoint Milwaukee (MKE) — existing data-centre and colocation operations; TierPoint Sioux Falls - East (SFE) — existing data-centre and colocation operations.

`verified_construction_core/2026-10-26-research-seventysecond`: **713 sites and 759 projects in 63 countries**. Adds Data4 ATH01 - HERMES DC01 — completed first-phase data-centre spaces (part of building K1, with gatehouse and HEDNO substation); Green Birr — planned data-centre campus on the 25 ha Areal Grossacher und Grändel; NorthC Genf — planned 4.5 MW high-performance data centre in The Hive technology park; NorthC Biel (Bern) — existing data-centre operations; Data centre "Veronikas" — office building with data centre (building permit BIS-BV-4.1-2026-3712). Refreshes CRA Prague Gateway DC Current Campus Build (under construction); Telia New Vilnius Data Center (under construction); Greenergy Hüüru Data-Hall Expansion (under construction).

`verified_construction_core/2026-10-26-research-seventythird`: **716 sites and 762 projects in 63 countries**. Adds Envision Ulanqab Zero-Carbon AI Computing Industrial Park — Phase 1; CIDC Jing-Meng Green Computing Industrial Park — D-Zone Development; China Telecom Cloud Computing Inner Mongolia Information Park — existing data-centre operations.

`verified_construction_core/2026-10-26-research-seventyfourth`: **718 sites and 764 projects in 63 countries**. Adds Digital Realty HKG11 (Kin Chuen) — existing data-centre operations; Digital Realty HKG10 (Digital TKO) — existing data-centre operations. Refreshes Boda Langfang No. 2 Phase 1 (operational).

`verified_construction_core/2026-10-26-research-seventyfifth`: **720 sites and 766 projects in 63 countries**. Adds ESR－CHQ南港データセンターOS2 — planned second-phase data-centre building, Cosmosquare campus; Colt Inzai Data Centre 4 (Keppel Tokyo Data Centre 3) — existing hyperscale data-centre operations. Refreshes IIJ Shiroi Existing Operations (Phases 1 and 2) (operational).

`verified_construction_core/2026-10-26-research-seventysixth`: **721 sites and 768 projects in 63 countries**. Adds CtrlS Chennai Datacenter Park — existing operations (two-building park); Equinix BG2 Bogotá — Phase 1 (first 550 cabinets), existing data-centre operations. Refreshes Sify Noida 02 data center campus (partially operational).

`verified_construction_core/2026-10-26-research-seventyseventh`: **731 sites and 778 projects in 63 countries**. Adds Mars Road Data Centre — proposed 140 MW data centre (SSD-108835458); Telehouse 151 Front Street West — existing carrier-hotel data-centre operations; Telehouse 250 Front Street West — existing data-centre operations; Telehouse 905 King Street West — existing data-centre operations; Crossroads Technology Campus — proposed seven-building data center campus (special use permit SUP26-0003); Project Skye / Upper Magnolia Green — approved future Google data center site (rezoning 25SN1038, Tract A); Project Loch / Watkins Centre — approved future Google data center site (rezoning 25SN1040); Cross Mill Center — two proposed data center buildings (site plan EPLAN-2026-0140); Madera Farm — proposed data center campus with electric substations (SUP2027-00002 / REZ2025-00007); Gardner Property — proposed data center buildings and electric substation (SUP2027-00008 / REZ2023-00018). Refreshes CDC Eastern Creek EC5 Current Build (operational); CDC Eastern Creek EC6 Current Build (operational).

`verified_construction_core/2026-10-26-research-seventyeighth`: **737 sites and 789 projects in 63 countries**. Adds Compass El Mirage (PHX2) — 108 MW data-centre campus under development; Pure DC Brent Cross LON01 B1 — existing data-centre operations (Building 1, 20 MW, four data halls); ODATA DC SP03 — existing dedicated data centre operations; ODATA DC SP04 — existing data-centre operations (excluding the Phase 2 expansion); Bitter Blue Building 2 (TABS Building B) — new two-storey single-tenant data center (City of San Antonio permit COM-BLG-PMT26-40200489); EdgeConneX EDCAUS14 — planned 729,537 sq ft data center building (6682 FM 535); Edged Fort Worth Project Outpost Building 1 — 488,770 sq ft data-centre cold dark shell (permit PB26-06984); Compass DFW III Building 9 — interior/tenant fit-out; CyrusOne Mesa PHX20 — Shell Building 1, two-storey 243,332 sq ft data hall building under construction (Mesa permit PMT25-13240); NTT Phoenix (Mesa) PH5 — Building 3, two-storey 225,606 sq ft data center under construction (Mesa permit PMT24-17530); EdgeConneX PHX12 — 296,800 sq ft core-and-shell data center building under construction (Mesa permit PMT25-22027). Refreshes CDC Beard BE1 Current Data Center Build (operational); CDC Laverton Current Build (under construction); CDC Maddington Current Build (shell); AWS Lake Anna Technology Campus (under construction); QTS and Lancium Hall County data center campus (site preparation); EdgeCore AS02 Data Center (under construction).

`verified_construction_core/2026-10-26-research-seventyninth`: **741 sites and 793 projects in 63 countries**. Adds TADG ATL02 / Ellenwood — proposed data center (EPD proposed air permit, application 30104); DataBank Lithia Springs Campus — ATL5 and ATL6 campus under construction; Vantage - Stacks Rd — one-building data center with power substation (land cleared); Texas Critical Data Centers (TCDC) Phase 1 — planned AI data-centre phase of about 200 MW (20-year Vistra PPA). Refreshes Google Armstrong County data center campus (Crusoe Goodnight) (under construction).

`verified_construction_core/2026-10-26-research-eightieth`: **745 sites and 797 projects in 63 countries**. Adds Building CLB4 — 288,000 sq ft alteration works (Columbus permit ALTC2502418, final inspection approved); Stack — new 332,089 sq ft data building (7340 Souder Road); Farmington Technology Park — proposed Tract data-center campus (PUD-1, Ordinance 2024-12; 1st Addition Lot 1 and future 2nd Addition); TierPoint Omaha - Bellevue (BEL) — existing data-centre and colocation operations.

`verified_construction_core/2026-10-26-research-eightyfirst`: **751 sites and 803 projects in 63 countries**. Adds Microsoft EKI Campus - proposed data center (IDEM new-source construction and FESOP application F 141-50527-00655); Equinix CH5 - Electrical Room L build-out (Elk Grove Village permit B26-0931); TierPoint Lehigh Valley (LVQ) — existing data-centre and colocation operations; TierPoint Philadelphia (PHI) — existing data-centre and colocation operations; TierPoint Bethlehem (BET) — existing data-centre and colocation operations (Suite 130); Project Flex — proposed data center campus (final site plan under review). Refreshes Meta DeKalb Data Center (partially operational); Vantage Lighthouse Port Washington Current Campus Build (under construction).

`verified_construction_core/2026-10-26-research-eightysecond`: **752 sites and 804 projects in 63 countries**. Adds DC BLOX Huntsville — existing Tier III colocation data-centre operations. Refreshes Nebius Birmingham AI factory (Lakeshore Parkway) (announced). Attaches context to 1 existing project(s).

`verified_construction_core/2026-10-26-research-eightythird`: **759 sites and 811 projects in 63 countries**. Adds Novva Colorado Springs — existing data-centre operations; Lunavi Cheyenne Data Center — existing data-centre operations; Compass Datacenters CLT I — proposed greenfield data-center facility (NC DAQ air-permit application 4900350.26A); TierPoint Raleigh - RTP — existing data-centre and colocation operations; TierPoint Nashville (NSH) — existing data-centre and colocation operations; Shenandoah Computing LLC — proposed five-building data-processing facility (MoDNR air construction permit application 2025-08-034); TierPoint St. Louis - Millpark (SLM) — existing data-centre and colocation operations.

`verified_construction_core/2026-10-27-research-eightyfourth`: **763 sites and 815 projects in 63 countries**. Adds Equinix SV12x — data-hall fit-outs (San Jose building permits 2024-108710-CI, 2026-141003-CI and 2026-140996-CI); DataBank SFO1 — existing data-centre operations; Colovore SJC01 and SJC02 — existing data-centre operations; STACK POR03 — existing data-centre operations (72 MW operational critical capacity).

`verified_construction_core/2026-10-27-research-eightyfifth`: **765 sites and 817 projects in 63 countries**. Adds Novva Utah flagship campus — existing data-centre operations; DataBank SLC1 — existing downtown data-centre and carrier-hotel operations.

`verified_construction_core/2026-10-27-research-eightysixth`: **767 sites and 820 projects in 63 countries**. Adds Huawei Cloud Horinger Yungu West Zone Phase 1 — second-batch works (2# data-centre machine-room building and 2# generator platform); Agricultural Bank of China Horinger Data Center — newly commissioned data-centre operations; China Mobile Hohhot Data Center — B02 machine building operations.

`verified_construction_core/2026-10-27-research-eightyseventh`: **770 sites and 823 projects in 63 countries**. Adds Keswick data centre, Ipswich Road - proposed data centre with substations and backup generators (South Norfolk 2026/2957); Vantage LHR21 (London II) - six-storey data centre under construction and commissioning (EA permit EPR/VP3225SC); Vantage LHR11/12 (London I) - two-building data centre campus under construction (EA permit EPR/YP3329SB).

`verified_construction_core/2026-10-27-research-eightyeighth`: **770 sites and 826 projects in 63 countries**. Adds Microsoft Dublin Data Center Campus — operating DUB14 and DUB15 installation with the Central Administration Building (EPA IE licence P1187-01; DUB15 build-out not asserted complete); Microsoft Dublin Data Center Campus — existing operations of DB3, DB4 and DB5 (EPA IE licence P1190-01); EdgeConneX Dublin campus — existing DUB01 and DUB02 data centres east of the R120 (operating).

`verified_construction_core/2026-10-27-research-eightyninth`: **776 sites and 833 projects in 63 countries**. Adds Keppel DC Singapore 2 — existing colocation data-centre operations; Keppel DC Singapore 3 — existing colocation data-centre operations; Keppel DC Singapore 4 — existing colocation data-centre operations; Digital Realty Zurich Glattbrugg Campus — existing ZUR1, ZUR2 and ZUR3 data-centre operations; Teraco JB2 Bredell — existing data-centre operations; Teraco JB4 Bredell — existing data-centre operations (2022 build and 2025 expansion); Teraco DB1 Durban — existing data-centre operations. Refreshes Digital Realty VIE13 Phase 1 Current Data Center Build (under construction); FlexBase New Technology Centre Current Build (under construction); Microsoft Zaragoza (Puerto Venecia) datacenter campus (announced); Microsoft La Muela datacenter campus (Aragón) (announced); Microsoft Villamayor de Gállego datacenter campus (Aragón) (announced).

`verified_construction_core/2026-10-27-research-ninetieth`: **776 sites and 834 projects in 63 countries**. Adds Microsoft Kirkkonummi Second Datacenter Building. Refreshes Microsoft Kirkkonummi First Datacenter Building (under construction); Hyperco Loviisa Current Data Center Development (under construction).

`verified_construction_core/2026-10-27-research-ninetyfirst`: **792 sites and 851 projects in 63 countries**. Adds Cologix MTL10 — existing data-centre operations; Cologix MTL9 — existing data-centre operations; Cologix TOR4 (Building B) — existing data-centre operations; LLE01 — planned campus of four data-centre buildings (A-D, 264 MW IT) on the former Stora Enso mill site; PAR03 — planned 72 MW IT data centre (SNC DATA SERRES, Goodman France) replacing the former MDS logistics site; PN2 DC5 — planned 30 MW IT data centre replacing a 1981 logistics warehouse (SCI Prologis France CLIV); Project Cinco — hyperscale data center campus under construction (first development phase); Project Pirate — proposed data center campus on about 280 acres (announced September 2026); Pemberton Data Center — approved by-right data center campus site plan (tax parcel 37-25, Centreport Parkway); Stafford Technology Campus (STC) — data center campus in county site-plan review (rezoning RC23154931, proffer amendment RC25156486); Massaponax Tech Campus — proposed data center campus of about 6 million sq ft (rezoning R25-0004); Red Oak PD-66R8 Data Center Complex — proposed development plan (zoning case ZC26-15, Ordinance No. 26-032); DataBank DFW3 (Plano) — existing data-centre operations; Compass DFW III Building 10 — interior/tenant fit-out; Dulles Electric Data Centers — two proposed two-storey data center buildings (site plan EPLAN-2024-0154); Manekin Plaza — one proposed data center (site plan STPL-2022-0053); Sterling Technology Park — proposed data center building with mechanical yards and guard booth (site plan EPLAN-2025-0027). Refreshes Stargate Milam County (SB Energy campus) (under construction).

`verified_construction_core/2026-10-27-research-ninetysecond`: **801 sites and 861 projects in 63 countries**. Adds CtrlS Mumbai Datacenter Campus — existing operations of Mumbai DC1 to DC5; CtrlS Noida DC1 — existing operations; Digital Realty ATL14 — existing data-centre and colocation operations; DataBank ATL1 — existing Midtown Atlanta data-centre operations; EdgeConneX PHX11 — 412,065 sq ft core-and-shell data center building with Data Hall 1-4 build-outs, under construction (Mesa permits PMT24-11896, PMT25-09255 and PMT25-17623); Novva Mesa — planned 300 MW, five-data-hall data-centre campus in two phases; Thistle Landing Data Center — data-centre campus with Buildings 1, 2 and 5 (City of Phoenix project 23-1632); Borden Data Center — proposed commercial data centre with on-site power generation (TCEQ air permit 185712 pending); Midas Compute Big Spring Facility — proposed AI computing facility with on-site natural-gas generation (TCEQ air permit 185376 pending); IREN Sweetwater 2 — planned 600 MW data-centre campus on about 500 acres. Refreshes CtrlS Bengaluru Datacenter — existing operations (operational).

`verified_construction_core/2026-10-27-research-ninetythird`: **804 sites and 864 projects in 63 countries**. Adds TierPoint Omaha - Midlands (MID) — existing data-centre and colocation operations; Google Project Skyway — proposed data-center campus on the Pine Island Industrial PUD site with four Google-owned substations (PUC route-permit docket E002/TL-26-135); 1623 Farnam — existing carrier-hotel and edge data-centre operations. Refreshes Goodman SYD01 Current Single-Building Development (under construction); CDC Marsden Park Early Construction (under construction); Google New Albany — existing data-centre campus operations (operational); Meta New Albany data center campus (Prometheus) (partially operational). Attaches context to 2 existing project(s).

`verified_construction_core/2026-10-27-research-ninetyfourth`: **809 sites and 870 projects in 63 countries**. Adds GDS Shaoguan Computing Cluster (韶关万国数据算力集群) — data-centre campus development; NTT Chicago CH3 - new 270,000 sq ft data center building under construction; TierPoint Oklahoma City (OKC) — existing data-centre and colocation operations (4121 Perimeter Center Place); TierPoint Oklahoma City (OK2) — existing data-centre and colocation operations (4114 Perimeter Center Place); TierPoint St. Louis - Locust (SLL) — new data centre under development in the existing building at 2300 Locust Street; DataBank Orangeburg LGA4 (Orangeburg Phase Two) — proposed second data center on the campus. Refreshes Compass Datacenters Hoffman Estates campus (under construction); Homer City Energy Campus (under construction); DataBank Orangeburg LGA3 — existing data-centre operations (operational).

`verified_construction_core/2026-10-27-research-ninetyfifth`: **815 sites and 877 projects in 63 countries**. Adds Equinix SV18 — new IBX colocation data centre, now open (127 Great Oaks Blvd); Servpac MTP Data Center Building 1 — existing Tier IV colocation operations; AVAIO Digital Leo (Project Leo) — planned AI-ready data center and power campus on 296 acres; TierPoint Raleigh (RAL) — existing data-centre and colocation operations; TierPoint Charlotte - Center Park (CL4) — existing data-centre and colocation operations; TierPoint Charlotte - North Myers (CL2) — existing data-centre and colocation operations; Novva Las Vegas — existing data-centre operations. Refreshes AVAIO Digital Taurus Phase One Current Campus Build (under construction).

`verified_construction_core/2026-10-27-research-ninetysixth`: **818 sites and 881 projects in 63 countries**. Adds DataBank DEN4 — existing edge colocation data-centre operations; Meta Los Lunas Data Center — existing data-centre operations; Site Layer 1 Data Center Project — proposed data centre of about 800 MW with 300 MW on-site gas-engine generation; Apple Prineville Data Center Campus — eastern campus expansion (PRZ 06 development area).

`verified_construction_core/2026-10-27-research-ninetyseventh`: **827 sites and 890 projects in 63 countries**. Adds Huailai Smart Space AI Industrial Park (怀来县智慧空间人工智能产业园) — data-centre buildings 1#-6# with two 110 kV substations; Tencent Huailai Ruibei Cloud Data Center (腾讯怀来瑞北云数据中心) — existing data-centre buildings 1#-8# and 9# complex building; Chindata Hebei Cunrui Base (河北秦淮数据存瑞基地) — Cunrui phases 1-4 existing data-centre operations; Volcano Engine Inner Mongolia Horinger Compute Centre Phase 1 A — 10-1 data-centre machine-room building; Huawei Cloud Horinger Yungu South Zone Phase 1 — 3# data-centre machine-room building (3D data centre); Paratera Inner Mongolia New Computing Base — existing compute-base operations; Nxera DC Tuas — operating 58 MW multi-tenanted data centre; Basis Bay Data Centre — existing colocation data-centre operations; Digital Realty SIN10 — existing data-centre operations. Attaches context to 2 existing project(s).

`verified_construction_core/2026-10-27-research-ninetyeighth`: **829 sites and 893 projects in 63 countries**. Adds Galaxy Backbone NSSC Abuja — existing Tier III data-centre operations (NSSC DC1); Galaxy Backbone Kano — existing Tier IV data-centre operations; Teraco CT1 Rondebosch — existing data-centre operations.

`verified_construction_core/2026-10-27-research-ninetyninth`: **830 sites and 894 projects in 63 countries**. Adds Mitsui Fudosan (仮称)日野市日野台3丁目計画 — planned three-building data-centre development, Hino.

`verified_construction_core/2026-10-27-research-hundredth`: **831 sites and 895 projects in 63 countries**. Adds Green Mountain LON-East (Romford) - 14 MW AI-ready data-hall expansion inside the existing building (delivered). Refreshes AWS Ridgeway Data Centre, Iver (announced).

`verified_construction_core/2026-10-27-research-hundredfirst`: **834 sites and 900 projects in 63 countries**. Adds NTT DATA Keihanna OSK11 Data Center — existing operations; MC Digital Realty KIX10 (Digital Osaka 1) — existing operations; MC Digital Realty KIX13 (Digital Osaka 4) — existing operations; Keppel DC Dublin 1 — existing colocation data-centre operations; Keppel DC Dublin 2 — existing colocation data-centre operations.

`verified_construction_core/2026-10-27-research-hundredsecond`: **838 sites and 906 projects in 63 countries**. Adds SNC PARAY DC — planned 55 MW IT data centre (12 data halls, Hines) on the former Air France training site; Edged Marseille Saint-Louis — planned nine-hall data centre (R+3) with 12 emergency generators (ESL PROPERTIES, Edged Energy); Telehouse TH3 Paris Magny — new P34 data-centre building (extension under environmental-authorisation and building-permit review, PC 078 356 26 E0004); Global Switch Madrid — existing data-centre operations (Madrid 1, Calle Yécora 4); Nabiax Julián Camarillo 8 Campus — existing data-centre operations (modules 1-3); Nabiax Alcalá Data Center ADC1 and ADC2 — existing data-centre operations.

`verified_construction_core/2026-11-06-research-hundrednineteenth`: **933 sites and 1001 projects in 87 countries**. Adds Rechenzentrum Dummerstorf (Giga-Factory) — planned large data centre in B-Plan Nr. 25b „Gewerbe- und Logistikzentrum Ostsee 3.0“ (1. Änderung). Refreshes Green Mountain FRA-Mainz Current Three-Building Development (under construction).

`verified_construction_core/2026-11-07-research-hundredtwentieth`: **948 sites and 1017 projects in 87 countries**. Adds Rechenzentrum Karben — planned data centre with 163 MW emergency generator plant (B-Plan Nr. 244 'Schultheisenwiese', Karben-Rendel); EdgeConneX Fyresdal — six-data-hall campus build (gbnr. 38/133-134); AirTrunk SYD3 Sydney West — expanded campus development (51 Huntingwood Drive, SSD-41589232); Meta Sarpy Data Center — existing data-centre operations; IREN Sweetwater 1 — liquid-cooled data-centre construction (300 MW gross first phase) on the 1,400 MW campus; IREN Mackenzie — new liquid-cooled data centers under construction at the 100 MW Mackenzie site; Ascenty (Digital Realty) VIN02 (Vinhedo II) — existing data-centre operations; Equinix PA10 — existing IBX colocation data-centre operations (Saint-Denis campus); Equinix LD5 — existing IBX colocation data-centre operations (Slough campus); Global Switch Singapore Tai Seng — existing data-centre operations; Global Switch Singapore Woodlands — existing data-centre operations; Edged Dallas DFW01 — DFW Data Center Interior Fit-Out 2 (TABS2027004847); Equinix DA12 — new four-storey 372,517 sq ft data center (DA12-1); Project Motion Phase 4 — ARA4A data center building (building permit BLDC-2025-051284, 24560 Howling Rooster Ln); ACC11 — three-storey data center core and shell (building permit BLDC-2025-042949, 21690 Gresham Dr); Corscale VA2 Building 1 — data center building (site plan STPL-2022-0012, 45695 Russell Branch Pkwy). Refreshes EDS IST 01 Tuzla Initial Build (under construction); EDS IST 02 Gebze First Phase (announced); Microsoft New Albany Initial Site Preparation (completed); Microsoft Hebron Initial Site Preparation (site preparation); TeraWulf Lake Mariner data campus (partially operational).

`verified_construction_core/2026-11-07-research-hundredtwentyfirst`: **954 sites and 1028 projects in 87 countries**. Adds AdaniConneX Navi Mumbai Ghansoli (ACXNMI-01) — 220 MW data-centre campus under construction; Getworks Kushiro container data centre at Nippon Paper Kushiro Works — planned container data centre; MC Digital Realty KIX11 (Digital Osaka 2) — existing operations; MC Digital Realty KIX12 (Digital Osaka 3) — existing operations; Equinix FR6 — existing IBX colocation data-centre operations (Lärchenstrasse campus, Frankfurt-Griesheim); akquinet Rechenzentrum Victoria Park — existing colocation data-centre operations (Hamburg-Rahlstedt); Equinix MU4 — existing IBX colocation data-centre operations (Aschheim, Munich); Telehouse London Docklands Inventory Estate AI-Ready Data Centre (East India Dock); Eurofiber Datacenter Groningen 1 — existing data-centre operations; Sipson data centre facility, former Sipson Garden Centre - outline application by VIRTUS Data Centres (Hillingdon 67666/APP/2026/2416); Green Mountain LON-East planned new data storage building and emergency energy centre, 5 King George Close, Romford (Havering P0614.20; variation application P1029.26). Refreshes AdaniConneX Pune data centre campus (partially operational); AdaniConneX Noida data centre campus (partially operational); Telehouse Docklands Existing Operations (North, North Two, East, West and South) (operational); Sembcorp Wilton International Data Centre - data centre campus (Redcar and Cleveland R/2026/0337/FFM) (permitted). Replaces the locators of LCL Brussels-North Diegem; Penta Infra BRU01 Zellik; nexspace Graz GRZ1, Alte Poststraße 390; ODATA DC SP01 Santana de Parnaíba Campus; Cirion SAN2 Quilicura; SUNeVision MEGA IDC Tseung Kwan O; Goodman FRA02 Frankfurt Data Centre Campus with openly reusable sources.

`verified_construction_core/2026-11-07-research-hundredtwentysecond`: **957 sites and 1031 projects in 87 countries**. Adds Equinix SG1 — existing IBX colocation data-centre operations (20 Ayer Rajah Crescent, Singapore 139964); Equinix SG4 — existing IBX colocation data-centre operations (7 Tai Seng Drive, Singapore 535218); Equinix SG5 — existing IBX colocation data-centre operations (6 Sunview Drive, Singapore 627488). Replaces the locators of CtrlS Mumbai Datacenter Campus (Mahape, Navi Mumbai); JERA Chiba Thermal Power Station AI Infrastructure; Lunavi Cheyenne Data Center (340 Progress Circle); Stellanor London North, Goswell Road; AWS Richmond County data center campus; AWS New Carlisle data center campus (Project Rainier); Amazon Web Services King George County campus (Birchwood site); Amazon Web Services Hobart data center campus; Compass Datacenters Hoffman Estates campus; Cipher Barber Lake data center; Applied Digital Polaris Forge 3; Core Scientific Muskogee data center campus; CoreWeave Kenilworth NEST 11 AI data center; Crusoe and Tallgrass AI data center campus near Cheyenne (Project Jade); Crusoe and Lancium Childress AI data center campus; CyrusOne Bosque County data center campus (Thad Hill); CyrusOne Freestone County data center campus; EdgeCore Louisa County campus; Google Armstrong County data center campus (Crusoe Goodnight); Google Franklin Township data center proposal (Project Flo); Google Meitner Energy Center data center (Gray and Roberts counties); Google Stillwater data center campus with openly reusable sources.

`verified_construction_core/2026-11-07-research-hundredtwentythird`: **959 sites and 1033 projects in 87 countries**. Adds Data4 Paris-Saclay Campus PAR01 — existing data-centre operations (D3, DC01-DC12, DC14-DC20); Equinix Osaka OS1 — existing operations. Refreshes MC Digital Realty KIX10 (Digital Osaka 1) — existing operations (operational); MC Digital Realty KIX13 (Digital Osaka 4) — existing operations (operational). Replaces the locators of Nishitetsu Fukuoka Data Center; STT Tokyo Inzai Campus; OME Data Center04 (Shinmachi9-A); Kai Shin Satsumasendai AI Data Center; Science Tokyo Yokohama TSUBAME Data Center; Meta Cheyenne data center; Meta Kansas City data center; IREN Childress data center campus; Meta Mesa Data Center; Meta New Albany data center campus (Prometheus); Meta Montgomery data center with openly reusable sources.

`verified_construction_core/2026-11-07-research-hundredtwentyfourth`: **967 sites and 1041 projects in 87 countries**. Adds Digital Realty MBA2 Mombasa — existing colocation data-centre operations; Equinix Ashburn Campus, Filigree Court - existing IBX data-centre operations (DC1, DC2, DC4, DC5, DC6, DC11); Equinix DC13 Ashburn - existing IBX data-centre operations; Equinix DC14 Manassas - existing IBX data-centre operations; Equinix SY5 — existing IBX colocation data-centre operations (Unit B, 200 Bourke Road, Alexandria NSW 2015); CoreSite SV1 — existing data-centre operations; CoreSite SV2 — existing data-centre operations; CoreSite SV4, SV7, SV8 and SV9 — existing data-centre operations. Refreshes Chief Telecom LY2 AI Data Center — current operations (operational); DigiCo SYD1 Ultimo Expansion Early Works (under construction); Microsoft Heath Initial Site Preparation (site preparation). Replaces the locators of CRA DC Tower Žižkov; DMO Datacenter Münster Osnabrück (DMO1), Greven; Elea POA1, Porto Alegre; Goodman MAD01 Madrid Data Centre Campus; STT Singapore 5 Tai Seng; Africa Data Centres JHB1 Midrand; NEXTDC S7 Sydney; Synapse Data Center (Olds); atNorth DEN02 Varde mega site; Scala Data Centers Tamboré Campus; Nebius Birmingham AI factory (Lakeshore Parkway); Nebius Independence AI factory; PowerHouse 95 data center campus; PowerHouse Louisville hyperscale campus (Camp Ground Road); PowerHouse Grand Prairie campus (PowerHouse and Provident); PW Digital Gateway; Pennsylvania Digital I (PAX-1), Middlesex Township; Page, Arizona data center site (Huntley LLC); Project Blue; QTS and Lancium Hall County data center campus; Riot Platforms Corsicana facility; Rowan Project Temple; Quantum Frederick data center park; QTS Fayetteville campus with openly reusable sources.

`verified_construction_core/2026-11-07-research-hundredtwentyfifth`: **982 sites and 1056 projects in 87 countries**. Adds BDx HKG2 — existing data-centre operations; MasterDC Datacentrum Praha — existing commercial data-centre operations (Kodaňská 46, Vršovice); MasterDC Datacentrum Brno — existing commercial data-centre operations (Cejl 20, Zábrdovice); Digital Realty VIE1 and VIE2 — existing colocation data-centre operations (Louis-Häfliger-Gasse 10, Buildings 1 and 2, Vienna); NorthC Münchenstein (Basel) 1 — existing data-centre operations; NorthC Münchenstein (Basel) 2 — existing data-centre operations; NorthC Winterthur (Zürich) — existing data-centre operations; Nabiax Terrassa Data Center — existing data-centre operations; Digital Realty BCN1 Barcelona — existing data-centre operations; Sify Airoli Data Center (MUM02) — existing colocation data-centre operations (Reliable Plaza, Plot K-10, Kalwa Industrial Estate, Airoli, Navi Mumbai); Sify Noida 01 (DEL01) — existing hyperscale and colocation data-centre campus operations (Plot B7, Sector 132, Noida); Sify Chennai 01 — existing colocation data-centre operations (2nd Floor, Tidel Park, No. 4 Canal Bank Road, Taramani, Chennai); Equinix HE3 — existing IBX colocation data-centre operations (Parrukatu 2, 00540 Helsinki); Equinix HE4 — existing IBX colocation data-centre operations (Myllynkivenkuja 4B, 01620 Vantaa); Equinix HE5 — existing IBX colocation data-centre operations (Sahamyllyntie 4B, 00560 Helsinki). Refreshes LG Uplus Paju AIDC Building 1 (under construction); SK AI Data Center Ulsan (under construction). Replaces the locators of 365 Data Centers Chicago CH6; 365 Data Centers Commack CNY; 365 Data Centers Detroit DT1 Southfield; 365 Data Centers Fort Lauderdale FLL; 365 Data Centers Herndon VA1; Datacentre220 Auckland; 365 Data Centers Philadelphia University City PH2; 365 Data Centers Richardson TX1; 365 Data Centers Smyrna GA2; DartPoints Columbia CAE01; Lightedge Altoona DSM1/DSM2 Campus; Patmos KC1 Tracy Avenue; VIRTUS Wustermark campus; Data4 Hanau campus; Campus AI Fouju; Data4 Escaudain campus; Aker Nscale Korgen AI data center; Stargate Milam County (SB Energy campus); Taylor Technology Campus (Big Watt Digital and PowerHouse); TeraWulf Chesapeake Data Campus (Morgantown); TeraWulf Lake Hawkeye data campus; Vantage Frontier campus (Stargate Shackelford County); AirTrunk Kurri Kurri Data Centre with openly reusable sources.

`verified_construction_core/2026-11-07-research-hundredtwentysixth`: **986 sites and 1061 projects in 87 countries**. Adds Wingu Africa Mbezi Data Centre — Tanzania Phase 2 expansion (data hall under construction); Macquarie Engineering and Technology Campus — proposed 200 MW IT data centre (SSD-151494240); Wetherill Park Data Centre — proposed 170 MW IT data centre (SSD-153190740); Davis Road Data Centre — two data-centre buildings and storage building under construction (SSD-59416728); MERLIN Edged Madrid-Getafe 1 (MAD-GET 01) — existing data-centre operations. Refreshes Wingu Africa Mbezi Data Centre — operating facility (operational); Iron Mountain MIA-1 Build (operational); MERLIN Edged MAD02 Site Preparation (site preparation). Replaces the locators of Herbata data centre campus (Naas); Red Admiral data centre campus, Rochfortbridge; Art Data Centres Ennis campus; Sify Rabale data center campus (Mumbai 03), Navi Mumbai; EdgeConneX Greater Osaka campus (Kagoya Tatara Campus, Kyotanabe); Google Journey data center campus (Haskell County); Google West Memphis data center campus; Homer City Energy Campus; Fermi America Project Matador campus; EdgeCore Mesa data center campus with openly reusable sources.

`verified_construction_core/2026-11-07-research-hundredtwentyseventh`: **1001 sites and 1079 projects in 87 countries**. Adds Digital Realty AMS9 — existing colocation and interconnection data-centre operations (Science Park 121, Amsterdam); Digital Realty AMS10 — existing colocation data-centre operations (Pudongweg 25, Rozenburg); Digital Realty AMS5 — existing colocation data-centre operations (Tupolevlaan 101, Schiphol-Rijk); Google Kronstorf data centre — first expansion stage (Volo zwei GmbH permit; under construction); Varde Park - proposed data-centre campus of about 800 MW (up to 12 data-centre blocks) between Varde by and Sondre Plantage, Varde; Paratera Inner Mongolia New Computing Base — Phase 2 works (二期工程); Jingxi Zero-Carbon Intelligent Computing Industrial Base — data-centre development (1#-3# data-centre buildings); Colt DCS / RMZ Mumbai 3 Data Centre (64 MW, Navi Mumbai Campus); QTS Forssa data-centre campus - phased development by Green 3 (Finland) Oy (permit 061-2026-38 for the first hall; DC 02 permit application of 4 November 2026); BDx TPE1 — existing data-centre operations; SERVERZ Kfar Saba underground data centre - existing colocation operations; Meta Rosemount Data Center - data-center construction concluding (Project Bigfoot); NTT Chicago CH4 - data center building on Lot 4, 1200 and 1250 Arlington Heights Road (Ordinance 2119-24; development agreement Res. 1734-26); Edged Kansas City — building addition (building permit CPBC-2026-01070, 3500 N Arlington Ave); DC BLOX Birmingham (BHM) — existing Tier III colocation data-centre operations; DC BLOX Greenville (GVL) — existing Tier III colocation data-centre operations; DC BLOX Chattanooga (CHA1) — existing Tier III colocation data-centre operations; Corrigan Farms data center project — RTI overlay rezone and development agreement for an anticipated two-data-centre development. Refreshes atNorth DEN02 Varde mega site (permitted); Beacon AI Centers Heartland campus (Sturgeon County) (announced); Spruce Lake AI Data Centre — proposed campus and on-site generation (announced); Pure DC AMS01 Data Hall Development (under construction); YTL Green Data Center Park, Kulai (partially operational); AirTrunk JHB1 (partially operational); DayOne KTP Data Center Campus — in-service capacity (operational); CloudHQ QRO Campus (Querétaro) (announced); Compass Datacenters Hoffman Estates campus (under construction); Meta Kansas City data center (operational); Google Kansas City data center campus (Hunt Midwest Business Center) (under construction); NV LAS NAP 17 & 18 site — single-storey closed-loop water-cooled data center (Clark County permit BD24-61043) (under construction). Replaces the locators of ACS DC La Puebla data center campus; Box2Bit Epilon data center campus (Épila); Tillion Aragón data center campus (Azora), Villamayor de Gállego; Microsoft Villamayor de Gállego datacenter campus (Aragón); QTS Calatorao data center campus; Vantage Data Centers Villanueva de Gállego campus; Green IT Aragón data center campus (SAMCA), Luceni; Google Waltham Cross data centre; Mihta Askiy Data Centre; Teton Digital Black Bear power and data centre campus (Swan Hills); Meta Gallatin Data Center; CloudHQ GRU Campus (Paulínia); Microsoft Mount Pleasant Durand Avenue datacenter campus; Microsoft Middenmeer Campus West expansion (Agriport Plot B); Cavour Hyperscale Campus (Trino); CloudHQ QRO Campus (Querétaro); Microsoft Zaragoza (Puerto Venecia) datacenter campus; Microsoft La Muela datacenter campus (Aragón); DataVita Lanarkshire AI Growth Zone campus (Chapelhall) with openly reusable sources.

`verified_construction_core/2026-11-07-research-hundredtwentyeighth`: **1016 sites and 1096 projects in 87 countries**. Adds Digital Realty Nairobi One (NBO1) — existing colocation data-centre operations; noris network Nürnberg Zentrum (NBG2, NBG3, NBG4) — existing data-centre operations; ETIX Lille #2 — existing data-centre operations; ETIX Lille #3 — existing data-centre operations; ETIX Lille #1 — existing data-centre operations; Equinix HE6 — existing IBX colocation data-centre operations (Sinimäentie 12, 02630 Espoo); Equinix HE7 — existing operating IBX colocation data-centre phases (Sinimäentie 8, 02630 Espoo); Green Mountain OSL-Enebakk — existing operating data-centre campus (three completed buildings); Equinix LD8 — existing IBX colocation data-centre operations (Harbour Exchange Square, Docklands); Equinix LD9 — existing IBX colocation data-centre operations (Powergate Business Park, Park Royal); Equinix MA3 — existing IBX colocation data-centre operations (Joule House, Trafford Park, Manchester); Equinix DA1, DA2, DA3 and DA6 (Dallas Infomart) - existing IBX data-centre operations; Equinix MI1 Miami - existing IBX data-centre operations (50 NE 9th Street); Equinix DE2 Denver - existing IBX data-centre operations (335 Inverness Drive South, Englewood); Amazon Data Services Elliot Road site — Data Center Building A, a planned 229,416 sq ft single-storey data center (City of Mesa application PMT26-15404); Amazon Data Services ATL088 Campus — data center proposed in Georgia EPD air-permit application 30292; EdgeCore Mesa PH02 Phase 2 — first-, second- and third-floor data-centre build-out with MEP equipment and generator yard in the PH02 building (City of Mesa PMT24-13760). Refreshes noris network NBG6 BA3 Modular Expansion (under construction); Iron Mountain VA-9 Phase 1 (under construction); Iron Mountain LON-3 25 MW Build (under construction). Replaces the locators of Iron Mountain VA-9 Northern Virginia Data Center with openly reusable sources.

`verified_construction_core/2026-11-07-research-hundredtwentyninth`: **1041 sites and 1125 projects in 88 countries**. Adds HostDime Colombia Data Center Nebula — existing Tier IV data-centre operations; Digital Realty Erskine Park - SYD10 and SYD11 existing data-centre operations (Templar Road); Digital Realty PAR7 La Courneuve - existing data-centre operations (buildings 7.1 and 7.2, 1-3 rue Rateau); Digital Realty PAR2 Aubervilliers - existing data-centre operations (20-22 rue des Gardinoux, Bâtiment E501); Equinix DC21 and DC22 Ashburn - existing IBX data-centre operations (22165 and 22175 Beaumeade Circle); Equinix Performance Circle (DC12, DC15 and DC16) - existing IBX data-centre operations; Equinix DC3 Ashburn - existing IBX data-centre operations (44470 Chilum Place); Equinix MI6 Miami - existing IBX data-centre operations (1525 NW 98th Court, Doral); Equinix MT1 Montreal - existing IBX data-centre operations (6205 rue Vanden-Abeele, Saint-Laurent); Equinix SG2 — existing IBX colocation data-centre operations (15 Pioneer Walk #04-01, Singapore 627753); Equinix SG3 — existing IBX colocation data-centre operations (26A Ayer Rajah Crescent, Singapore 139963); Equinix SY4 — existing IBX colocation data-centre operations (200 Bourke Road, Alexandria NSW 2015); Equinix SY1 and SY2 — existing IBX colocation data-centre operations (Units B and C, 639 Gardeners Road, Mascot NSW 2020); Equinix SY3 — existing IBX colocation data-centre operations (47 Bourke Road, Alexandria NSW 2015); Equinix AM1 and AM2 — existing IBX colocation data-centre operations (Luttenbergweg 4, Amsterdam); Equinix AM3 and AM4 — existing IBX colocation data-centre operations (Science Park 610, Amsterdam); Equinix AM5 — existing IBX colocation data-centre operations (Schepenbergweg 42, Amsterdam); Equinix AM6 — existing IBX colocation data-centre operations (Duivendrechtsekade 80A, Amsterdam); Equinix AM11 — existing IBX colocation data-centre operations (Lemelerbergweg 28, Amsterdam); Iron Mountain MUM-2 Data Center (Web Werks), Rabale, Navi Mumbai — existing operations; CtrlS Mumbai DC6, DC7, DC8 and DC9 (upcoming buildings, 140 MW planned); NTT Amsterdam 1 — existing colocation data-centre operations (Aviolanda 1, 1437 ED Rozenburg, Schiphol-Rijk); NTT Phoenix (Mesa) campus — existing data-centre operations (campus level, including PH1), 10256 E Elliot Rd; NTT Dallas (Garland) campus — existing data-centre operations (campus level, including TX1 at 2008 Lookout Drive), Lookout Drive, Garland, Texas; MEEZA M-VAULT 6 (24 MW planned) - construction; Iron Mountain AZP-3 Phoenix - existing data-centre operations (5100 E Roosevelt St); Iron Mountain AZP-1 and AZP-2 Phoenix - existing data-centre operations (615 N 48th St and 4802 E Van Buren St); Iron Mountain CHI-1 Chicago - existing data-centre operations (1680 E Touhy Ave, Des Plaines); Iron Mountain DEN-1 Denver - existing data-centre operations (4300 Brighton Blvd). Refreshes AdaniConneX Hyderabad data centre campus (partially operational); Chirisa Chesterfield Digital Drive Current Build (under construction); Amazon Falls Township Active Campus Buildout (under construction); Amazon Salem Township Active Campus Buildout (under construction); DataOne Vineland Phase 2 Expansion Current Build (under construction); Cipher Digital Stingray Data Center Current Build (under construction); Crusoe and Tallgrass AI data center campus near Cheyenne (Project Jade) (permitted); Hut 8 Beacon Point First Phase 352 MW Critical IT Lease (under construction); Hut 8 Beacon Point AI data center campus (under construction); Hut 8 River Bend 245 MW Critical IT Current Build (under construction); Lake Mariner CB-5 Current Build (under construction); Iron Mountain NJE-1 Expansion (under construction); Pennsylvania Digital I (PAX-1), Middlesex Township (under construction); Meta Gallatin Data Center (partially operational).

`verified_construction_core/2026-11-07-research-hundredthirtieth`: **1050 sites and 1134 projects in 88 countries**. Adds Equinix JN1 Johannesburg — existing IBX colocation data-centre operations (308 Brollo Road, Isando); Global Switch Hong Kong — existing data-centre operations; NEXTDC B2 Brisbane — existing data-centre operations; NEXTDC B1 Brisbane — existing data-centre operations; NEXTDC S1 Sydney — existing data-centre operations; Iron Mountain LON-1 — existing data-centre operations (724-729 Dundee Road, Slough); Rumble Road Facility — data center proposed in Georgia EPD air-permit application 30405; Lightwood Technology Campus — data center proposed in Georgia EPD air-permit application 30406; DC BLOX Atlanta East hyperscale data center campus — DCB Atlanta East, LLC (Georgia EPD proposed air permit, application 29932). Refreshes Meta Sturgeon County Alberta Current Campus Build (under construction); Core Scientific Muskogee data center campus (partially operational); Core Scientific Hunt County data center site (under construction); Core Scientific Pecos data center campus (under construction); TeraWulf Lake Hawkeye data campus (announced); Riot Platforms Rockdale data center campus (partially operational); NTT Chicago CH3 - new 270,000 sq ft data center building under construction (under construction); OpenAI Project Camellia — planned AI data-centre campus (announced).

`verified_construction_core/2026-11-07-research-hundredthirtyfirst`: **1085 sites and 1171 projects in 88 countries**. Adds Digital Realty AMS6 — existing colocation data-centre operations (Koolhovenlaan 25, Schiphol-Rijk); Digital Realty AMS8 — existing colocation data-centre operations (Pudongweg 37, Rozenburg); Digital Realty AMS7 — existing colocation data-centre operations (Cessnalaan 50, Schiphol-Rijk); Digital Realty AMS3 — existing colocation data-centre operations (Cessnalaan 1-33, Schiphol-Rijk); Digital Realty Hoofddorp — AMS15 and AMS16 existing colocation data-centre operations (Jan Wijsmullerdreef 10 and 4); Equinix MT2 Montreal - existing IBX data-centre operations (3500 rue F.-X.-Tessier, Vaudreuil-Dorion); Equinix TR2 Toronto - existing IBX data-centre operations (45 Parliament Street); Equinix TR7 Toronto - existing IBX data-centre operations (1895 Williams Parkway, Brampton); Equinix RJ1 Rio de Janeiro - existing IBX data-centre operations (Rua Voluntários da Pátria 360, Botafogo); Equinix MX1 - existing IBX data-centre operations (Parque Tecnológico Innovación, lote 79, El Marqués, Querétaro); Equinix ME1 and ME2 — existing IBX colocation data-centre operations (578 Lorimer Street, Port Melbourne VIC 3207); Equinix HK1 — existing IBX colocation data-centre operations (Unit 2702, 27/F, Goodman Global Gateway, 168 Yeung Uk Road, Tsuen Wan); Equinix HK2 — existing IBX colocation data-centre operations (17/F Kerry Warehouse, 3 Shing Yiu Street, Kwai Chung); Equinix HK3 — existing IBX colocation data-centre operations (6/F, 1 Wang Wo Tsai Street, Tsuen Wan); Equinix HK4 — existing IBX colocation data-centre operations (Ever Gain Building No. 3, 22 On Sum Street, Siu Lek Yuen, Sha Tin); Equinix PA6 — existing IBX colocation data-centre operations (10 rue Waldeck Rochet, Aubervilliers); Equinix PA4 — existing IBX colocation data-centre operations (Pantin campus); Equinix FR2 — existing IBX colocation data-centre operations (Kruppstraße 121-127, Frankfurt); Equinix FR7 — existing IBX colocation data-centre operations (Gutleutstraße 310, Frankfurt); Equinix ZH2 and ZH4 — existing IBX colocation data-centre operations (Josefstrasse 225, Zürich); Equinix ZH5 — existing IBX colocation data-centre operations (Allmendstrasse 9, Oberengstringen); Equinix GV1 — existing IBX colocation data-centre operations (Rue de la Confédération 6, Geneva); Equinix GV2 — existing IBX colocation data-centre operations (Route du Bois-des-Frères 48, Le Lignon); Equinix MD6 — existing IBX colocation data-centre operations (Calle Pedriza 12, Alcobendas); Equinix DA9 Dallas - existing IBX data-centre operations (2222 East Grauwyler Road, Irving); Equinix AT4 Atlanta - existing IBX data-centre operations (450 Interstate North Parkway SE); Equinix LA4 Los Angeles - existing IBX data-centre operations (445 North Douglas Street, El Segundo); Equinix SV1 and SV5 - existing IBX data-centre operations (11 and 9 Great Oaks Boulevard, San Jose); Equinix CH5 - Phase 1 existing IBX data-centre operations (2001 Lunt Ave, Elk Grove Village); Meta Odense Data Centre — existing data-centre operations; Meta Clonee Data Centre — existing data-centre operations; Iron Mountain AZS-1 Scottsdale - existing data-centre operations (8521 E Princess Dr); Iron Mountain SIN-1 Singapore - existing data-centre operations (1 Serangoon North Avenue 6); Iron Mountain FRA-2 Frankfurt - existing data-centre operations (Heinrich-Lanz-Allee 47); Iron Mountain VA-1 to VA-7 - existing data-centre operations (Manassas campus); NEXTDC M1 Melbourne — existing data-centre operations; NEXTDC S6 Sydney — existing data-centre operations. Refreshes NEXTDC M4 Melbourne (announced); Brookhollow Avenue Data Centre Expansion — proposed 118.3 MW building (announced); Omnia Data Center Pecém (announced); Portus MUC2 (under construction); Equinix MU4 Phase 3 (under construction); Iron Mountain MAD-2 and MAD-3 20 MW Development (under construction); Kao Data Park Royal Revised Data Centre Development (announced); SoftBank-Sesterce Bosquel AI data center (announced); National AI Computing Center, Solaseado (Haenam) (under construction); NAVER GAK Sejong AI Factory (NVIDIA DSX, NAVER/Brookfield/NVIDIA) (announced); Pozitrons Phase 1 Current Build (under construction); TRG HOU2 (under construction); Related Digital Cheyenne Phase 1 (under construction); QTS York County Initial-Phase Building 1 (under construction); WhiteFiber NC-1 — initial 40 MW colocation phase (phased delivery and commissioning) (commissioning); Macquarie IC3 Super West Phase 1 Build (under construction); Goodman SYD01 Current Single-Building Development (under construction). Replaces the locators of Rio AI City (Elea Data Centers) with openly reusable sources.

`verified_construction_core/2026-11-07-research-hundredthirtysecond`: **1129 sites and 1216 projects in 88 countries**. Adds Chindata Sangyuan Cloud Computing Industrial Base (环首都·桑园云计算产业基地) — Sangyuan phases 1-2 existing data-centre operations; Digital Realty MEL11 — existing colocation data-centre operations (72 Radnor Drive, Deer Park); Digital Realty ICN10 — existing colocation data-centre operations (Sangam Digital Media City, Seoul); Digital Realty KUL10 — existing colocation data-centre operations (3552 Jalan Teknokrat 6, Cyberjaya); Digital Realty CGK11 — existing colocation and interconnection data-centre operations (Jalan MT Haryono, Jatinegara); Digital Realty CGK10 — existing colocation data-centre operations (Jalan Daan Mogot, Kalideres); Digital Realty ACC6 — existing colocation data-centre operations, home of the Northern Virginia Digital Realty Innovation Lab (44461 Chilum Place, Ashburn, VA 20147); Equinix TY11 — existing IBX colocation data-centre operations (1-2-41 Ariake, Koto-ku, Tokyo); Equinix TY6 and TY7 — existing IBX colocation data-centre operations (2-2-43 Higashi-Shinagawa, Shinagawa-ku, Tokyo); Equinix TY8 — existing IBX colocation data-centre operations (Harbor Premium II, 2-1-7 Higashi-Shinagawa, Shinagawa-ku, Tokyo); Equinix TY2 — existing IBX colocation data-centre operations (3-8-21 Higashi-Shinagawa, Shinagawa-ku, Tokyo); Equinix TY3 — existing IBX colocation data-centre operations (1-9-20 Edagawa, Koto-ku, Tokyo); Equinix TY5 — existing IBX colocation data-centre operations (1-10-19 Edagawa, Koto-ku, Tokyo); Equinix DU1 — existing IBX colocation data-centre operations (Albertstraße 27, Düsseldorf); Equinix HH1 — existing IBX colocation data-centre operations, operating phases (Vierenkamp 1, Hamburg-Niendorf); Equinix MU1 and MU3 — existing IBX colocation data-centre operations (Seidlstraße 3, Munich); Equinix FR5 — existing IBX colocation data-centre operations, operating phases (Kleyerstraße 90, Frankfurt); Equinix MA5 — existing IBX colocation data-centre operations, operating phases (Agecroft Commerce Park, Swinton); Equinix LD4 — existing IBX colocation data-centre operations (2 Buckingham Avenue, Slough campus); Equinix MD1 — existing IBX colocation data-centre operations (Calle Isabel Colbrand 6-8, first floor, Madrid); Equinix BA2 — existing IBX colocation data-centre operations, operating phase or phases (Carretera del Mig 219, L'Hospitalet de Llobregat); Equinix WA1 — existing IBX colocation data-centre operations (Centrum LIM, Aleje Jerozolimskie 65/79, Warsaw); Equinix DC10 Ashburn - existing IBX data-centre operations (21551 Beaumeade Circle); Equinix CH3 Chicago - existing IBX data-centre operations (1905 Lunt Avenue, Elk Grove Village); Equinix NY4 Secaucus - existing IBX data-centre operations (755 Secaucus Road); Equinix NY5 Secaucus - existing IBX data-centre operations (800 Secaucus Road); Equinix NY2 Secaucus - existing IBX data-centre operations (275 Hartz Way); Equinix NY11 Carteret - existing IBX data-centre operations (1400 Federal Boulevard); Equinix DA11 Dallas - existing IBX data-centre operations (1990 North Stemmons Freeway); Equinix SV3 Silicon Valley - existing IBX data-centre operations (1735 Lundy Avenue, San Jose); Equinix SV4 Silicon Valley - existing IBX data-centre operations (255 Caspian Drive, Sunnyvale); Equinix SV8 Silicon Valley - existing IBX data-centre operations (529 Bryant Street, Palo Alto); Equinix LA3 Los Angeles - existing IBX data-centre operations (1920 East Maple Avenue, El Segundo); Equinix PH1 Philadelphia - existing IBX data-centre operations (401 North Broad Street, Suite 990); Google Hamina data centre campus — existing data-centre operations; Meta Prineville Data Center — existing data-centre operations; Meta Altoona Data Center — existing data-centre operations; Meta Henrico Data Center — existing data-centre operations; NTT Hamburg 1 — existing colocation data-centre operations (Langenhorner Chaussee 44, 22335 Hamburg); NTT Sacramento CA2 — existing colocation data-centre operations (1200 Striker Ave, Sacramento, CA 95834); NTT Sacramento CA3 — existing colocation data-centre operations (1625 W National Dr, Sacramento, CA 95834); NTT Ashburn VA5 — existing colocation data-centre operations (21583 Megawatt Dr, Ashburn, VA 20147); TierPoint Dallas - Allen (DA2) — existing data-centre and colocation operations; TierPoint Dallas (DAL) — existing data-centre and colocation operations; TierPoint New York - Hawthorne (HW2) — existing data-centre and colocation operations. Refreshes Deutsche Telekom Industrial AI Cloud, Munich Tucherpark (partially operational); IIJ Shiroi DCC Phase 3 Server Building (under construction); Microsoft San Bovio Initial Development (under construction); Data Center MIL03 — proposed single-building data centre (MASE ID_VIP 10873) (announced); Kai Shin Satsumasendai AI Data Center — commercial campus (announced); Cavour Hyperscale Campus (Trino) (announced); Iron Mountain AMS-2 10 MW Expansion (under construction); Goodman AMS01 Phase 1 Current Development (under construction); Bitzero Namsskogan 2026 Power Infrastructure Expansion (under construction); Niger National Data Center PK5 Current Build (under construction); atNorth SWE04 Sollefteå mega site (announced).

`verified_construction_core/2026-11-07-research-hundredthirtythird`: **1150 sites and 1237 projects in 88 countries**. Adds BDx SIN1 — existing data-centre operations; Apple Waukee Data Center Campus — existing data center building (Project Morgan); Digital Realty Saint-Denis — PAR3 and PAR5 existing colocation data-centre operations (7-9 and 11-13 avenue des Arts et Métiers); Digital Realty PAR12 — existing colocation data-centre operations (16 avenue Joseph Froelicher, Ferrières-en-Brie); Digital Realty PAR6 — existing colocation data-centre operations (11-15 rue Galilée, Ivry-sur-Seine); Digital Realty MRS1 — existing colocation data-centre operations (40 avenue Roger Salengro, Marseille 3e); Digital Realty Madrid — MAD1 and MAD2 existing colocation data-centre operations (Calle Albasanz 71 and 73); Global Switch London — existing data-centre operations (London North, East India Dock House, and London East, Global Switch House); Global Switch Amsterdam — existing data-centre operations (Johan Huizingalaan 759); Global Switch Frankfurt — existing data-centre operations (Frankfurt North and South, Eschborner Landstraße 110); Telehouse TH2 Paris Voltaire — existing data-centre operations (137 boulevard Voltaire); Google Omaha (Douglas County) — existing data-centre campus operations; Google Papillion (Sarpy County) — existing data-centre campus operations; NTT Ashburn VA1 — existing colocation data-centre operations (44664 Guilford Dr, Ashburn, VA 20147); NTT Vienna 1 — existing colocation data-centre operations (Computerstraße 4, 1100 Wien); NTT Zurich 1 — existing colocation data-centre operations (Hofwisenstrasse 56, Rümlang); NTT Hillsboro HI1 — existing colocation data-centre operations (4050 NE Evergreen Rd, Hillsboro, OR 97124); NTT Silicon Valley SV1 — existing colocation data-centre operations (1160 Walsh Ave, Santa Clara, CA 95050); DataBank Westway Park Campus (HOU1-HOU3) — existing data-centre and colocation operations; DataBank DFW1 (400 South Akard) — existing data-centre, colocation and carrier-hotel operations; DataBank DFW2 North Dallas (Richardson) — existing data-centre and colocation operations.

`verified_construction_core/2026-11-11-research-hundredthirtyfourth` adds four physical sites:
Equinix's CH1/CH2/CH4 host at 350 E Cermak in Chicago, CH7 in Westmont, SV2 in Santa Clara,
and BX1 in Bruges near Bordeaux. Each uses the operator's published facility point and
30 September portfolio observation, with sourced facility specifications. The dataset now
contains **1,154 sites and 1,241 projects in 88 countries**.

Newer operator statements refresh STT Tokyo 1, KDDI Osaka Sakai, Datum FRN2 and Datum
Manchester MCR1/MCR2. Firstcolo FRA7 gains power-partnership context without changing its
construction date. Independent review kept planned KDDI testing separate from existing
operation; its container expansion and six other leads remain held for unresolved location
or date evidence.

`verified_construction_core/2026-11-11-research-hundredthirtyfifth` adds **30 physical sites
and 30 projects**, reaching **1,184 sites and 1,271 projects in 89 countries**. The pass
covers 12 US hosts; ten European sites including the first Bulgarian records; three
Tokyo sites, Jakarta JK1 and three Shanghai sites; and Kao Data's Kenwood Point development.
Lisbon LS1/LS2 and Shanghai SH2/SH3 each count as one campus. Carrier-hotel records describe
the admitted tenant operations, with shared-host aliases retained for future deduplication.

The 44 source projections add 42 evidence records and facility specifications. Quarter-end
portfolio observations remain dated 30 September; JK1 uses a 10 November operator statement.
Kao's 4 November construction record covers development/site works without asserting that
the main building has started. Its applicant grid point is traced to a public archived
planning form and checked against the live council register. Independent source and identity
reviews passed; all existing site/project rows and earlier published snapshots remain unchanged.

`verified_construction_core/2026-11-11-research-hundredthirtysixth` adds **30 physical sites
and 35 projects**, reaching **1,214 sites and 1,306 projects in 89 countries**. It covers
six US, eight European, seven Asian and nine Canadian hosts. Five additional projects
share the existing NY4, NY5, Great Oaks and 151 Front Street sites. Culpeper, Corvin Drive,
Manchester MA1/MA4, Manila MN1/MN2 and Mumbai MB2/MB3 are each counted as one campus.

The 61 source projections add 58 evidence records; one superseded locator record remains
in earlier snapshots. Facility specifications retain their individual IBX scope, and
quarter-end operating observations remain dated 30 September. Shaoguan's November utility
approval adds context without changing its announced status. Frankfurt FR2 gains explicit
campus scope using the same official address point, with zero displacement; FR13 admission
is deferred to the next snapshot. Independent source, identity and output reviews passed.
All previous status observations, coordinates and published snapshots are preserved.

`verified_construction_core/2026-11-11-research-hundredthirtyseventh` adds **16 physical
sites and 25 projects**, reaching **1,230 sites and 1,331 projects in 89 countries**.
Fourteen new hosts cover Brazil, Chile, Colombia, Mexico and Peru; two are in Warsaw.
Nine further projects share existing campuses in Querétaro, Frankfurt, Slough and
Saint-Denis. SP3/SP5x and ST1/ST2 each count as one campus, with specifications scoped
to each facility. SP5x is reconciled against the explicitly operating xScale portfolio.

The 39 source projections add 35 evidence records. All new operating observations
remain dated 30 September; older opening releases and regulator documents establish
identity without renewing status dates. Every existing project row and earlier
published snapshot is unchanged. Future SP7 and unresolved host relationships remain
in the research queue.

`verified_construction_core/2026-11-11-research-hundredthirtyeighth` adds **19 physical
sites and 27 operating projects**, reaching **1,249 sites and 1,358 projects in 89 countries**.
New hosts cover Australia, Japan, Korea, Poland, France, Turkey and Ireland; eight projects
join existing Frankfurt, Slough, Pantin, Saint-Denis and Alcobendas campuses. Native operator
records supply the new locators; inherited government campus anchors remain exact. Historical
operator and regulator documents resolve shared properties without refreshing status. All new
operating observations retain the 30 September 2026 portfolio date. The xScale admissions
reconcile the named regional list with the explicitly operational portfolio total. Facility
specifications remain individually attributed; unavailable or anomalous fields do not become
zero capacity. Earlier project rows and published snapshot bytes remain unchanged.

`verified_construction_core/2026-11-11-research-hundredthirtyninth` adds **six physical
sites and six operating projects**, reaching **1,255 sites and 1,364 projects in 90 countries**.
MC1 in Barka and SN1 in Salalah bring Oman into the Atlas. UAE additions cover the
DX1/DX3 Dubai Production City campus and the separate Khazna hosts of AD1 in Masdar
City and DX2 in Meydan. Facility specifications remain scoped to Equinix's space.
The 30 September portfolio observation does not replace SN1's historical 2024 opening.

DEN01 in Skovlunde uses CoreWeave's 27 October operating report and an exact national
address point joined to the municipal permit's parcel. Planned deployment and campus
capacity are not treated as fully commissioned. A 14 August CVC report refreshes
firstcolo FRA7's construction observation while preserving its identity and locator.
The 21 source projections add 19 evidence records; earlier published snapshots remain
unchanged. Ørslev, Agios Dimitrios and Jakarta 2A remain held for unresolved exact locations.

`verified_construction_core/2026-11-11-research-hundredfortieth` adds **three physical
sites and three operating projects**, reaching **1,258 sites and 1,367 projects in 90 countries**.
AC1 in Appolonia, the shared LG1/LG2 campus in Lekki and AB1 in Grand-Bassam use named
operator locators and the 30 September portfolio observation. Original operator and
government evidence distinguishes AB1 from ST DIGITAL's nearby newer facility.

Equinix HK5 is documented within Tower 2 of the existing MEGA Plus property, with its
facility specifications scoped separately. This adds supporting identity evidence without
changing the host's status date, locator or project count. The 13 source projections add
11 evidence records; all existing project rows and earlier published snapshots are unchanged.

`verified_construction_core/2026-11-11-research-hundredfortyfirst` adds **one physical
site and one project**: HKCOLO Telehouse Hong Kong CCC at 2 Chun Yat Street. Its
28 September operator report describes continued live operations during a cooling
contingency drill. The government address record matches HKCOLO and number 2;
nearby MEGA Plus, MEGA IDC and Global Switch remain separate hosts. April brochure
specifications retain their design scope and do not become measured demand.
MK Netzdienste FRA2 receives a municipal address point in place of its legacy
directory locator, moving the anchor 11 metres and preserving its 29 September
status observation. The snapshot contains **1,259 sites, 1,368 projects and 7,093
evidence records in 90 countries**. Earlier snapshots remain unchanged.

`verified_construction_core/2026-11-11-research-hundredfortysecond` adds **three
physical sites and three projects**: Lumenasu Kanaoka No.1 in Higashiosaka,
PureColo Alpharetta at 1001 Windward Concourse, and NTT Berlin 1 at
Nonnendammallee 15. Kanaoka records 19 October construction of the combined
data-centre and battery facility. Alpharetta records an existing customer-ready
facility on 15 October; its scheduled customer deployment remains unconfirmed.
Berlin 1 records live government-tenant connections on 1 October, without
asserting uninterrupted operation after a later, incompletely identified fire
report. All three locations use exact government address or parcel records.

The maincubes FRA03 locator now uses a registered equipment point assigned to
the named campus. Google Fort Wayne receives an explicit government campus
reference, and its unsupported retrieval-based status date is replaced with
the 11 December 2025 operating observation in Google's dated written statement.
These corrections preserve the existing sites and projects. The snapshot
contains **1,262 sites, 1,371 projects and 7,112 evidence records in 90 countries**.
All earlier published snapshots remain unchanged.

`verified_construction_core/2026-11-11-research-hundredfortythird` adds **one physical
site and one project**: Lightedge's proposed Boone colocation campus on Lakewood
Drive. The 2 November council proceedings confirm that it remains a proposal;
final site selection and construction are unconfirmed. The government address
locator represents street interpolation, with its datum conversion and unknown
overall positional accuracy documented. Two proposed buildings share one host.

Core Scientific Denton receives a campus address point in place of its city-level
reference. Its 5 November issuer presentation supports operating capacity without
asserting completion of every fit-out. CyrusOne Freestone retains announced status;
its unsupported retrieval-based date is corrected to a dated June ceremony report.
The ceremony and ambiguous works at the adjacent power plant do not establish
physical data-centre construction. The snapshot contains **1,263 sites, 1,372
projects and 7,122 evidence records in 90 countries**. Earlier snapshots remain
unchanged; eight unresolved candidates or claims are retained in the research holds.

`verified_construction_core/2026-11-11-research-hundredfortyfourth` adds **four physical
sites and four projects**: 1547's McAllen MCTX1 and Portland PTOR1, Yotta Greater Noida,
and Atos Andover. Dated operator or customer statements support existing commercial
operation. New openings, completed expansions and commissioned capacity are not inferred.
The locations use exact government address records or an explicit applicant campus
coordinate, with datum assumptions and unknown positional accuracy documented.

QScale Q01 retains its partially operational campus classification; its unsupported
October retrieval date is corrected to the June issuer report. Building B's separate
construction record and the shared location remain unchanged. The snapshot contains
**1,267 sites, 1,376 projects and 7,143 evidence records in 90 countries**. Earlier
snapshots remain unchanged; seven unresolved candidates remain in the research holds.

`verified_construction_core/2026-11-11-research-hundredfortyfifth` adds **six physical
sites and six projects**: AlohaNAP and DRFortress in Hawaii, Goodman Tsukuba Tech
Central in Japan, ASP DC Pori in Finland, and Asp K11 and M12 in Norway. Dated
primary sources support existing operation at the Hawaiian and Norwegian hosts,
construction of Tsukuba's first building, and initial site preparation at Pori.
Government address, parcel and campus references supply the locations, with
coordinate transformations and campus-level limitations retained in the evidence.

All prior sites and projects remain unchanged. One existing Goodman source gains
the new project's associations; 36 evidence records are added. The snapshot contains
**1,273 sites, 1,382 projects and 7,179 evidence records in 90 countries**. Earlier
snapshots remain unchanged. Panvel and PDG JH1 remain held for missing precise
location or sufficiently recent physical-status evidence.

`verified_construction_core/2026-11-11-research-hundredfortysixth` adds **two physical
sites and two projects**: NJFX's operating colocation campus in Wall Township,
New Jersey, and Era4's permitted Shelford Farm data centre in Canterbury, England.
NJFX's November 10 statement supports existing operation; it does not establish
completion of the newer liquid-cooled hall. Canterbury's October 15 planning
permission supports permitted status, with no construction-start claim.

NJFX uses a government address reference. Shelford uses the approved flood report's
explicit site-centre coordinate; the application form's different point remains
documented and unselected. Coordinate transformations and location limitations
remain in the evidence. All earlier sites, projects and snapshots are unchanged.
The snapshot contains **1,275 sites, 1,384 projects and 7,193 evidence
records in 90 countries**. Six other candidates remain held for missing precise
location or adequate status evidence.

`verified_construction_core/2026-11-11-research-hundredfortyseventh` adds **three physical
sites and three projects**: US Signal's operating IA01 facility in Waukee, Iowa;
its existing OR02 building in Hillsboro, Oregon; and Digital Realty's ROM1 first
phase under construction in Rome. Their supported observation dates are September
21, October 27 and October 19 respectively. Hillsboro's customer availability
remains pending; its acquisition does not establish operation.

Waukee uses the official county parcel matched to the municipal plan, Hillsboro
uses an exact state address point, and Rome uses the operator's native facility
coordinates. The evidence retains coordinate methods and unknown location
accuracy. All prior records and snapshots remain unchanged. The snapshot contains
**1,278 sites, 1,387 projects and 7,205 evidence records in 90 countries**.
Five other candidates remain held for unresolved location or status evidence.

`verified_construction_core/2026-11-11-research-hundredfortyeighth` adds Serverfarm's Clarksville campus
in Arkansas, under construction on October 30. Its location comes from the FAA's
filed ARK1 building point, corroborated by state parcel records.

Seven Teraco project dates are corrected from webpage modification dates to dated
operator observations. CT1's planned 2 MW expansion claim receives the same date
correction; its amount and planned stage remain unchanged. Earlier snapshots are
preserved. The dataset contains **1,279 sites, 1,388 projects and
7,213 evidence records in 90 countries**. Seven candidates remain held.

`verified_construction_core/2026-11-11-research-hundredfortyninth` adds three existing commercial hosts:
Atman WAW-2 in Warsaw, RadiusDC Phoenix I DC1 (phoenixNAP Phoenix), and Ascenty
Fortaleza 1 (FTZ01) in Maracanaú. Dated reports of installed equipment and live
customer services support operation. Government address and parcel records locate
Warsaw and Phoenix; Ascenty's technical sheet supplies its own coordinates and
retains its conflicting neighborhood wording.

All 1,279 prior sites and 1,388 projects remain unchanged. The snapshot contains
**1,282 sites, 1,391 projects and 7,223 evidence records in 90 countries**.
Qingyang, STT Noida NOI2 and AngoNAP II remain held for exact locators; the
Fukushima showroom is excluded from commercial-host coverage.

`verified_construction_core/2026-11-11-research-hundredfiftieth` adds ValorC3 BOI-1 in Boise, STG-1 in
St. George and OKC-1 in Oklahoma City, plus Angola Cables AngoNAP II in Fortaleza.
Recent operator and network-provider reports support existing commercial operation.
Government address records locate the US hosts; Fortaleza's municipal cadastral
parcel resolves AngoNAP II's previous locator hold. Coordinate transformations,
address interpolation and unknown positional accuracy remain explicit.

All 1,282 prior sites and 1,391 projects remain unchanged. The snapshot contains
**1,286 sites, 1,395 projects and 7,233 evidence records in 90 countries**.
Unresolved candidates and the Cologix ASH2 status-date concern remain documented
in the accompanying research holds.

`verified_construction_core/2026-11-11-research-hundredfiftyfirst` adds Element Critical Austin One,
Opcore PAR2/DC2, PAR3/DC3 and PAR5/DC5 near Paris, and CDC Hume Campus Two
in Canberra with a project limited to HU6 operations. Dated customer-workload,
service-restoration and operator disclosures establish operation. Government
address or installation records supply the locators, with coordinate transforms
and unknown positional accuracy recorded explicitly.

Five existing NEXTDC operating observations (B1, B2, M1, S1 and S6) are corrected
from the annual-results publication date to the explicit 30 June 2026 physical
observation date. Their identities, locations, roles and capacity fields remain
unchanged. The snapshot contains **1,291 sites, 1,400 projects and
7,253 evidence records in 90 countries**. Unresolved
candidates and remaining date concerns are retained in the research holds.

`verified_construction_core/2026-11-11-research-hundredfiftysecond` adds the OVHcloud Roubaix,
Strasbourg and Gravelines campuses, Cirion CUR1 in Curitiba, and Digital Realty
IAD24 with a completed Summit colocation expansion project. Recent provider
incident reports support the four operating hosts; Summit's dated statement
supports the completed expansion without claiming customer workloads or
commissioned capacity. Government installation records and operator-published
coordinates provide the locators. CUR1's historical coordinate retains its
unknown accuracy and unresolved municipal street-number discrepancy.

The existing CDC Marsden Park campus now uses a named government project point
in place of its legacy community-mapped polygon. This changes locator provenance
and scope, without claiming improved accuracy or changing its six-building
construction status. The separate operating MP1 phase is held for admission
against the corrected locator in the following snapshot. Historical snapshots
retain the original polygon and its evidence.

The snapshot contains **1,296 sites, 1,405 projects and 7,278
evidence records in 90 countries**. All unrelated project records remain unchanged.

`verified_construction_core/2026-11-11-research-hundredfiftythird` adds OVHcloud hosts in
Beauharnois, Vint Hill, Limburg, Erith and Warsaw. Dated operator incident reports
identify existing customer services at the selected facilities; government
address, parcel, planning and installation records provide scoped locators.
The observations do not establish opening dates, operating capacity or the
status of other buildings sharing a city or campus.

CDC Marsden Park MP1 is added as an operating project on the existing campus,
using its corrected government locator. The separate six-building construction
project remains unchanged. Six Sify records retain their physical statuses but
now use the prospectus's explicit June 30, 2025 observation date instead of
webpage modification or capture dates. No capacity metrics are added.

The snapshot contains **1,301 sites, 1,411 projects and
7,293 evidence records in 90 countries**. Historical snapshots and
all unrelated project records remain unchanged.

`verified_construction_core/2026-11-11-research-hundredfiftyfourth` adds OVHcloud Hillsboro HIL1.
The operator's November 10 service-restoration report establishes existing
operation, original address records identify the host, and the Oregon government
address point supplies its locator. No opening date or operating capacity is inferred.

Sify Chennai 02 and Noida 02 now use representative points derived from numeric
site coordinates in original government records, joined to the named facilities
through the issuer's property table. Their statuses, dates, roles and metrics are
unchanged. Coordinate accuracy and source datum remain unknown.

The existing Iron Mountain Amsterdam campus retains its exact point and
uncertainty. Its transformed Dutch government coordinate is now correctly
classified as a compiled reference, and its site-level locator evidence names the
selected source. The AMS-2 construction observation is unchanged. The reviewed
AMS-1 operating-phase proposal will inherit this corrected locator in a later update.

The snapshot contains **1,302 sites, 1,412 projects and
7,302 evidence records in 90 countries**. Historical snapshots and
all unrelated project records remain unchanged.

`verified_construction_core/2026-11-11-research-hundredfiftyfifth` adds Telia Helsinki Data Center
and ColoCrossing Buffalo BUF1. Dated customer service incidents establish existing
hosting, and original operator and customer records identify the facilities.
Municipal and Census address points provide locators with their transformation,
interpolation and unknown positional accuracy recorded.

Iron Mountain AMS-1 is added as an operating project on the existing
Amsterdam/Haarlem campus, inheriting its corrected locator and identity evidence.
The separate AMS-2 expansion retains its construction status. Telehouse Frankfurt's
existing point is unchanged; its projected-coordinate derivation is now correctly
classified as a compiled reference. No status, role or metric is changed.

The snapshot contains **1,304 sites, 1,415 projects and
7,314 evidence records in 90 countries**. Historical snapshots and
all unrelated project records remain unchanged.

`verified_construction_core/2026-11-11-research-hundredfiftysixth` adds the CtrlS Patna greenfield
property, OpenColo in Santa Clara, Digital Realty's Elk Grove Village campus with
a CH1 operating project, and Digital Park Ostend with a FRA14 operating project.
Original opening and customer incident records establish their dated operation.

Patna's government plan explicitly joins the current lease to former parcel C-16.
Its derived reference point retains the unresolved area differences and unknown
accuracy; it is not a current lease boundary. The other locators use a Census
address reference or original operator points, with their precision limits recorded.

Eight existing Frankfurt sites, covering thirteen projects, receive coordinate
provenance corrections. Their exact points, scope, uncertainty, physical status,
roles and metrics remain unchanged. The snapshot contains **1,308 sites, 1,419
projects and 7,330 evidence records in 90 countries**. Historical files and all
unrelated project records remain unchanged.

`verified_construction_core/2026-11-11-research-hundredfiftyseventh` adds CoreSite AT2 in
Marietta and West7Center in Los Angeles. Original customer incident records establish
dated operation; operator and property descriptions join the facilities to government
address references. Derived locator points retain their unknown positional accuracy.

Seven Global Switch records replace webpage modification dates with supported physical
observations: six use the annual report's December 31, 2025 reporting cutoff, and London
uses an April 27, 2026 statement about its live data-centre suite. Paris retains its
September 29 observation. Existing geometry, roles, capacity and historical evidence
remain unchanged. The snapshot contains **1,310 sites,
1,421 projects and 7,342 evidence records in 90 countries**.

`verified_construction_core/2026-11-11-research-hundredfiftyeighth` adds Intergate West in Tukwila,
Washington, and QTS Piscataway 1 in New Jersey. Original customer incident records
date existing operation; operator and customer facility descriptions join each host
to its exact government address reference. Derived locator points retain their
unknown positional accuracy. Existing records remain unchanged. The snapshot contains
**1,312 sites, 1,423 projects and
7,351 evidence records in 90 countries**.

`verified_construction_core/2026-11-11-research-hundredfiftyninth` adds Digital Realty DUB10 in
Dublin and Digital Parks Africa Samrand in South Africa, using dated customer
operating evidence and original operator points. Three CapitaLand India Trust
projects retain construction status with observations from the October 28 report.

The Amsterdam Science Park campus replaces its AMS9-specific address point with an
operator-published anchor at AMS17. Original brochures establish the shared campus;
the old address point remains identity evidence. The AMS17 operating project awaits
separate admission. The snapshot contains **1,314 sites,
1,425 projects and 7,365 evidence records in 90 countries**.

`verified_construction_core/2026-11-11-research-hundredsixtieth` adds HIVE Valenzuela in
Paraguay and an AMS17 operating project at the existing Amsterdam Science Park
campus. HIVE's filing supplies an October 31 operating observation; government
records identify the Valenzuela campus. Clouvider's November 3 onsite work supplies
AMS17's separate observation.

Yguazú's electrical expansion retains construction status with a November 9
observation. AMS9's date is corrected to February 23, 2024 using the original
engineering report; a webpage modification date had been mistaken for physical
evidence. The snapshot contains **1,315 sites,
1,427 projects and 7,373 evidence records in 90 countries**.

## 25 November 2026

HIVE's October 31 operating portfolio identifies Toronto at 15 City View Drive and
the existing Yguazú operation in Paraguay. Yguazú shares the mapped campus with the
electrical expansion already recorded there. In Padua, Planetel's designer confirmed
completion of TERRA-1 on November 18. The city address register locates the facility
at Via Vigonovese 52A.

Sify's FY2026 report identifies six existing facilities in its operating portfolio.
The roster covers a reporting year, so each facility keeps its prior status date.

NEXTDC's November 20 operating roster adds eight Australian facilities and places
the M4 Melbourne and S7 Sydney developments on hold. Teraco identifies operating
labs at Digital Realty's Cloud House in London, NRT12 in Inzai and ACC6 in Ashburn.
El Corte Inglés confirms Kumo's Murcia facility was operating on November 17.
Digital Core REIT reported occupied space at BUR10 in Burbank and LAX11 in
El Segundo on September 30. It sold its interest in LAX11 on November 3.

The September 30 filing also identifies occupied facilities in Santa Clara and
Markham. NEXTDC's November roster confirms operations at NE1 in Newman and at
the existing KL1 campus in Kuala Lumpur. Australia's national address register
supplies property or frontage points for Newman, M2 and M3 in Melbourne, and S3
in Sydney. NEXTDC lists all three metropolitan facilities as operating alongside
continuing fit-out work. At M3, its November 11 construction update identifies
Stages 1 and 2 as operating.

In Sweden, EcoDataCenter's site managers reported four operating data centres
in Falun and three under construction in Borlänge on November 18. The county
register locates both campuses. Its Borlänge record places the facility at the
former Kvarnsveden mill, 4.4 km from the town-centre point previously used.
In Japan, Nomura announced a container data centre at Landport Takatsuki, and
OPTAGE's OC1 facility in Osaka gained Megaport service on October 27. In Christchurch,
Environment Canterbury identifies Datacom's Gloucester Data Centre at 61–67
Gloucester Street, linking the operator's address to the official civic point at 61.

In Pando, Uruguay, Antel names its José Luis Massera campus inside the industrial
park. Its locator uses the campus mapped by OpenStreetMap contributors. In São
Paulo, Brazil's census address register identifies Matrix at Rua José Abrantes 186,
the facility now operated by SBA Edge. In Tukwila, the operator's SEA2 facility and the
former Cyxtera SE4 share the same address and site record. Tainan’s municipal
register places Chunghwa Telecom’s Zhongshan IDC at 207 Zhongshan Road in
West Central District.

At Panama Pacífico, KIO reported construction on its second data hall in November.
At Ponte San Pietro, Aruba’s operating buildings A, B and C share a campus with
its planned building D. In Hillsboro, the regional address register and city inventory distinguish
EdgeConneX POR01 from POR02 and from a neighbouring property sold for manufacturing.
Shaoguan’s November 24 project review identified China Mobile’s Phase 2 and China
Telecom’s Shaotang campus as under construction. China Mobile’s separate Shaotang
project was still in preparation.

Saragon’s November 23 release distinguishes ten operating US facilities from three
pending purchases. Exhibit A of the seller’s SEC filing identifies the ten by address.
In Auckland, the November 13 completeness decision for 100 Halsey Street covers an
application that places a data centre in Building 2. Resource consent is still pending.

## 25 October 2026

`verified_construction_core/2026-10-25-research-sixtysecond` adds three commercial sites and
refreshes Sandy Ridge: **656 sites and 698 projects in 63 countries**.

- Grand Ming's iTech Tower 3.1 in Fanling records remaining development and fit-out, reported
  18 September. Its first two phases were delivered to Amazon in December 2025.
- iTech Tower 3.2 records construction at a separate Fanling property on the same report date.
  The proposed Amazon purchase remains conditional for both properties. Their official lots
  are separated by about 90 metres; labelled lot-centroid markers do not assert building outlines.
- Ariake TK2 in Tokyo is announced on 7 September, with 32,972.49 square metres of planned
  gross floor area and a March 2027 construction-start target. A photographed developer notice
  matches all five official lots to Ariake 3-5-1. The GSI point marks the shared parent property,
  including a separate hotel that is excluded from the Atlas project. The newer government
  specifications supersede the earlier notice's dimensions; no operator is inferred from TK2.
- Sandy Ridge retains its existing site, project and lot polygon. A 21 October government
  report confirms construction has commenced; it does not establish the actual start day.

All earlier evidence and the 231 original source records remain intact. The 22 inherited
untracked source files are unchanged. New additions remain focused on commercial data centres.

`verified_construction_core/2026-10-25-research-sixtythird` adds four commercial sites:
**660 sites and 702 projects in 63 countries**.

- SUNeVision MEGA Fanling is operating, reported 1 September. The government waste-programme
  register bridges its name to 11 On Chuen Street; the issuer lease and cadastral records locate
  FSSTL 2. Its page includes the reported 129,000 sq ft floor area and single-cloud-customer model.
- MEGA Plus is operating on the same report date, at 299 Wan Po Road / TKOTL 122. It has a
  reported 474,000 sq ft floor area and 2017 service year. The separately named MEGA IDC on
  TKOTL 131 remains unchanged; the properties abut but do not overlap.
- HND12 Toyosu is announced from the developer’s 6 August neighbourhood briefing: approximately
  24,000 m² over six floors, with MC Digital Realty as intended operator. The primary briefing
  gives the exact Toyosu 5-4-9 address and both lots. Construction in 2027–2029 and phased
  operations from August 2029 onward remain forecasts. The GSI marker identifies the property.
- CIDC Ulanqab records existing campus operations from its operations head’s 17 October account
  of model-training workloads. The original 2026 environmental filing locates its northwest
  substation inside the named campus. The marker retains the filing’s unspecified datum and
  unknown survey accuracy; renewable-generation MW and substation MVA are not IT capacity.

All 656 earlier sites, 698 projects and 3,572 evidence records remain. The original source
snapshot and identity mapping are unchanged. Nansha Dawen remains held for an exact property
match; its new filing does not bridge No.18-1 to the older No.22 or No.28 sites.


`verified_construction_core/2026-10-25-research-sixtyfourth` adds four commercial sites:
**664 sites and 706 projects in 63 countries**.

- Equinix HK6 in Tsuen Wan records continuing operations from a named operator director’s
  7 September account. Its exact government address point matches 18 Sha Tsui Road. The page
  includes 3,865 m² of colocation space and liquid-cooling specifications. Conflicting first-phase
  cabinet counts remain unresolved; the 3,550-cabinet full-buildout target is explicitly a forecast.
- Equinix Osaka OS3 records operations from the 21 October announcement of a service inside the
  live commercial facility. The record covers the existing host, not a separate testing installation.
  Its operator map point is corroborated by the exact GSI address at the Keihanshin OBP Building.
- Huawei Ulanqab Phase 3 DC5 records electrical and mechanical fit-out on 24 October. The
  contractor reports across a combined DC5/DC4 contract; only DC5 is admitted. A government
  map identifies the Phase 3 parent property, independently matched to georeferenced imagery.
  The marker does not identify DC5 itself. Phase 4 and whole-building commissioning are excluded.
- VNET Ulanqab Zero-Carbon Computing Center Phase 1 A2 remains under construction at the
  reported 24 October final-acceptance stage. A separate government environmental filing links
  its dedicated Zhilian No.1 substation to the named campus. The feeder-endpoint marker locates
  that campus, not A2. Joint A2/A3 certification capacity is not allocated to one building.

All 660 prior sites, 702 projects and 3,590 evidence records remain, with the original source
snapshot and identity mapping unchanged. Kodaira’s three newly captured municipal documents
still do not establish the DayOne-to-property identity bridge, so the candidate remains held.

For a source used as the locator, set `summary_scope: "facility"` in its reviewed source
projection only when the summary has been written for the public facility page. The renderer
then displays that explicitly selected context with its citation. Map-only sources, geometry-only
roles and superseded status prose remain excluded. OS3 uses this to display its 7,467 m²
colocation area and cooling and power specifications from the operator page.
