"""Deterministic, date-based updates to the Atlas's published tables.

Existing observations retain their dates. New admissions need a recent primary
observation and an explicitly scoped locator. Inputs contain compact factual
projections, not copies of third-party pages. Earlier datasets are never edited.
"""

from __future__ import annotations

import copy
import csv
import hashlib
import io
import json
import math
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit
from uuid import NAMESPACE_URL, uuid5

from .models import LifecycleStatus, OperatingModel, projected_evidence_id
from .public_site import CDLA_LICENSE_FILE, CDLA_PERMISSIVE, validate_dataset
from .verified_construction_core import (
    EFFICIENCY_METRICS, ENERGY_METRICS, METRIC_UNITS, POWER_METRICS, VerifiedConstructionCoreError,
    _validate_typed_observation,
)


class UpdateError(ValueError):
    """An update cannot be applied without losing its evidence or identity."""


INITIAL_WATER_METRICS = {"annual_water_withdrawal_m3", "annual_water_consumption_m3"}
WATER_DISCHARGE = "annual_water_discharge_m3"
WATER_METRICS = INITIAL_WATER_METRICS | {WATER_DISCHARGE}
WATER_UNKNOWN_REASON = "no reported annual facility water volume"
UPDATE_METRIC_UNITS = {**METRIC_UNITS, "wue": "L/kWh", **dict.fromkeys(WATER_METRICS, "m³/year")}

ACTIVE_STATUSES = {
    "site_preparation", "clearing", "civil_works", "foundations", "shell",
    "mep_electrical", "commissioning", "under_construction", "expansion",
}
# Keep this original schema set when reproducing updates that predate lifecycle expansion.
LEGACY_STATUS_VALUES = ACTIVE_STATUSES | {"operational", "paused", "cancelled", "repurposed", "decommissioned", "demolished"}
PLANNED_STATUSES = {LifecycleStatus.ANNOUNCED.value, LifecycleStatus.PERMITTED.value}
# Codes carried by imported source records (the 13 October consolidation). Neither is an admission
# status (the documented admissions are announced, permitted, construction, completed and
# operating), and no other record can move to them; a record that has one can be moved to any
# other recognised status.
# "partially_operational" is an operating status: part of the project operates, which says nothing
# about the remaining phases. A record that has it can also be refreshed with a newer dated primary
# observation of the same status.
# "proposed" means that announcement, permission and physical work are not established
# (site/vocabulary.json), so no update can set it: a dated primary source that identifies the
# project establishes "announced", which is how a proposed record is refreshed.
PARTIALLY_OPERATIONAL = "partially_operational"
PROPOSED = LifecycleStatus.PROPOSED.value
PROPOSED_REFUSAL = (
    "proposed means announcement, permission and physical work are not established, so no dated source "
    "can establish it: record a primary source that identifies the project as announced or another status"
)
STATUS_VALUES = LEGACY_STATUS_VALUES | PLANNED_STATUSES | {LifecycleStatus.COMPLETED.value, PARTIALLY_OPERATIONAL}
ADMISSION_STATUSES = ACTIVE_STATUSES | PLANNED_STATUSES | {LifecycleStatus.COMPLETED.value, LifecycleStatus.OPERATIONAL.value}
# Statuses a dated operating-status entry or a firsthand participant statement can establish.
OBSERVED_STATUSES = ACTIVE_STATUSES | {LifecycleStatus.OPERATIONAL.value, PARTIALLY_OPERATIONAL}
FIRSTHAND_REPORT_KINDS = {"news", "analyst_report"}
PROJECT_RECORD_POSTURE = "authoritative_project_record_plus_scoped_location"
PHYSICAL_OBSERVATION_POSTURE = "authoritative_physical_observation_plus_reviewed_site_locator"
REVIEWED_LOCATOR_SCOPES = {"project_locator", "reviewed_site_locator", "campus_locator"}
ROOT = Path(__file__).resolve().parents[1]
# From this update date, a new or corrected locator may not copy coordinates from a map service or
# directory whose terms forbid reuse in another dataset. Earlier updates still reproduce unchanged;
# their locators can be replaced with locator_corrections.
LOCATOR_SOURCE_POLICY_DATE = date(2026, 11, 7)
MAP_SERVICE_DOMAINS = (
    ("waze.com", "Waze"), ("maps.apple.com", "Apple Maps"), ("here.com", "HERE"), ("peeringdb.com", "PeeringDB"),
    ("map.baidu.com", "Baidu Maps"), ("amap.com", "Amap"), ("map.naver.com", "Naver Map"), ("naver.me", "Naver Map"),
    ("map.kakao.com", "Kakao Map"), ("kko.to", "Kakao Map"), ("map.qq.com", "Tencent Maps"), ("2gis.ru", "2GIS"),
    ("2gis.com", "2GIS"),
)
MAP_SERVICE_METHOD_TERMS = (
    ("google_map", "Google Maps"), ("google map", "Google Maps"), ("googlemap", "Google Maps"),
    ("native_google", "Google Maps"), ("google_embed", "Google Maps"), ("waze", "Waze"), ("peeringdb", "PeeringDB"),
    ("yandex_map", "Yandex Maps"), ("yandex_placemark", "Yandex Maps"), ("baidu_map", "Baidu Maps"),
    ("amap_", "Amap"), ("gaode", "Amap"), ("naver_map", "Naver Map"), ("kakao_map", "Kakao Map"),
    ("bing_map", "Bing Maps"), ("apple_map", "Apple Maps"),
)
# A corrected point farther than this from the old one describes a different site. Imported
# reference points only name a town, county or region, so the campus can be farther from them.
MAX_LOCATOR_CORRECTION_METRES = 25_000
COARSE_REFERENCE_CORRECTION_METRES = {"locality": 50_000, "admin2": 200_000, "admin1": 1_000_000}


def _require(condition, message):
    if not condition:
        raise UpdateError(message)


def _json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _date(value):
    _require(isinstance(value, str), "date must be an ISO date string")
    result = date.fromisoformat(value)
    _require(result.isoformat() == value, "date must be YYYY-MM-DD")
    return result


def _text(value, label):
    _require(isinstance(value, str) and bool(value.strip()), f"missing {label}")
    return value


def _path(root, value):
    path = root / value
    _require(not Path(value).is_absolute() and ".." not in Path(value).parts, "unsafe input path")
    _require(path.resolve().is_relative_to(root.resolve()), "input escapes repository")
    return path


def _csv_bytes(rows, fields):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode()


def _source(row, updated, *, is_v2):
    for field in ("id", "kind", "title", "source_url", "publisher", "source_family", "license", "attribution", "summary"):
        _text(row.get(field), f"source {field}")
    url = urlsplit(row["source_url"])
    _require(url.scheme in {"http", "https"} and url.hostname and not url.username, "source URL must be public HTTP(S)")
    published = row.get("published_at")
    if published:
        _require(_date(published) <= updated, "source publication is after update date")
    retrieved = datetime.fromisoformat(row["retrieved_at"].replace("Z", "+00:00"))
    _require(retrieved.tzinfo is not None and retrieved.date() <= updated, "invalid source retrieval date")
    if published:
        _require(_date(published) <= retrieved.date(), "source capture predates publication")
    digest = row.get("content_hash", "")
    _require(len(digest) == 64 and all(c in "0123456789abcdef" for c in digest), "source needs a SHA-256 content hash")
    if "source_feature_id" in row:
        _require(is_v2, "feature-scoped evidence requires a v2 update")
        feature_id = _text(row["source_feature_id"], "source feature ID")
        extraction = row.get("extraction")
        _require(isinstance(extraction, dict) and extraction.get("feature_id") == feature_id,
                 "source feature ID must match the extracted feature")
        if "source_license" in extraction:
            _require(extraction["source_license"] == row["license"], "source license must match the extracted feature license")
    return {
        "evidence_id": projected_evidence_id(row["source_url"], digest, row.get("source_feature_id")),
        **{key: row.get(key, "") for key in (
            "kind", "title", "source_url", "publisher", "source_family", "license",
            "attribution", "published_at", "retrieved_at", "content_hash",
        )},
        "roles_json": "[]", "project_ids_json": "[]",
    }


def _certified_completion(spec, source, details, project_key):
    award = details.get("constructed_facility_award")
    _require(isinstance(award, dict) and spec["value"] == LifecycleStatus.COMPLETED.value
             and award.get("certification_type") == "constructed_facility"
             and award.get("assessment_type") in ("initial_assessed_award", "assessed_recertification"),
             "certificate status requires an assessed constructed-facility award for completed status")
    for field in ("certificate_id", "issuer", "scheme_owner", "certified_scope", "assessment_review", "identity_review"):
        _text(award.get(field), f"constructed-facility award {field}")
    _require(source["publisher"] in (award["issuer"], award["scheme_owner"]),
             "certificate source must be the original issuer or scheme owner")
    url = urlsplit(source["source_url"])
    _require(award.get("award_url") == source["source_url"] and (url.path.strip("/") or url.query),
             "certificate source must identify the original award record")
    _require(award.get("project_stable_key") == project_key,
             "constructed-facility award must cover the selected project")
    _require(award.get("award_date") == spec["as_of"] == details.get("source_observation_date")
             and details.get("source_observation_date_precision") == "day",
             "certificate observation must match the explicitly dated assessment award")
    _text(details.get("date_semantics"), "source observation date semantics")


def _planning_application(spec, source, details, project_key):
    application = details["planning_application"]
    _require(source["kind"] == "government_planning_record", "planning application requires an official planning register")
    _require(isinstance(application, dict) and spec["value"] == LifecycleStatus.ANNOUNCED.value
             and application.get("event_type") in ("application_received", "application_filed")
             and application.get("scope") == "data_center_development",
             "planning application must document a filing for the data-center development at announced status")
    for field in ("reference", "activity", "identity_review"):
        _text(application.get(field), f"planning application {field}")
    url = urlsplit(source["source_url"])
    _require(application.get("record_url") == source["source_url"] and (url.path.strip("/") or url.query),
             "planning application must link the original register record")
    _require(application.get("project_stable_key") == project_key, "planning application must cover the selected project")
    _require(application.get("application_date") == spec["as_of"] == details.get("source_observation_date")
             and details.get("source_observation_date_precision") == "day",
             "planning application observation must match the exact filing or receipt day")
    _text(details.get("date_semantics"), "source observation date semantics")


def _status(spec, sources, updated, *, project_key, is_v2, source_details, admission=False):
    observed = _date(spec["as_of"])
    _require(spec["value"] != PROPOSED, PROPOSED_REFUSAL)
    _require(spec["value"] in STATUS_VALUES, "unrecognized project status")
    _require(observed <= updated, "future status observation")
    if admission:
        _require(spec["value"] in ADMISSION_STATUSES,
                 "new admission needs an announced, permitted, construction, completed or operational project")
        _require((updated - observed).days <= 90, "new admission observation is older than 90 days")
    source = sources[spec["source_id"]]
    details = source_details[spec["source_id"]]
    certificate = source["kind"] == "certification_registry"
    if certificate:
        _require(is_v2, "certification registry status requires a v2 update")
        _certified_completion(spec, source, details, project_key)
    else:
        _require("constructed_facility_award" not in details, "certificate status requires a certification registry source")
    filing = "planning_application" in details
    if filing:
        _require(is_v2, "planning application status requires a v2 update")
        _planning_application(spec, source, details, project_key)
    if source.get("published_at"):
        _require(observed <= _date(source["published_at"]), "observation postdates its source")
    else:
        # An explicit event date on an undated page is separate from its retrieval date.
        _require(details.get("source_observation_date") and
                 details.get("source_observation_date_precision") == "day" and
                 (spec["value"] in OBSERVED_STATUSES or certificate or filing),
                 "status observation needs a dated source")
        _text(details.get("date_semantics"), "source observation date semantics")
        _require(_date(details["source_observation_date"]) == observed,
                 "status must match the explicit source observation date")
        retrieved_day = datetime.fromisoformat(source["retrieved_at"].replace("Z", "+00:00")).date()
        _require(observed <= retrieved_day, "source capture predates observation")
    if source["kind"] in FIRSTHAND_REPORT_KINDS:
        # A named project participant's firsthand statement can be primary
        # evidence inside a report. Ordinary reporting and syndicated summaries
        # do not qualify, and the original source kind is preserved.
        firsthand = details.get("firsthand_status_statement", {})
        _require(firsthand.get("basis") == "attributed_project_participant_statement"
                 and source.get("published_at")
                 and spec["value"] in OBSERVED_STATUSES | {"completed"},
                 "status observation needs a primary source or reviewed firsthand physical-status statement")
        for field in ("speaker", "speaker_role", "project_identity", "statement", "date_semantics", "review"):
            _text(firsthand.get(field), f"firsthand status {field}")
        _require(firsthand.get("observed_on") == spec["as_of"]
                 and firsthand.get("supported_status") == spec["value"],
                 "firsthand statement must support the selected status and observation date")
    elif not (certificate or filing):
        _require(source["kind"] in {"company_disclosure", "government_record", "regulatory_filing"}, "status observation needs a primary source")
    _text(spec.get("summary"), "project status summary")
    if spec["value"] == LifecycleStatus.PERMITTED.value:
        _require(spec.get("permit_scope") == "data_center_development", "permit must cover data-center development, not ancillary infrastructure")
        _require(spec.get("permit_type") in {"planning_permission", "building_permit", "construction_permit"}, "permit must authorize the planned development or building works")
        _require(spec.get("permit_decision") == "granted", "permitted status needs a granted decision")
        _text(spec.get("permit_reference"), "permit reference")
        _text(spec.get("permit_identity_review"), "permit identity review")
    if certificate:
        return "constructed_facility_certification", "physical_status"
    if filing:
        return "official_planning_application", "announcement"
    if source["kind"] in FIRSTHAND_REPORT_KINDS:
        return "attributed_firsthand_physical_status_report", "physical_status"
    if spec["value"] == LifecycleStatus.ANNOUNCED.value:
        return "authoritative_project_announcement", "announcement"
    if spec["value"] == LifecycleStatus.PERMITTED.value:
        return "authoritative_construction_permit", "permit"
    return "authoritative_physical_status_update", "physical_status"


def _metric_observation(item, source, details, category, allowed_metrics):
    _require("evidence_id" not in item, f"{category} observation must cite source_id")
    observation = {key: value for key, value in item.items() if key not in {"project_stable_key", "source_id"}}
    observation["evidence_id"] = source["evidence_id"]
    try:
        _validate_typed_observation(observation, allowed_metrics, metric_units=UPDATE_METRIC_UNITS)
    except (VerifiedConstructionCoreError, TypeError) as exc:
        raise UpdateError(f"invalid {category} observation: {exc}") from exc
    if observation["metric"] == "pue":
        _require(observation["low"] >= 1, "PUE must be at least one")
    _text(observation["notes"], f"{category} observation scope")
    _require(observation["stage"] != "unknown" and observation["method"] != "unknown",
             f"{category} observation needs a known stage and method")
    _validate_metric_dates(observation, source, details, category)
    return observation


def _validate_metric_dates(observation, source, details, category):
    observed = _date(observation["as_of_date"])
    measured_annual = category in {"annual_energy", "annual_water"} and observation["stage"] == "measured"
    if measured_annual:
        _require(observation["target_date"] is None, f"measured {category.replace('_', ' ')} must not have a target date")
    if observation["target_date"] is not None:
        _date(observation["target_date"])
    if source.get("published_at"):
        _require(observed <= _date(source["published_at"]), f"{category} observation postdates its source")
    if category in {"annual_energy", "annual_water", "efficiency"} and "source_reporting_period" in details:
        period = details["source_reporting_period"]
        quarter = {(3, 31): 1, (6, 30): 2, (9, 30): 3, (12, 31): 4}.get((observed.month, observed.day))
        matches_period = ((category == "efficiency" and quarter is not None and period == f"{observed.year}-Q{quarter}")
                          or (quarter == 4 and period == str(observed.year)))
        _require(matches_period and observation["stage"] == "measured" and observation["target_date"] is None,
                 f"{category} observation must use the end of its measured reporting period")
        _text(details.get("date_semantics"), f"{category} reporting period semantics")
    elif measured_annual or not source.get("published_at"):
        _require(details.get("source_observation_date") == observation["as_of_date"]
                 and details.get("source_observation_date_precision") == "day",
                 f"{category} source needs an explicit observation date")
        _text(details.get("date_semantics"), f"{category} source observation date semantics")
    retrieved = datetime.fromisoformat(source["retrieved_at"].replace("Z", "+00:00")).date()
    _require(observed <= retrieved, f"{category} observation postdates its capture")


def _site_from_project(project, name):
    shared = (
        "site_id", "physical_site_stable_key", "country", "country_iso_a2", "latitude", "longitude",
        "geometry_json", "geometry_type", "horizontal_uncertainty_metres", "horizontal_uncertainty_unknown_reason",
        "verification_posture", "independent_imagery_verification",
    )
    site = {key: project[key] for key in shared}
    site.update(name=name, project_count="1", oldest_status_as_of=project["status_as_of"], newest_status_as_of=project["status_as_of"])
    lists = {
        "geometry_source_entity_kinds": "geometry_source_entity_kind", "geometry_derivations": "geometry_derivation",
        "geometry_methods": "geometry_method", "geometry_scope_classes": "geometry_scope_class",
        "geometry_authority_classes": "geometry_authority_class", "geometry_use_scopes": "geometry_use_scope",
        "geometry_precision_scopes": "geometry_precision_scope", "geometry_evidence_ids": "geometry_evidence_id",
        "project_ids": "project_id", "project_stable_keys": "project_stable_key",
        "statuses": "last_observed_physical_status", "imagery_review_outcomes": "imagery_review_outcome",
    }
    site.update({key + "_json": _json([project[field]]) for key, field in lists.items()})
    return site

def _shared_address_identity(item, projects, evidence, sources, details):
    """Verify both project identities before reusing a legacy government campus address."""
    locator = item["locator"]
    donor = projects.get(locator.get("reuse_from_project_id"))
    review = item["campus_address_review"]
    _require(isinstance(review, dict) and donor is not None and "geometry_evidence_ids" in locator,
             "a shared campus address review needs an inherited locator and its complete evidence bundle")
    _require(donor["geometry_use_scope"] == "reviewed_site_locator" and donor["geometry_type"] == "Point"
             and donor["geometry_source_entity_kind"] == "campus" and donor["geometry_scope_class"] == "government_address_point"
             and (donor["geometry_authority_class"], donor["geometry_derivation"]) in {
                 ("official_source", "direct_geometry"), ("compiled_reference", "coordinate_transform")},
             "shared address review requires a reviewed government campus address point")
    point = evidence.get(donor["geometry_evidence_id"])
    previous = evidence.get(_text(review.get("baseline_identity_evidence_id"), "baseline address identity evidence"))
    primary_kinds = {"company_disclosure", "government_record", "regulatory_filing"}
    identity_roles = set(json.loads(previous["roles_json"])) if previous else set()
    _require(point and point["kind"] == "government_record" and previous and previous["kind"] in primary_kinds
             and previous["source_url"] != point["source_url"] and donor["project_id"] in json.loads(previous["project_ids_json"])
             and identity_roles and identity_roles <= {"context:identity", "context:geometry_identity"},
             "shared campus address needs separate identity evidence linked to the baseline project")
    alias = _text(review.get("project_identity_source_id"), "new project campus address source")
    source = sources.get(alias)
    _require(source and source["kind"] in primary_kinds
             and source["source_url"] not in {previous["source_url"], point["source_url"]},
             "shared campus address needs a separate primary source for the new project")
    address = _text(review.get("civic_address"), "shared civic address")
    expected = {
        "project_stable_key": item["project_stable_key"],
        "physical_site_stable_key": donor["physical_site_stable_key"],
        "geometry_evidence_id": point["evidence_id"],
        "baseline_identity_evidence_id": previous["evidence_id"],
        "civic_address": address,
    }
    extraction = details[alias].get("extraction")
    _require(isinstance(extraction, dict) and extraction.get("shared_campus_address") == expected,
             "new project source must identify the project, campus and selected civic address")
    return alias


def _inherited_campus_locator(locator, site, baseline_projects, baseline_evidence, *, reviewed_address=False):
    """Reuse a pinned baseline locator, without reinterpreting its legacy sources."""
    allowed = {"reuse_from_project_id", "geometry_evidence_id", "geometry_evidence_ids", "geometry_identity_evidence_ids",
               "scope", "identity_review"}
    _require(set(locator) <= allowed, "inherited campus locator does not permit geometry or provenance overrides")
    _require(site is not None, "locator inheritance requires an existing baseline site")
    reference_id = _text(locator.get("reuse_from_project_id"), "baseline locator project reference")
    reference = baseline_projects.get(reference_id)
    _require(reference is not None, "locator reference must name a baseline project")
    _require(reference["site_id"] == site["site_id"]
             and reference["physical_site_stable_key"] == site["physical_site_stable_key"],
             "locator reference must belong to the same baseline site")
    scope = "reviewed_site_locator" if reviewed_address else "campus_locator"
    _require(locator.get("scope") == reference["geometry_use_scope"] == scope,
             "locator inheritance requires campus scope")
    _text(locator.get("identity_review"), "locator identity review")
    _require(reference["geometry_type"] in {"Point", "Polygon"}
             and json.loads(reference["geometry_json"])["type"] == reference["geometry_type"],
             "only baseline Point or Polygon campus locators can be inherited")
    scalar_fields = ("latitude", "longitude", "geometry_json", "geometry_type",
                     "horizontal_uncertainty_metres", "horizontal_uncertainty_unknown_reason")
    _require(all(reference[field] == site[field] for field in scalar_fields),
             "baseline project and site locator geometry, coordinates and uncertainty must agree exactly")
    provenance_fields = {
        "geometry_source_entity_kinds": "geometry_source_entity_kind", "geometry_derivations": "geometry_derivation",
        "geometry_methods": "geometry_method", "geometry_scope_classes": "geometry_scope_class",
        "geometry_authority_classes": "geometry_authority_class", "geometry_use_scopes": "geometry_use_scope",
        "geometry_precision_scopes": "geometry_precision_scope", "geometry_evidence_ids": "geometry_evidence_id",
    }
    explicit_bundle = "geometry_evidence_ids" in locator
    _require(all(json.loads(site[field + "_json"]) == [reference[target]]
                 for field, target in provenance_fields.items()
                 if not (explicit_bundle and field == "geometry_evidence_ids")),
             "baseline project and site locator provenance and precision must agree exactly")
    geometry_id = _text(locator.get("geometry_evidence_id"), "inherited geometry evidence ID")
    _require(geometry_id == reference["geometry_evidence_id"], "inherited geometry evidence ID must match the baseline project")
    geometry_ids = [geometry_id]
    if explicit_bundle:
        geometry_ids = locator["geometry_evidence_ids"]
        site_geometry_ids = json.loads(site["geometry_evidence_ids_json"])
        for values, label in ((geometry_ids, "inherited"), (site_geometry_ids, "baseline site")):
            _require(isinstance(values, list) and bool(values)
                     and all(isinstance(value, str) and value.strip() for value in values)
                     and len(values) == len(set(values)),
                     f"{label} geometry evidence IDs must be a nonempty unique list")
        _require(geometry_id in geometry_ids, "inherited geometry evidence bundle must include its primary evidence")
        _require(set(geometry_ids) == set(site_geometry_ids),
                 "inherited geometry evidence bundle must match the exact baseline site bundle")
    identity_ids = locator.get("geometry_identity_evidence_ids")
    _require(isinstance(identity_ids, list) and all(isinstance(value, str) and value for value in identity_ids)
             and len(identity_ids) == len(set(identity_ids)), "inherited geometry identity evidence IDs must be an explicit unique list")
    for evidence_id, role in [(value, "geometry") for value in geometry_ids] + [(value, "context:geometry_identity") for value in identity_ids]:
        evidence = baseline_evidence.get(evidence_id)
        _require(evidence is not None, "inherited locator evidence must exist in the baseline")
        _require(reference_id in json.loads(evidence["project_ids_json"])
                 and role in json.loads(evidence["roles_json"]),
                 "inherited locator evidence must have its baseline project association and geometry role")
    if explicit_bundle:
        expected_geometry_ids = {evidence_id for evidence_id, evidence in baseline_evidence.items()
                                 if reference_id in json.loads(evidence["project_ids_json"])
                                 and "geometry" in json.loads(evidence["roles_json"])}
        _require(set(geometry_ids) == expected_geometry_ids,
                 "inherited locator must pin all baseline project geometry evidence")
    _require(baseline_evidence[geometry_id]["source_url"] == reference["geometry_source_url"],
             "inherited geometry source URL must match the baseline evidence")
    expected_identity_ids = {evidence_id for evidence_id, evidence in baseline_evidence.items()
                             if reference_id in json.loads(evidence["project_ids_json"])
                             and "context:geometry_identity" in json.loads(evidence["roles_json"])}
    _require(set(identity_ids) == expected_identity_ids,
             "inherited locator must pin all baseline geometry identity evidence")
    fields = scalar_fields + tuple(provenance_fields.values()) + ("geometry_source_url",)
    return {field: reference[field] for field in fields}, [*geometry_ids, *identity_ids]



def _map_service(url, method):
    """Name the map service or directory a locator was copied from, if its terms forbid reuse."""
    parts = urlsplit(url)
    host = (parts.hostname or "").lower().removeprefix("www.")
    path = parts.path.lower()
    labels = host.split(".")
    if "google" in labels and (labels[0] == "maps" or path.startswith("/maps")
                               or (path.startswith("/search") and "tbm=map" in parts.query)):
        return "Google Maps"
    if host in {"maps.app.goo.gl", "g.page"} or (host == "goo.gl" and path.startswith("/maps")):
        return "Google Maps"
    for domain, name in MAP_SERVICE_DOMAINS:
        if host == domain or host.endswith("." + domain):
            return name
    for label, name in (("bing", "Bing Maps"), ("yandex", "Yandex Maps")):
        if label in labels and path.startswith("/maps"):
            return name
    words = method.lower()
    return next((name for term, name in MAP_SERVICE_METHOD_TERMS if term in words), None)


def _point_locator(locator, sources, updated):
    """Validate a sourced point locator and return its project geometry fields."""
    _require("geometry" in locator, "locator needs point geometry or an explicit baseline project reference")
    geometry = locator["geometry"]
    _require(geometry["type"] == "Point", "new point admissions only; complex boundary changes require a separate geometry review")
    coords = geometry["coordinates"]
    _require(isinstance(coords, list) and len(coords) == 2 and all(isinstance(n, (int, float)) and not isinstance(n, bool) and math.isfinite(n) for n in coords), "invalid point coordinates")
    lon, lat = coords
    _require(-180 <= lon <= 180 and -90 <= lat <= 90, "point outside coordinate range")
    _require(locator["scope"] in REVIEWED_LOCATOR_SCOPES, "new locator must locate the project or campus")
    for field in ("method", "precision", "identity_review"):
        _text(locator.get(field), f"locator {field}")
    derivation = locator.get("derivation", "direct_geometry")
    _require(derivation in {"direct_geometry", "georeferenced_source_map", "coordinate_transform"}, "unsupported locator derivation")
    if derivation != "direct_geometry":
        _require(locator["authority"] == "compiled_reference", "derived locator must be a compiled reference")
    uncertainty = locator.get("horizontal_uncertainty_metres")
    if uncertainty is None:
        _text(locator.get("uncertainty_reason"), "locator uncertainty reason")
    else:
        _require(isinstance(uncertainty, (int, float)) and not isinstance(uncertainty, bool) and math.isfinite(uncertainty) and uncertainty >= 0, "invalid horizontal uncertainty")
    source_url = sources[locator["source_id"]]["source_url"]
    if updated >= LOCATOR_SOURCE_POLICY_DATE:
        service = _map_service(source_url, locator["method"])
        _require(service is None, f"locator copied from {service}, whose terms do not allow reuse in the Atlas; "
                                  "use a location the operator or a government publishes")
    return dict(
        latitude=str(lat), longitude=str(lon), geometry_json=_json(geometry), geometry_type="Point",
        geometry_source_entity_kind="campus", geometry_derivation=derivation, geometry_method=locator["method"],
        geometry_scope_class=locator["scope_class"], geometry_authority_class=locator["authority"], geometry_use_scope=locator["scope"],
        geometry_precision_scope=locator["precision"], horizontal_uncertainty_metres=str(uncertainty) if uncertainty is not None else "",
        horizontal_uncertainty_unknown_reason=locator.get("uncertainty_reason", ""),
        geometry_source_url=source_url,
    )


def _distance_metres(lon1, lat1, lon2, lat2):
    lon1, lat1, lon2, lat2 = map(math.radians, (lon1, lat1, lon2, lat2))
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 2 * 6371008.8 * math.asin(math.sqrt(h))


def _feature(site):
    properties = {key: site[key] for key in (
        "site_id", "physical_site_stable_key", "name", "country", "geometry_type",
        "newest_status_as_of", "verification_posture",
    )}
    for key in ("geometry_authority_classes", "geometry_precision_scopes", "geometry_scope_classes", "geometry_use_scopes", "statuses"):
        properties[key] = json.loads(site[key + "_json"])
    properties.update(project_count=int(site["project_count"]), independent_imagery_verification=site["independent_imagery_verification"] == "true",
                      horizontal_uncertainty_metres=float(site["horizontal_uncertainty_metres"]) if site["horizontal_uncertainty_metres"] else None)
    return {"type": "Feature", "id": site["site_id"], "geometry": json.loads(site["geometry_json"]), "properties": properties}


def _check_duplicate_claims(row, keeper, evidence, review_evidence_ids):
    # Keep all observations and source links when removing a second record of the same phase.
    for field, value in row.items():
        if field in {"project_id", "project_stable_key", "name"}:
            continue
        if field in {"owner", "operator", "users", "tenants", "customers"} and not value:
            continue
        if field == "role_claims_json":
            retained_claims = json.loads(keeper[field])
            _require(all(claim in retained_claims for claim in json.loads(value)), "duplicate has a distinct role claim")
        else:
            _require(value == keeper[field], f"duplicate has a distinct project field: {field}")
    retained_evidence = set()
    for source in evidence:
        linked = json.loads(source["project_ids_json"])
        if keeper["project_id"] in linked:
            retained_evidence.add(source["evidence_id"])
        else:
            _require(row["project_id"] not in linked, "duplicate has evidence absent from retained project")
    _require(review_evidence_ids <= retained_evidence, "duplicate review must cite evidence linked to the retained project")


def update_payloads(input_path: Path, *, root: Path = ROOT):
    """Validate the update and return all output bytes, without writing anything."""
    input_bytes = input_path.read_bytes()
    spec = json.loads(input_bytes)
    input_format = spec["format"]
    _require(input_format in ("datacenter-atlas-update-input-v1", "datacenter-atlas-update-input-v2"), "unsupported update format")
    is_v2 = input_format == "datacenter-atlas-update-input-v2"
    actions = [item["project_stable_key"] for group in ("additions", "status_updates", "status_corrections", "context_updates", "withdrawals") for item in spec.get(group, [])]
    _require(len(actions) == len(set(actions)), "a project may occur in only one action per update")
    updated = _date(spec["updated_at"])
    base_path = _path(root, spec["base_dataset"])
    base, base_sha, _ = validate_dataset(base_path)
    _require(base_sha == spec["base_manifest_sha256"], "base manifest hash differs")
    sources, source_details, source_files = {}, {}, []
    for item in spec["source_files"]:
        raw = _path(root, item["path"]).read_bytes()
        _require(_sha(raw) == item["sha256"], f"source file hash differs: {item['path']}")
        source_files.append(item)
        for record in json.loads(raw)["sources"]:
            _require(record["id"] not in sources, "duplicate source ID")
            sources[record["id"]] = _source(record, updated, is_v2=is_v2)
            source_details[record["id"]] = record
    schema = json.loads((base_path / "schema.json").read_bytes())
    tables = {name: list(csv.DictReader(io.StringIO((base_path / name).read_text()))) for name in ("sites.csv", "projects.csv", "evidence.csv")}
    sites, projects, evidence = (tables[name] for name in ("sites.csv", "projects.csv", "evidence.csv"))
    water_field = "annual_water_observations_json"
    water_schema_key = "projects.csv:" + water_field
    if spec.get("annual_water_observations") and water_schema_key not in schema["embedded_array_items"]:
        schema["tables"]["projects.csv"]["fields"].extend([
            {"name": water_field, "logical_type": "json_array", "allows_empty_string": False},
            {"name": "annual_water_unknown_reason", "logical_type": "string", "allows_empty_string": True,
             "description": "Why no annual facility water volume is recorded. Empty when an observation is present."},
        ])
        schema["embedded_array_items"][water_schema_key] = {
            "item_type": "typed_metric_observation", "allowed_metrics": sorted(INITIAL_WATER_METRICS),
            "description": "Annual facility water withdrawal or consumption in cubic metres, with reporting period and source.",
        }
        schema["json_embedded_evidence_fields"].append(["projects.csv", water_field, "evidence_id"])
        schema["embedded_types"]["typed_metric_observation"]["unit_by_metric"].update(
            {metric: UPDATE_METRIC_UNITS[metric] for metric in INITIAL_WATER_METRICS}
        )
        for project in projects:
            project.update(annual_water_observations_json="[]", annual_water_unknown_reason=WATER_UNKNOWN_REASON)
    has_consolidation = "source-records.json" in base["files"]
    inherited_report = json.loads((base_path / "selection-report.json").read_bytes()) if has_consolidation else {}
    inherited_resolutions = copy.deepcopy(inherited_report.get("source_record_resolutions", []))
    evidence_fields = [field["name"] for field in schema["tables"]["evidence.csv"]["fields"]]
    by_key = {row["project_stable_key"]: row for row in projects}
    sites_by_key = {row["physical_site_stable_key"]: row for row in sites}
    base_site_keys = set(sites_by_key)
    # Later actions and source associations must never become inheritance inputs.
    baseline_projects = {row["project_id"]: copy.deepcopy(row) for row in projects}
    baseline_sites = copy.deepcopy(sites_by_key)
    baseline_evidence = {row["evidence_id"]: copy.deepcopy(row) for row in evidence}
    additions = spec.get("additions", [])
    addition_counts = Counter(item["physical_site_stable_key"] for item in additions)
    expanded_site_keys = base_site_keys.intersection(addition_counts)
    new_campus_keys = {key for key, count in addition_counts.items() if count > 1 and key not in base_site_keys}
    new_campus_locators = {}
    evidence_by_id = {row["evidence_id"]: row for row in evidence}
    for source_id, source in sources.items():
        details = source_details[source_id]
        if "source_feature_id" in details:
            visible_fields = ("title", "content_hash_scope") if "content_hash_scope" in evidence_fields else ("title",)
            _require(any(details["source_feature_id"] in (details.get(field) or "") for field in visible_fields),
                     "source feature ID must appear in the published title or hash scope")
        if "reuse_evidence_id" in details:
            evidence_id = _text(details["reuse_evidence_id"], "reused baseline evidence ID")
            if "source_feature_id" in details:
                _require(evidence_id == source["evidence_id"], "feature-scoped evidence can only reuse the same feature")
            previous = baseline_evidence.get(evidence_id)
            _require(previous is not None, "reused evidence ID must exist in the baseline")
            fields = ("kind", "title", "source_url", "publisher", "source_family", "license", "attribution",
                      "published_at", "retrieved_at", "content_hash", "content_hash_scope")
            _require(all((details.get(field) or "") == (previous.get(field) or "") for field in fields),
                     "reused evidence must exactly match the baseline capture and canonical metadata")
            source["evidence_id"] = evidence_id
    touched = set()
    canonical = {key: value for key, value in evidence_by_id.items()}
    for source in sources.values():
        previous = canonical.get(source["evidence_id"])
        if previous:
            _require(all((previous.get(key) or "") == (value or "") for key, value in source.items()
                         if key not in {"roles_json", "project_ids_json"}), "conflicting metadata for the same evidence capture")
        canonical[source["evidence_id"]] = source

    def associate(source_id, project_id, role):
        source = sources[source_id]
        identifier = source["evidence_id"]
        if identifier not in evidence_by_id:
            row = {name: "" for name in evidence_fields}
            row.update(copy.deepcopy(source))
            if "publication_date_precision" in evidence_fields:
                row["publication_date_precision"] = "day" if source.get("published_at") else "unknown"
            if "content_hash_scope" in evidence_fields:
                row["content_hash_scope"] = source_details[source_id].get("content_hash_scope") or "source_provided_digest"
            evidence_by_id[identifier] = row
            evidence.append(evidence_by_id[identifier])
        row = evidence_by_id[identifier]
        row["roles_json"] = _json(sorted(set(json.loads(row["roles_json"])) | {role}))
        row["project_ids_json"] = _json(sorted(set(json.loads(row["project_ids_json"])) | {project_id}))
        return identifier

    for item in additions:
        key, site_key = item["project_stable_key"], item["physical_site_stable_key"]
        _require(key not in by_key, "duplicate project; use a status update for an existing project")
        existing_site = sites_by_key.get(site_key)
        new_campus = site_key in new_campus_keys
        if new_campus:
            _require(is_v2, "admitting several projects on a new physical site requires v2")
            _require("existing_site_id" not in item, "new campus members cannot specify an existing site ID")
            _text(item.get("site_identity_review"), "new campus site identity review")
            _require(item["locator"].get("scope") == "campus_locator" and "reuse_from_project_id" not in item["locator"],
                     "new campus members require explicit campus locators")
        elif existing_site:
            _require(item.get("existing_site_id") == existing_site["site_id"],
                     "existing physical site requires an explicit matching base site ID")
            _text(item.get("site_identity_review"), "existing site identity review")
        else:
            _require(not item.get("existing_site_id"), "existing site ID does not resolve to the physical site key")
        if existing_site:
            _require(all(item.get(field) == existing_site[target] for field, target in (
                ("site_name", "name"), ("country", "country"), ("country_iso_a2", "country_iso_a2"))),
                "existing site name and country must match")
        _text(item.get("distinctness_review"), "site distinctness review")
        _text(item.get("successor_review"), "later-status review")
        status, locator = item["status"], item["locator"]
        status_method, status_role = _status(status, sources, updated, project_key=key, is_v2=is_v2,
                                             source_details=source_details, admission=True)
        inherited_evidence_ids = []
        address_identity = None
        if "campus_address_review" in item:
            _require(is_v2, "shared campus address review requires v2")
            address_identity = _shared_address_identity(item, baseline_projects, baseline_evidence, sources, source_details)
        if "reuse_from_project_id" in locator:
            geometry_fields, inherited_evidence_ids = _inherited_campus_locator(
                locator, baseline_sites.get(site_key), baseline_projects, baseline_evidence, reviewed_address=bool(address_identity))
        else:
            geometry_fields = _point_locator(locator, sources, updated)
            geometry = locator["geometry"]
            uncertainty = locator.get("horizontal_uncertainty_metres")
            if existing_site and not new_campus:
                _require(locator["scope"] == "campus_locator" and geometry == json.loads(existing_site["geometry_json"]),
                         "existing site addition must reuse its reviewed campus point")
                _require((str(uncertainty) if uncertainty is not None else "") == existing_site["horizontal_uncertainty_metres"]
                         and locator.get("uncertainty_reason", "") == existing_site["horizontal_uncertainty_unknown_reason"],
                         "existing campus locator uncertainty must be preserved")
        iso = item["country_iso_a2"]
        _require(len(iso) == 2 and iso.isascii() and iso.isupper(), "invalid ISO country code")
        pid = str(uuid5(NAMESPACE_URL, key))
        sid = existing_site["site_id"] if existing_site else "vcc-site-" + _sha(site_key.encode())[:20]
        if inherited_evidence_ids:
            if address_identity:
                associate(address_identity, pid, "context:geometry_identity")
            for evidence_id in inherited_evidence_ids:
                evidence_row = evidence_by_id[evidence_id]
                evidence_row["project_ids_json"] = _json(sorted(set(json.loads(evidence_row["project_ids_json"])) | {pid}))
        else:
            geometry_fields["geometry_evidence_id"] = associate(locator["source_id"], pid, "geometry")
            if is_v2:
                identity_ids = locator.get("identity_source_ids", [])
                _require(isinstance(identity_ids, list) and all(isinstance(value, str) and value in sources for value in identity_ids)
                         and len(identity_ids) == len(set(identity_ids)),
                         "locator identity_source_ids must be a list of unique reviewed source IDs")
                for source_id in identity_ids:
                    associate(source_id, pid, "context:identity")
                if new_campus:
                    identity_evidence = {associate(source_id, pid, "context:geometry_identity") for source_id in identity_ids}
                    signature = (geometry_fields, identity_evidence)
                    _require(new_campus_locators.setdefault(site_key, signature) == signature,
                             "new campus members must share the same locator, provenance and identity evidence")
        row = {field["name"]: "[]" if field["logical_type"] == "json_array" else "" for field in schema["tables"]["projects.csv"]["fields"]}
        row.update(
            project_id=pid, project_stable_key=key, site_id=sid, physical_site_stable_key=site_key,
            name=_text(item["name"], "project name"), country=_text(item["country"], "country"), country_iso_a2=iso,
            last_observed_physical_status=status["value"], status_as_of=status["as_of"], status_method=status_method,
            status_evidence_id=associate(status["source_id"], pid, status_role),
            verification_posture=(PROJECT_RECORD_POSTURE if status["value"] in PLANNED_STATUSES else PHYSICAL_OBSERVATION_POSTURE),
            independent_imagery_verification="false", imagery_review_outcome="not_reviewed",
            development_type="unknown", development_type_unknown_reason="not established by selected evidence",
            operating_model="unknown", operating_model_unknown_reason="not established by selected evidence",
            workloads_json="[]", workload_unknown_reason="not established by selected evidence", role_claims_json="[]",
            power_observations_json="[]", power_unknown_reason="no typed power observation selected; not estimated",
            annual_energy_observations_json="[]", annual_energy_unknown_reason="no scoped annual-energy inputs; not estimated",
            efficiency_observations_json="[]", efficiency_unknown_reason="no scoped PUE or WUE observation",
            status_source_url=sources[status["source_id"]]["source_url"],
        )
        row.update(geometry_fields)
        if existing_site and not new_campus:
            locator_fields = (
                "geometry_source_entity_kind", "geometry_derivation", "geometry_method", "geometry_scope_class",
                "geometry_authority_class", "geometry_use_scope", "geometry_precision_scope",
                "geometry_evidence_id", "geometry_source_url",
            )
            _require(any(project["site_id"] == sid and all(project[field] == row[field] for field in locator_fields)
                         for project in projects),
                     "existing campus locator provenance and precision must be preserved")
        for source_id in item.get("context_source_ids", []):
            associate(source_id, pid, "context:identity")
        roles = []
        for role in item.get("roles", []):
            _require(role["role"] in {"owner", "operator", "user", "tenant", "customer"}, "unknown party role")
            _require(role["relationship_scope"] in {"current", "intended", "unknown"}, "unknown relationship scope")
            roles.append({"party": _text(role["party"], "party"), "role": role["role"], "relationship_scope": role["relationship_scope"], "evidence_id": associate(role["source_id"], pid, "role:" + role["role"])})
        row["role_claims_json"] = _json(roles)
        for role, column in (("owner", "owner"), ("operator", "operator"), ("user", "users"), ("tenant", "tenants"), ("customer", "customers")):
            row[column] = "; ".join(sorted({entry["party"] for entry in roles if entry["role"] == role}))
        if water_field in row:
            row["annual_water_unknown_reason"] = WATER_UNKNOWN_REASON
        projects.append(row)
        by_key[key] = row
        if existing_site:
            projection = _site_from_project(row, item["site_name"])
            for field, value in projection.items():
                if field.endswith("_json") and field != "geometry_json":
                    existing_site[field] = _json(sorted(set(json.loads(existing_site[field])) | set(json.loads(value))))
        else:
            site = _site_from_project(row, item["site_name"])
            sites.append(site)
            sites_by_key[site_key] = site

    corrected = []
    site_locator_fields = ("latitude", "longitude", "geometry_json", "geometry_type",
                           "horizontal_uncertainty_metres", "horizontal_uncertainty_unknown_reason")
    project_locator_fields = site_locator_fields + (
        "geometry_source_entity_kind", "geometry_derivation", "geometry_method", "geometry_scope_class",
        "geometry_authority_class", "geometry_use_scope", "geometry_precision_scope", "geometry_evidence_id",
        "geometry_source_url",
    )
    for item in spec.get("locator_corrections", []):
        site_key = item["physical_site_stable_key"]
        _require(site_key in base_site_keys and site_key not in addition_counts
                 and site_key not in {entry["physical_site_stable_key"] for entry in corrected},
                 "a locator correction needs an existing site with no addition or other correction in the update")
        site = sites_by_key[site_key]
        _require(item.get("site_id") == site["site_id"], "locator correction site ID must match the physical site key")
        _text(item.get("reason"), "locator correction reason")
        _text(item.get("displacement_review"), "locator displacement review")
        members = [row for row in projects if row["site_id"] == site["site_id"]]
        replaced = item.get("replaces_geometry_evidence_id")
        _require(all(row["geometry_evidence_id"] == replaced for row in members),
                 "correction must name the geometry evidence of every project at the site")
        _require(all(row[field] == members[0][field] for row in members for field in project_locator_fields)
                 and all(members[0][field] == site[field] for field in site_locator_fields),
                 "projects at the site must share one locator before it can be corrected")
        locator = item["locator"]
        _require(set(locator) <= {"scope", "geometry", "source_id", "identity_source_ids", "scope_class", "authority",
                                  "derivation", "method", "precision", "horizontal_uncertainty_metres",
                                  "uncertainty_reason", "identity_review"}, "unsupported locator correction field")
        geometry_fields = _point_locator(locator, sources, updated)
        _require(len(members) == 1 or locator["scope"] == "campus_locator", "a multi-project site needs a campus locator")
        provenance_only = item.get("provenance_only", False)
        _require(isinstance(provenance_only, bool), "provenance_only must be a boolean")
        if provenance_only:
            _require(sources[locator["source_id"]]["evidence_id"] == replaced,
                     "a provenance-only correction must preserve the geometry evidence")
            preserved = site_locator_fields + ("geometry_source_entity_kind", "geometry_scope_class",
                                               "geometry_use_scope", "geometry_source_url")
            _require(all(geometry_fields[field] == members[0][field] for field in preserved),
                     "a provenance-only correction must preserve exact geometry, scope, source entity and uncertainty")
            _require(geometry_fields["geometry_derivation"] in {"coordinate_transform", "georeferenced_source_map"}
                     and geometry_fields["geometry_authority_class"] == "compiled_reference",
                     "a provenance-only correction needs a derived point with compiled authority")
            changed_fields = ("geometry_derivation", "geometry_method", "geometry_authority_class", "geometry_precision_scope")
            _require(any(geometry_fields[field] != members[0][field] for field in changed_fields),
                     "a provenance-only correction must change locator provenance")
        else:
            _require(sources[locator["source_id"]]["evidence_id"] != replaced,
                     "a locator correction needs a different geometry source")
        identity_ids = locator.get("identity_source_ids", [])
        _require(isinstance(identity_ids, list) and all(value in sources for value in identity_ids)
                 and len(identity_ids) == len(set(identity_ids)), "locator identity sources must be reviewed sources")
        lon, lat = locator["geometry"]["coordinates"]
        displacement = _distance_metres(float(site["longitude"]), float(site["latitude"]), lon, lat)
        limit = MAX_LOCATOR_CORRECTION_METRES
        if members[0]["geometry_method"] == "imported_reference_point":
            limit = COARSE_REFERENCE_CORRECTION_METRES.get(members[0]["geometry_scope_class"], limit)
        _require(displacement <= limit,
                 f"a locator correction farther than {limit // 1000} km from a {members[0]['geometry_scope_class']} "
                 "point describes a different site; withdraw and re-admit it")
        for row in members:
            row.update(geometry_fields)
            row["geometry_evidence_id"] = associate(locator["source_id"], row["project_id"], "geometry")
            for source_id in identity_ids:
                associate(source_id, row["project_id"], "context:geometry_identity")
        site.update({field: members[0][field] for field in site_locator_fields})
        for key, field in (("geometry_source_entity_kinds", "geometry_source_entity_kind"), ("geometry_derivations", "geometry_derivation"),
                           ("geometry_methods", "geometry_method"), ("geometry_scope_classes", "geometry_scope_class"),
                           ("geometry_authority_classes", "geometry_authority_class"), ("geometry_use_scopes", "geometry_use_scope"),
                           ("geometry_precision_scopes", "geometry_precision_scope"), ("geometry_evidence_ids", "geometry_evidence_id")):
            site[key + "_json"] = _json(sorted({row[field] for row in members}))
        if not provenance_only:
            # The replaced capture stays in the archive of earlier versions. Here it keeps only the
            # associations that do not come from its use as this site's locator.
            old = evidence_by_id[replaced]
            roles = set(json.loads(old["roles_json"]))
            if roles == {"geometry"}:
                member_ids = {row["project_id"] for row in members}
                old["project_ids_json"] = _json(sorted(set(json.loads(old["project_ids_json"])) - member_ids))
            if not any(row["geometry_evidence_id"] == replaced for row in projects):
                roles.discard("geometry")
            old["roles_json"] = _json(sorted(roles))
            if not json.loads(old["project_ids_json"]) and not old.get("source_record_id"):
                evidence.remove(old)
                del evidence_by_id[replaced]
        corrected.append({"physical_site_stable_key": site_key, "site_id": site["site_id"],
                          "previous_geometry_evidence_id": replaced,
                          "geometry_evidence_id": members[0]["geometry_evidence_id"],
                          "displacement_metres": round(displacement, 1)})

    promoted_site_ids = set()
    changes = [(item, False) for item in spec.get("status_updates", [])]
    changes += [(item, True) for item in spec.get("status_corrections", [])]
    for item, correction in changes:
        key = item["project_stable_key"]
        _require(key in by_key and key not in touched, "unknown or repeated project update")
        touched.add(key)
        row, status = by_key[key], item["status"]
        if status.get("value") == PARTIALLY_OPERATIONAL:
            _require(row["last_observed_physical_status"] == PARTIALLY_OPERATIONAL,
                     "partially_operational is a retained imported status: only a record that already has it "
                     "can be refreshed with it")
        status_method, status_role = _status(status, sources, updated, project_key=key, is_v2=is_v2,
                                             source_details=source_details)
        if status_method == "constructed_facility_certification":
            _require(row["last_observed_physical_status"] in ACTIVE_STATUSES | PLANNED_STATUSES | {PROPOSED, "paused", "completed"},
                     "constructed-facility certification cannot supersede operation or a terminal lifecycle status")
        if status_method == "official_planning_application":
            _require(row["last_observed_physical_status"] in {PROPOSED, LifecycleStatus.ANNOUNCED.value},
                     "a planning application cannot supersede an established permit, physical or lifecycle status")
        if correction:
            _require(item.get("replaces_status_evidence_id") == row["status_evidence_id"], "correction must name the replaced status evidence")
            _text(item.get("reason"), "status correction reason")
        else:
            _require(_date(status["as_of"]) > _date(row["status_as_of"]), "status refresh must be newer than existing observation")
        _text(item.get("identity_review"), "status identity review")
        _text(item.get("successor_review"), "later-status review")
        if "name" in item:
            _require(is_v2, "changing the project name on a status action requires v2")
            row["name"] = _text(item["name"], "project name")
        row.update(last_observed_physical_status=status["value"], status_as_of=status["as_of"],
                   status_evidence_id=associate(status["source_id"], row["project_id"], status_role),
                   status_source_url=sources[status["source_id"]]["source_url"], status_method=status_method)
        if "context_source_ids" in item:
            _require(is_v2, "companion sources on a status action require v2")
            context_ids = item["context_source_ids"]
            _require(isinstance(context_ids, list) and all(isinstance(sid, str) and sid in sources for sid in context_ids)
                     and len(context_ids) == len(set(context_ids)), "status context must list unique reviewed source IDs")
            for source_id in context_ids:
                associate(source_id, row["project_id"], "context:identity")
        if status["value"] in PLANNED_STATUSES:
            row["verification_posture"] = PROJECT_RECORD_POSTURE
        elif (is_v2 and row["verification_posture"] == PROJECT_RECORD_POSTURE
              and row["geometry_use_scope"] in REVIEWED_LOCATOR_SCOPES
              and status["value"] in OBSERVED_STATUSES | {LifecycleStatus.COMPLETED.value}):
            row["verification_posture"] = PHYSICAL_OBSERVATION_POSTURE
            promoted_site_ids.add(row["site_id"])

    contextualized = []
    for item in spec.get("context_updates", []):
        key = item["project_stable_key"]
        _require(key in by_key, "unknown context project")
        row = by_key[key]
        _text(item.get("identity_review"), "context identity review")
        _text(item.get("summary"), "context summary")
        _require(item.get("preserve_status_as_of") == row["status_as_of"], "context update must preserve the existing observation date")
        kind = item.get("context_kind")
        _require(kind in {"identity", "power_readiness"} or (is_v2 and kind == "environmental_performance"),
                 "unsupported context kind")
        source_ids = item.get("source_ids")
        _require(isinstance(source_ids, list) and source_ids and all(sid in sources for sid in source_ids), "context update needs reviewed sources")
        for source_id in source_ids:
            associate(source_id, row["project_id"], "context:" + kind)
        contextualized.append(key)

    withdrawal_keys = {item["project_stable_key"] for item in spec.get("withdrawals", [])}
    model_actions = spec.get("operating_model_updates", [])
    _require(isinstance(model_actions, list) and (not model_actions or is_v2),
             "operating model updates require a v2 action list")
    model_updates = []
    for item in model_actions:
        _require(isinstance(item, dict) and set(item) == {
            "project_stable_key", "operating_model", "source_id", "identity_review",
        }, "operating model update requires project_stable_key, operating_model, source_id and identity_review")
        key = _text(item["project_stable_key"], "operating model project")
        _require(key in by_key and key not in withdrawal_keys, "operating model update needs a non-withdrawn project")
        row = by_key[key]
        _require(row["operating_model"] == OperatingModel.UNKNOWN and not row["operating_model_evidence_id"],
                 "operating model already established; duplicate or conflicting update")
        model = _text(item["operating_model"], "operating model")
        _require(model in set(OperatingModel) - {OperatingModel.UNKNOWN}, "operating model must be a known model")
        _text(item["identity_review"], "operating model evidence scope")
        source_id = _text(item["source_id"], "operating model source")
        _require(source_id in sources, "operating model update needs a reviewed source")
        _require(sources[source_id]["kind"] in {
            "operator_website", "company_facility_page", "company_facility_specification", "company_disclosure",
            "regulatory_filing", "government_record", "government_permit", "government_planning_record",
            "government_environmental_document", "government_notice", "government_registry", "court_record",
        }, "operating model update needs primary facility or project evidence")
        evidence_id = associate(source_id, row["project_id"], "operating_model")
        row.update(operating_model=model, operating_model_unknown_reason="", operating_model_evidence_id=evidence_id)
        model_updates.append({"project_stable_key": key, "operating_model": model, "evidence_id": evidence_id})

    corrected_metrics, metric_targets = [], set()
    metric_fields = {"power_observations_json", "annual_energy_observations_json", "efficiency_observations_json"}
    if water_schema_key in schema["embedded_array_items"]:
        metric_fields.add(water_field)
    for item in spec.get("metric_date_corrections", []):
        _require(isinstance(item, dict) and set(item) <= {
            "project_stable_key", "field", "replaces_observation", "as_of_date", "source_id", "reason", "identity_review",
        }, "unsupported metric date correction field")
        key, field = item.get("project_stable_key"), item.get("field")
        _require(isinstance(key, str) and key in by_key and by_key[key]["project_id"] in baseline_projects
                 and key not in withdrawal_keys, "metric date correction needs an existing, non-withdrawn baseline project")
        _require(isinstance(field, str) and field in metric_fields, "unsupported metric observation field")
        _text(item.get("reason"), "metric date correction reason")
        _text(item.get("identity_review"), "metric identity review")
        source_id = _text(item.get("source_id"), "metric correction source")
        _require(source_id in sources, "metric correction source must be a reviewed source")
        row = by_key[key]
        original = item.get("replaces_observation")
        _require(isinstance(original, dict), "metric correction must name the exact baseline observation")
        baseline = json.loads(baseline_projects[row["project_id"]][field])
        matches = [index for index, observation in enumerate(baseline) if _json(observation) == _json(original)]
        _require(len(matches) == 1, "metric correction must uniquely match an exact baseline observation")
        index = matches[0]
        target = (key, field, index)
        _require(target not in metric_targets, "duplicate metric observation correction")
        metric_targets.add(target)
        observed = _date(item.get("as_of_date"))
        _require(observed <= updated, "future metric observation")
        source = sources[source_id]
        _require(source.get("published_at")
                 and source["kind"] in {"company_disclosure", "government_record", "regulatory_filing"},
                 "metric date correction needs a dated primary source")
        retrieved = datetime.fromisoformat(source["retrieved_at"].replace("Z", "+00:00")).date()
        _require(observed <= retrieved and observed <= _date(source["published_at"]),
                 "metric observation postdates its source")
        _require(item["as_of_date"] != original.get("as_of_date"), "metric correction needs a different observation date")
        _require(source["evidence_id"] != original.get("evidence_id"), "metric correction needs a different evidence capture")
        metric = _text(original.get("metric"), "existing metric")
        observations = json.loads(row[field])
        replacement = {**original, "as_of_date": item["as_of_date"]}
        if field == water_field:
            _validate_metric_dates(replacement, source, source_details[source_id], "annual_water")
        replacement["evidence_id"] = associate(source_id, row["project_id"], "typed_metric:" + metric)
        observations[index] = replacement
        row[field] = _json(observations)
        corrected_metrics.append({"project_stable_key": key, "field": field, "observation_index": index, "metric": metric,
                                  "previous_as_of_date": original.get("as_of_date"), "as_of_date": item["as_of_date"],
                                  "previous_evidence_id": original.get("evidence_id"), "evidence_id": source["evidence_id"]})

    added_metrics = {}
    identity = ("metric", "stage", "as_of_date", "target_date")
    # Check the final dates after all corrections so swapping two reporting years is valid.
    for key in {key for key, field, _ in metric_targets if field == water_field}:
        observations = json.loads(by_key[key][water_field])
        identities = {tuple(row[k] for k in identity) for row in observations}
        _require(len(identities) == len(observations),
                 "duplicate or conflicting annual_water observation for the same metric, stage and dates")
    for category, allowed_metrics in (("power", POWER_METRICS), ("efficiency", EFFICIENCY_METRICS | {"wue"}),
                                      ("annual_energy", ENERGY_METRICS), ("annual_water", WATER_METRICS)):
        action_key = category + "_observations"
        metric_actions = spec.get(action_key, [])
        _require(isinstance(metric_actions, list) and (not metric_actions or is_v2),
                 f"{category} observations require a v2 action list")
        for item in metric_actions:
            _require(isinstance(item, dict), f"{category} observation must be an action object")
            key = _text(item.get("project_stable_key"), f"{category} observation project")
            _require(key in by_key and key not in withdrawal_keys, f"{category} observation needs a non-withdrawn project")
            source_id = _text(item.get("source_id"), f"{category} observation source")
            _require(source_id in sources, f"{category} observation needs a reviewed source")
            observation = _metric_observation(item, sources[source_id], source_details[source_id], category, allowed_metrics)
            row = by_key[key]
            field = action_key + "_json"
            observations = json.loads(row[field])
            _require(not any(all(old.get(k) == observation[k] for k in identity) for old in observations),
                     f"duplicate or conflicting {category} observation for the same metric, stage and dates")
            associate(source_id, row["project_id"], "typed_metric:" + observation["metric"])
            row[field] = _json([*observations, observation])
            row[category + "_unknown_reason"] = ""
            added_metrics.setdefault("added_" + action_key, []).append({
                "project_stable_key": key, **{k: observation[k] for k in (*identity, "evidence_id")},
            })

    withdrawn = []
    duplicate_replacements = {}
    deduplicated_site_ids = set()
    for item in spec.get("withdrawals", []):
        key = item["project_stable_key"]
        _require(key in by_key and key not in touched, "unknown or repeated withdrawal")
        touched.add(key)
        row = by_key[key]
        _require(item.get("replaces_status_evidence_id") == row["status_evidence_id"], "withdrawal must name the removed status evidence")
        _text(item.get("reason"), "withdrawal reason")
        _require(item.get("source_ids") and all(sid in sources for sid in item["source_ids"]), "withdrawal needs reviewed sources")
        if "duplicate_of" in item:
            keeper_key = _text(item["duplicate_of"], "retained project key")
            keeper = by_key.get(keeper_key)
            _require(is_v2 and keeper is not None and keeper_key not in withdrawal_keys
                     and keeper["project_id"] in baseline_projects and row["project_id"] in baseline_projects
                     and row["site_id"] == keeper["site_id"], "duplicate needs a surviving baseline project at the same site")
            _require(not any(res.get("project_id") == row["project_id"] or row["project_id"] in res.get("related_project_ids", [])
                             for res in inherited_resolutions),
                     "cannot remove a project used by an imported source mapping")
            _check_duplicate_claims(row, keeper, evidence, {sources[sid]["evidence_id"] for sid in item["source_ids"]})
            duplicate_replacements[row["project_id"]] = keeper["project_id"]
            deduplicated_site_ids.add(row["site_id"])
        else:
            _require(sum(project["site_id"] == row["site_id"] for project in projects) == 1,
                     "multi-project campus withdrawals require a separate review")
            sites[:] = [site for site in sites if site["site_id"] != row["site_id"]]
        projects.remove(row)
        for source in evidence:
            source["project_ids_json"] = _json([pid for pid in json.loads(source["project_ids_json"]) if pid != row["project_id"]])
        # Unmapped program and unresolved inventory sources deliberately have no
        # project association. Keep them, and keep withdrawn imported sources,
        # so their preserved source objects retain complete resolvable provenance.
        if "duplicate_of" not in item:
            evidence[:] = [source for source in evidence if json.loads(source["project_ids_json"]) or source.get("source_record_id")]
        withdrawn.append(key)

    for row in projects:
        row["status_age_days_at_review"] = str((updated - _date(row["status_as_of"])).days)
        _require(int(row["status_age_days_at_review"]) >= 0, "base has observations after update date")
    expanded_or_new_campuses = expanded_site_keys | new_campus_keys
    for site in sites:
        members = [row for row in projects if row["site_id"] == site["site_id"]]
        if site["site_id"] in deduplicated_site_ids:
            site["project_ids_json"] = _json(sorted(row["project_id"] for row in members))
            site["project_stable_keys_json"] = _json(sorted(row["project_stable_key"] for row in members))
        if site["physical_site_stable_key"] in expanded_or_new_campuses or site["site_id"] in deduplicated_site_ids:
            site["project_count"] = str(len(members))
            site["independent_imagery_verification"] = str(all(row["independent_imagery_verification"] == "true" for row in members)).lower()
            postures = {row["verification_posture"] for row in members}
            site["verification_posture"] = next(iter(postures)) if len(postures) == 1 else "mixed_review_postures"
        site["oldest_status_as_of"] = min(row["status_as_of"] for row in members)
        site["newest_status_as_of"] = max(row["status_as_of"] for row in members)
        site["statuses_json"] = _json(sorted({row["last_observed_physical_status"] for row in members}))
        if any(row["verification_posture"] == PROJECT_RECORD_POSTURE for row in members):
            site["verification_posture"] = PROJECT_RECORD_POSTURE
        if has_consolidation or site["site_id"] in promoted_site_ids or site["physical_site_stable_key"] in new_campus_keys:
            postures = {row["verification_posture"] for row in members}
            site["verification_posture"] = next(iter(postures)) if len(postures) == 1 else "mixed_review_postures"
    counts = {
        "physical_sites": len(sites), "projects": len(projects), "evidence": len(evidence),
        "countries": len({row["country_iso_a2"] for row in sites}), "non_us_sites": sum(row["country_iso_a2"] != "US" for row in sites),
        "host_estate_context_projects": sum(row["geometry_use_scope"] == "host_estate_context" for row in projects),
        "official_boundary_projects": sum(row["geometry_use_scope"] == "official_boundary" for row in projects),
    }
    if has_consolidation:
        remaining_projects = {row["project_id"]: row for row in projects}
        for resolution in inherited_resolutions:
            project_id = resolution.get("project_id")
            if project_id and project_id not in remaining_projects:
                resolution.update(previous_project_id=project_id, previous_site_id=resolution.get("site_id"),
                                  project_id=None, site_id=None,
                                  resolution_note="Project withdrawn from the published site inventory; its original source record remains preserved.")
            resolution["related_project_ids"] = [pid for pid in resolution.get("related_project_ids", []) if pid in remaining_projects]
            resolution["related_site_ids"] = sorted({remaining_projects[pid]["site_id"] for pid in resolution["related_project_ids"]})
        counts.update(imported_source_records=len(inherited_resolutions),
                      snapshot_only_records=sum(not item.get("project_id") for item in inherited_resolutions),
                      imported_source_references=sum(bool(row.get("source_record_id")) for row in evidence))
    schema = {key: value for key, value in schema.items() if key not in {"draft_id", "base_preview_id", "v018_draft_contract", "inherited_baseline_annotations"}}
    if any(item["metric"] == "wue" for item in added_metrics.get("added_efficiency_observations", [])):
        efficiency = schema["embedded_array_items"]["projects.csv:efficiency_observations_json"]
        efficiency["allowed_metrics"] = sorted(set(efficiency["allowed_metrics"]) | {"wue"})
        efficiency["description"] = (
            "Typed efficiency observations with stage, date and evidence. PUE is a dimensionless energy ratio. "
            "WUE is litres of facility water per kWh of IT energy. A reported zero is a numeric reading."
        )
        schema["embedded_types"]["typed_metric_observation"]["unit_by_metric"]["wue"] = UPDATE_METRIC_UNITS["wue"]
    if any(item["metric"] == WATER_DISCHARGE for item in added_metrics.get("added_annual_water_observations", [])):
        water = schema["embedded_array_items"][water_schema_key]
        water["allowed_metrics"] = sorted(set(water["allowed_metrics"]) | {WATER_DISCHARGE})
        water["description"] = (
            "Annual facility water withdrawal, discharge or consumption in cubic metres, "
            "with the reporting period, source and scope."
        )
        schema["embedded_types"]["typed_metric_observation"]["unit_by_metric"][WATER_DISCHARGE] = UPDATE_METRIC_UNITS[WATER_DISCHARGE]
    for name, table in schema["tables"].items():
        for field in table["fields"]:
            if "allowed_values" in field and field["logical_type"] == "string":
                values = {row[field["name"]] for row in tables[name] if row[field["name"]] != ""}
                field["allowed_values"] = sorted(set(field["allowed_values"]) | values)
                field["allowed_values_scope"] = "Published observations and retained historical codes."
            if field["name"] == "last_observed_physical_status":
                field["allowed_values"] = sorted(LEGACY_STATUS_VALUES | set(field["allowed_values"]))
    schema.update(format="datacenter-atlas-tables-v1", observation_policy="Each status has its own observation date. Dataset updates do not renew older observations.")
    report = {
        "updated_at": updated.isoformat(), "lifecycle_reference_date": updated.isoformat(), "counts": counts,
        "added_sites": [key for key in addition_counts if key not in base_site_keys],
        "refreshed_projects": sorted(touched - set(withdrawn)), "withdrawn_projects": withdrawn,
        "withdrawal_note": _text(spec.get("withdrawal_note", "Unsupported construction selections are removed; no cancellation or other physical status is inferred."), "withdrawal note"),
        "base_dataset": spec["base_dataset"],
        "observation_policy": "Last documented observations; records are not a claim that all projects are still under construction on the update date.",
    }
    if duplicate_replacements:
        report["duplicate_project_replacements"] = duplicate_replacements
    if expanded_site_keys:
        report["expanded_sites"] = sorted(expanded_site_keys)
        report["added_projects"] = [item["project_stable_key"] for item in spec.get("additions", [])]
    if contextualized:
        report["context_enriched_projects"] = sorted(contextualized)
    if model_updates:
        report["operating_model_updates"] = sorted(model_updates, key=lambda item: item["project_stable_key"])
    if corrected:
        report["corrected_locators"] = sorted(corrected, key=lambda entry: entry["site_id"])
    if corrected_metrics:
        report["corrected_metric_observations"] = sorted(
            corrected_metrics, key=lambda entry: (entry["project_stable_key"], entry["field"], entry["observation_index"]))
    report.update(added_metrics)
    if has_consolidation:
        report.update(source_record_resolutions=inherited_resolutions,
                      consolidation_policy=inherited_report.get("consolidation_policy", ""),
                      decisions=inherited_report.get("decisions", {}))
    attribution = (base_path / "ATTRIBUTION.txt").read_text()
    for item in spec.get("attribution_files", []):
        notice = _path(root, item["path"]).read_bytes()
        _require(_sha(notice) == item["sha256"], f"attribution file hash differs: {item['path']}")
        attribution += "\n" + notice.decode("utf-8")
    source_notices = []
    for row in sources.values():
        notice = f"{row['publisher']}: {row['title']} — {row['source_url']} ({row['license']})"
        if row["license"] == CDLA_PERMISSIVE:
            notice += f" — {row['attribution']}. Full licence in {CDLA_LICENSE_FILE}."
        source_notices.append(notice)
    attribution += "\nSources added in " + updated.isoformat() + ":\n" + "\n".join(source_notices) + "\n"
    payloads = {name: _csv_bytes(sorted(rows, key=lambda row: row[next(iter(row))]), [field["name"] for field in schema["tables"][name]["fields"]]) for name, rows in tables.items()}
    payloads.update({
        "schema.json": _bytes(schema), "selection-report.json": _bytes(report),
        "sites.geojson": _bytes({"type": "FeatureCollection", "features": [_feature(row) for row in sorted(sites, key=lambda row: row["site_id"]) ]}),
        "review-provenance.json": _bytes({"input_sha256": _sha(input_bytes), "update": spec, "source_projections": source_details}),
        "ATTRIBUTION.txt": attribution.encode(),
        "README.md": (f"# Data Center Atlas — {updated.isoformat()}\n\n{len(sites)} sites in {counts['countries']} countries.\n\nEach status retains its observation date. This update does not reverify every inherited record.\nEarlier observations and correction history are preserved in the base dataset.\n\nAtlas-authored structure and annotations: CC BY 4.0. Third-party source facts retain their source terms; see ATTRIBUTION.txt.\n").encode(),
    })
    if CDLA_LICENSE_FILE in base["files"] or any(row["license"] == CDLA_PERMISSIVE for row in evidence):
        payloads[CDLA_LICENSE_FILE] = (Path(__file__).parent / "licenses" / CDLA_LICENSE_FILE).read_bytes()
    if has_consolidation:
        for name in ("source-records.json", "identity-mapping.json"):
            _require(name in base["files"], f"consolidated base is missing {name}")
            payloads[name] = (base_path / name).read_bytes()
    manifest = {
        "format": "datacenter-atlas-update-v1", "release_status": "published", "updated_at": updated.isoformat(),
        "cohort_lifecycle_reference_date": updated.isoformat(), "observation_window_start": min(row["status_as_of"] for row in projects),
        "observation_window_end": max(row["status_as_of"] for row in projects), "counts": counts,
        "base_dataset": spec["base_dataset"], "base_manifest_sha256": base_sha,
        "input_path": input_path.relative_to(root).as_posix(), "input_sha256": _sha(input_bytes),
        "source_files": source_files,
        "files": {name: {"bytes": len(data), "sha256": _sha(data)} for name, data in sorted(payloads.items())},
    }
    payloads["manifest.json"] = _bytes(manifest)
    payloads["manifest.sha256"] = (_sha(payloads["manifest.json"]) + "  manifest.json\n").encode()
    return payloads, manifest


def build_update(input_path: Path, output: Path, *, root: Path = ROOT):
    payloads, manifest = update_payloads(input_path, root=root)
    _require(not output.exists() or not any(output.iterdir()), "output must be a new or empty directory")
    output.mkdir(parents=True, exist_ok=True)
    for name, data in payloads.items():
        (output / name).write_bytes(data)
    return manifest


def validate_update(input_path: Path, output: Path, *, root: Path = ROOT):
    payloads, manifest = update_payloads(input_path, root=root)
    _require({path.name for path in output.iterdir()} == set(payloads), "dataset file list differs")
    for name, data in payloads.items():
        _require((output / name).read_bytes() == data, f"dataset is not reproducible: {name}")
    validate_dataset(output)
    return manifest
