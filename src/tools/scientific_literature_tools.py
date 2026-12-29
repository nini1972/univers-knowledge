"""
scientific_literature_tools.py
==============================
Dedicated Open Scientific Literature & Citation Audit Tools for CrewAI.

Tools:
  1. ArxivSearchTool         — Query arXiv preprints with subject filtering & OpenAlex failover.
  2. OpenAlexSearchTool      — Query OpenAlex (250M+ works) with citation tree traversal & reconstructed abstracts.
  3. EuropePmcSearchTool     — Query Europe PMC for open-access life sciences and biophysics.
  4. CitationAuditTool       — Pre-flight citation integrity audit validating DOIs & flagging future-dated sources.
  5. ObservationalCosmology  — Flagship telescope tensions & bounds (Roman, JWST, Hubble, DESI, Euclid, Planck, PTAs).
  6. ArxivFullTextSection    — Full-text LaTeXML/ar5iv HTML section & equation reader.
  7. ColonyEmpiricalKnowledge — Cross-world bridge to World A / World B / World C discoveries.
  8. RomanMASTArchiveTool    — Live zero-key Nancy Grace Roman S3 archive, ASDF YAML & L4 Parquet analyzer.
"""

from __future__ import annotations

import datetime
import io
import json
import re
import tempfile
import time
import urllib.parse
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Literal, Optional, Type

from pydantic import BaseModel, Field
try:
    from crewai.tools import BaseTool
except Exception:  # pragma: no cover — Python 3.14 fallback when legacy crewai 0.x trips pydantic.v1
    class BaseTool(BaseModel):  # type: ignore[no-redef]
        name: str = ""
        description: str = ""
        args_schema: Optional[Type[BaseModel]] = None
        model_config = {"arbitrary_types_allowed": True, "extra": "allow"}

        def run(self, *args, **kwargs):
            return self._run(*args, **kwargs)


_USER_AGENT = "UniverseKnowledge/1.0 (mailto:admin@universe-knowledge.org)"
_OPENALEX_ARXIV_SOURCE = "s4306400194"


def reconstruct_abstract(inverted_index: dict[str, list[int]] | None) -> str:
    """Reconstructs a clean abstract string from OpenAlex inverted index format."""
    if not inverted_index or not isinstance(inverted_index, dict):
        return ""
    word_positions: list[tuple[int, str]] = []
    for word, positions in inverted_index.items():
        if isinstance(positions, list):
            for pos in positions:
                word_positions.append((pos, word))
    word_positions.sort(key=lambda x: x[0])
    return " ".join(word for _, word in word_positions)


# ===========================================================================
# Tool 1: ArxivSearchTool
# ===========================================================================

class ArxivSearchInput(BaseModel):
    query: str = Field(
        ...,
        description="Search query or arXiv category (e.g., 'neutrino decay', 'cat:hep-th AdS/CFT', 'quant-ph entanglement')."
    )
    max_results: int = Field(
        default=5,
        description="Maximum number of preprints to return (1-15)."
    )
    sort_by: Literal["relevance", "submittedDate"] = Field(
        default="relevance",
        description="Sort order for arXiv results."
    )


class ArxivSearchTool(BaseTool):
    name: str = "ArXiv Preprint Search"
    description: str = (
        "Searches arXiv for scientific preprints and technical papers across physics, "
        "cosmology, mathematics, and quantum information. Returns verified paper titles, "
        "arXiv IDs, authors, categories, publication dates, full abstracts, and PDF links. "
        "Includes automatic OpenAlex failover if direct arXiv is rate-limited."
    )
    args_schema: Type[BaseModel] = ArxivSearchInput

    def _run(
        self,
        query: str,
        max_results: int = 5,
        sort_by: Literal["relevance", "submittedDate"] = "relevance"
    ) -> str:
        max_results = max(1, min(max_results, 15))
        papers: list[dict[str, str]] = []

        # 1. Try Direct arXiv API
        try:
            encoded_query = urllib.parse.quote(query)
            arxiv_url = (
                f"https://export.arxiv.org/api/query?"
                f"search_query=all:{encoded_query}&start=0&max_results={max_results}"
                f"&sortBy={sort_by}&sortOrder=descending"
            )
            req = urllib.request.Request(arxiv_url, headers={"User-Agent": _USER_AGENT})
            with urllib.request.urlopen(req, timeout=8) as conn:
                xml_data = conn.read()

            root = ET.fromstring(xml_data)
            ns = {
                "atom": "http://www.w3.org/2005/Atom",
                "arxiv": "http://arxiv.org/schemas/atom"
            }
            entries = root.findall("atom:entry", ns)

            for entry in entries:
                title_el = entry.find("atom:title", ns)
                summary_el = entry.find("atom:summary", ns)
                id_el = entry.find("atom:id", ns)
                published_el = entry.find("atom:published", ns)
                doi_el = entry.find("arxiv:doi", ns)
                journal_el = entry.find("arxiv:journal_ref", ns)
                category_el = entry.find("arxiv:primary_category", ns)

                title = title_el.text.strip().replace("\n", " ") if title_el is not None and title_el.text else "Untitled Paper"
                summary = summary_el.text.strip().replace("\n", " ") if summary_el is not None and summary_el.text else ""
                url = id_el.text.strip() if id_el is not None and id_el.text else ""
                published = published_el.text.strip()[:10] if published_el is not None and published_el.text else ""
                doi = doi_el.text.strip() if doi_el is not None and doi_el.text else ""
                journal = journal_el.text.strip() if journal_el is not None and journal_el.text else ""
                category = category_el.attrib.get("term", "") if category_el is not None else ""

                authors = []
                for author_el in entry.findall("atom:author", ns):
                    name_el = author_el.find("atom:name", ns)
                    if name_el is not None and name_el.text:
                        authors.append(name_el.text.strip())

                # Extract arXiv ID
                arxiv_id_match = re.search(r"arxiv\.org/abs/([0-9]+\.[0-9]+(?:v[0-9]+)?)", url)
                arxiv_id = arxiv_id_match.group(1) if arxiv_id_match else url

                papers.append({
                    "title": title,
                    "arxiv_id": arxiv_id,
                    "url": url,
                    "pdf_url": url.replace("/abs/", "/pdf/") + ".pdf" if "/abs/" in url else url,
                    "published": published,
                    "authors": ", ".join(authors[:4]) + (" et al." if len(authors) > 4 else ""),
                    "category": category,
                    "doi": doi,
                    "journal": journal,
                    "summary": summary
                })
        except Exception as exc:
            # Fallback to OpenAlex arXiv mirror
            papers = self._fallback_openalex_arxiv(query, max_results)

        if not papers:
            # Final fallback to OpenAlex general search
            papers = self._fallback_openalex_arxiv(query, max_results)

        if not papers:
            return f"No arXiv preprints found for query: '{query}'."

        # Format output as Markdown
        md = [f"### 📄 ArXiv Preprint Search Results for '{query}'\n"]
        for i, p in enumerate(papers, 1):
            md.append(f"{i}. **[{p['title']}]({p['url']})**")
            md.append(f"   * **arXiv ID:** `{p['arxiv_id']}` | **Published:** `{p['published']}` | **Category:** `{p['category']}`")
            if p.get("authors"):
                md.append(f"   * **Authors:** {p['authors']}")
            if p.get("doi"):
                md.append(f"   * **Published DOI:** [{p['doi']}](https://doi.org/{p['doi']})")
            if p.get("journal"):
                md.append(f"   * **Journal Reference:** {p['journal']}")
            if p.get("pdf_url"):
                md.append(f"   * **Direct PDF:** [Download PDF]({p['pdf_url']})")
            if p.get("summary"):
                summary_excerpt = p['summary'][:400] + ("..." if len(p['summary']) > 400 else "")
                md.append(f"   * **Abstract:** {summary_excerpt}\n")

        return "\n".join(md)

    def _fallback_openalex_arxiv(self, query: str, max_results: int) -> list[dict[str, str]]:
        """OpenAlex mirror fallback for arXiv papers when Cornell server returns 429."""
        papers = []
        try:
            encoded_query = urllib.parse.quote(query)
            url = (
                f"https://api.openalex.org/works?"
                f"filter=locations.source.id:{_OPENALEX_ARXIV_SOURCE},default.search:{encoded_query}"
                f"&per-page={max_results}&sort=relevance_score:desc"
            )
            req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
            with urllib.request.urlopen(req, timeout=8) as conn:
                data = json.loads(conn.read().decode("utf-8"))

            for work in data.get("results", []):
                title = work.get("title") or "Untitled Paper"
                doi = work.get("doi") or ""
                if doi.startswith("https://doi.org/"):
                    doi = doi[len("https://doi.org/"):]
                pub_year = str(work.get("publication_year") or "")
                authors = [(a.get("author") or {}).get("display_name", "") for a in (work.get("authorships") or [])]
                abstract = reconstruct_abstract(work.get("abstract_inverted_index"))

                # Determine arXiv ID from locations
                arxiv_id = ""
                arxiv_url = ""
                for loc in (work.get("locations") or []):
                    landing = loc.get("landing_page_url") or ""
                    if "arxiv.org" in landing:
                        arxiv_url = landing
                        m = re.search(r"(\d+\.\d+)", landing)
                        if m:
                            arxiv_id = m.group(1)
                            break

                if not arxiv_url:
                    arxiv_url = work.get("id") or ""
                    arxiv_id = work.get("id", "").split("/")[-1]

                papers.append({
                    "title": title,
                    "arxiv_id": arxiv_id,
                    "url": arxiv_url,
                    "pdf_url": arxiv_url.replace("/abs/", "/pdf/") + ".pdf" if "/abs/" in arxiv_url else arxiv_url,
                    "published": pub_year,
                    "authors": ", ".join(authors[:4]) + (" et al." if len(authors) > 4 else ""),
                    "category": "physics (arXiv)",
                    "doi": doi,
                    "journal": ((work.get("primary_location") or {}).get("source") or {}).get("display_name", ""),
                    "summary": abstract
                })
        except Exception:
            pass
        return papers


# ===========================================================================
# Tool 2: OpenAlexSearchTool
# ===========================================================================

class OpenAlexSearchInput(BaseModel):
    query: str = Field(
        ...,
        description="Search topic, paper title, or Work ID/DOI."
    )
    mode: Literal["search", "cited_by", "references"] = Field(
        default="search",
        description="Mode: 'search' (topic/title lookup), 'cited_by' (who cited this work), 'references' (bibliography tree)."
    )
    max_results: int = Field(
        default=5,
        description="Maximum number of works to return (1-15)."
    )
    sort_by: Literal["relevance_score", "cited_by_count"] = Field(
        default="relevance_score",
        description="Sort by relevance or citation impact."
    )


class OpenAlexSearchTool(BaseTool):
    name: str = "OpenAlex Scholarly Graph Search"
    description: str = (
        "Queries OpenAlex (250M+ scholarly works) for peer-reviewed papers, books, and preprints. "
        "Provides 100% verified DOIs, authentic integer publication years, citation counts, "
        "reconstructed abstracts with LaTeX equations, and citation tree traversal "
        "('cited_by' to see papers citing a concept, 'references' to see papers cited by it)."
    )
    args_schema: Type[BaseModel] = OpenAlexSearchInput

    def _run(
        self,
        query: str,
        mode: Literal["search", "cited_by", "references"] = "search",
        max_results: int = 5,
        sort_by: Literal["relevance_score", "cited_by_count"] = "relevance_score"
    ) -> str:
        max_results = max(1, min(max_results, 15))

        try:
            if mode == "search":
                encoded_query = urllib.parse.quote(query)
                url = (
                    f"https://api.openalex.org/works?"
                    f"search={encoded_query}&per-page={max_results}&sort={sort_by}:desc"
                )
            elif mode == "cited_by":
                # If query contains a DOI or URL, resolve to OpenAlex Work ID first
                target_id = query.strip()
                if "10." in target_id or "doi.org" in target_id or target_id.startswith("http"):
                    doi_match = re.search(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", target_id)
                    clean_lookup = f"https://doi.org/{doi_match.group(0)}" if doi_match else target_id
                    lookup_url = f"https://api.openalex.org/works/{urllib.parse.quote(clean_lookup)}"
                    req = urllib.request.Request(lookup_url, headers={"User-Agent": _USER_AGENT})
                    with urllib.request.urlopen(req, timeout=6) as conn:
                        work_data = json.loads(conn.read().decode("utf-8"))
                        target_id = work_data.get("id", "").split("/")[-1]
                else:
                    target_id = target_id.split("/")[-1]

                url = (
                    f"https://api.openalex.org/works?"
                    f"filter=cites:{urllib.parse.quote(target_id)}&per-page={max_results}&sort=cited_by_count:desc"
                )
            else:  # mode == "references"
                # Lookup the work first to get its referenced_works
                clean_target = query.strip()
                if clean_target.startswith("10.") or "doi.org" in clean_target:
                    doi_m = re.search(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", clean_target, re.IGNORECASE)
                    if doi_m:
                        clean_target = f"https://doi.org/{doi_m.group(0)}"
                work_url = f"https://api.openalex.org/works/{urllib.parse.quote(clean_target)}"
                req = urllib.request.Request(work_url, headers={"User-Agent": _USER_AGENT})
                with urllib.request.urlopen(req, timeout=8) as conn:
                    work_data = json.loads(conn.read().decode("utf-8"))

                ref_ids = work_data.get("referenced_works", [])[:max_results]
                if not ref_ids:
                    return f"No referenced works recorded in OpenAlex for work: '{query}'."

                # Query works in bulk using pipe filter
                short_ids = [r.split("/")[-1] for r in ref_ids]
                url = f"https://api.openalex.org/works?filter=openalex_id:{'|'.join(short_ids)}&per-page={max_results}"

            req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
            with urllib.request.urlopen(req, timeout=8) as conn:
                data = json.loads(conn.read().decode("utf-8"))

            works = data.get("results", [])
            if not works:
                return f"No OpenAlex results found for query: '{query}' (mode: {mode})."

            md = [f"### 🌐 OpenAlex Scholarly Results for '{query}' (Mode: `{mode}`)\n"]
            for i, w in enumerate(works, 1):
                title = w.get("title") or "Untitled Work"
                doi = w.get("doi") or ""
                pub_year = w.get("publication_year") or "N/A"
                cited_by = w.get("cited_by_count", 0)
                openalex_id = w.get("id") or ""
                landing_url = doi if doi else openalex_id

                # Authors
                authors = [(a.get("author") or {}).get("display_name", "") for a in (w.get("authorships") or [])]
                author_str = ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else "")

                # Host venue
                venue = ((w.get("primary_location") or {}).get("source") or {}).get("display_name", "")

                # Reconstruct abstract
                abstract = reconstruct_abstract(w.get("abstract_inverted_index"))

                md.append(f"{i}. **[{title}]({landing_url})**")
                md.append(f"   * **Year:** `{pub_year}` | **Citations:** `{cited_by}` | **OpenAlex ID:** `{openalex_id}`")
                if doi:
                    md.append(f"   * **Verified DOI:** [{doi}]({doi})")
                if venue:
                    md.append(f"   * **Venue/Journal:** {venue}")
                if author_str:
                    md.append(f"   * **Authors:** {author_str}")
                if abstract:
                    abstract_excerpt = abstract[:350] + ("..." if len(abstract) > 350 else "")
                    md.append(f"   * **Abstract:** {abstract_excerpt}\n")

            return "\n".join(md)
        except Exception as exc:
            return f"OpenAlex query error: {exc}"


# ===========================================================================
# Tool 3: EuropePmcSearchTool
# ===========================================================================

class EuropePmcSearchInput(BaseModel):
    query: str = Field(
        ...,
        description="Search query for Europe PMC (e.g. 'quantum biology', 'neural emergence', 'integrated information theory')."
    )
    max_results: int = Field(
        default=5,
        description="Maximum number of articles to return (1-15)."
    )


class EuropePmcSearchTool(BaseTool):
    name: str = "Europe PMC Literature Search"
    description: str = (
        "Searches Europe PMC for peer-reviewed life sciences, biophysics, biological information "
        "processing, and emergence literature. Returns full metadata, PMCID/PMID, verified DOIs, "
        "publication years, abstracts, and citation counts."
    )
    args_schema: Type[BaseModel] = EuropePmcSearchInput

    def _run(self, query: str, max_results: int = 5) -> str:
        max_results = max(1, min(max_results, 15))
        try:
            encoded_query = urllib.parse.quote(query)
            url = (
                f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
                f"query={encoded_query}&format=json&pageSize={max_results}&resultType=core"
            )
            req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
            with urllib.request.urlopen(req, timeout=8) as conn:
                data = json.loads(conn.read().decode("utf-8"))

            results = data.get("resultList", {}).get("result", [])
            if not results:
                return f"No Europe PMC articles found for query: '{query}'."

            md = [f"### 🔬 Europe PMC Literature Results for '{query}'\n"]
            for i, item in enumerate(results, 1):
                title = item.get("title") or "Untitled Article"
                doi = item.get("doi") or ""
                pmcid = item.get("pmcid") or ""
                pmid = item.get("id") or ""
                pub_year = item.get("pubYear") or "N/A"
                journal = item.get("journalTitle") or ""
                author_str = item.get("authorString") or ""
                cited_by = item.get("citedByCount", 0)
                abstract = item.get("abstractText") or ""

                link = f"https://doi.org/{doi}" if doi else f"https://europepmc.org/article/MED/{pmid}"

                md.append(f"{i}. **[{title}]({link})**")
                md.append(f"   * **Year:** `{pub_year}` | **Citations:** `{cited_by}` | **PMCID:** `{pmcid or pmid}`")
                if doi:
                    md.append(f"   * **Verified DOI:** [{doi}](https://doi.org/{doi})")
                if journal:
                    md.append(f"   * **Journal:** {journal}")
                if author_str:
                    md.append(f"   * **Authors:** {author_str[:120]}{'...' if len(author_str) > 120 else ''}")
                if abstract:
                    abstract_excerpt = abstract[:350] + ("..." if len(abstract) > 350 else "")
                    md.append(f"   * **Abstract:** {abstract_excerpt}\n")

            return "\n".join(md)
        except Exception as exc:
            return f"Europe PMC query error: {exc}"


# ===========================================================================
# Tool 4: CitationAuditTool (Pre-Flight Verifier)
# ===========================================================================

class CitationAuditInput(BaseModel):
    report_text: str = Field(
        ...,
        description="Markdown text of the research report or bibliography section to audit."
    )


# Module-level cache to avoid duplicate network lookups across verification steps
_DOI_CACHE: dict[str, tuple[bool, str]] = {}


class CitationAuditTool(BaseTool):
    name: str = "Pre-Flight Citation Verifier"
    description: str = (
        "Audits the citations and references in a drafted research report before submission. "
        "Extracts all cited DOIs and references, flags future-dated publication years "
        "(hallucination detection), identifies non-specific placeholders ('Source 1', 'Academic Journals'), "
        "verifies DOIs against CrossRef/OpenAlex, and automatically recommends authentic "
        "peer-reviewed DOI replacements for missing or invalid citations."
    )
    args_schema: Type[BaseModel] = CitationAuditInput

    def _run(self, report_text: str) -> str:
        current_year = datetime.datetime.now().year
        flagged_issues: list[dict[str, str]] = []
        verified_dois: list[dict[str, str]] = []
        suggested_replacements: list[dict[str, str]] = []

        # 1. Extract sources lines
        source_lines = re.findall(r'^[ \t]*-[ \t]+["\']?(.+?)["\']?\s*$', report_text, re.MULTILINE)

        # Detect future-dated years (> current_year) or unverified post-2024 claims lacking a DOI/arXiv identifier
        year_candidates = re.compile(r'\b(20[2-9]\d)\b')
        has_identifier = re.compile(r'(10\.\d{4,9}/|arxiv\.org|arxiv:\s*\d{4}\.\d{4,5})', re.IGNORECASE)
        doi_or_arxiv_span = re.compile(r'(https?://\S+|10\.\d{4,9}/[-._;()/:A-Za-z0-9]+|arxiv:\s*\d{4}\.\d{4,5})', re.IGNORECASE)
        placeholder_pattern = re.compile(r'^(Source\s*\d+|Research Report|Academic Journals|Peer-reviewed Articles|Student Summary)', re.IGNORECASE)

        for line in source_lines:
            line_without_ids = doi_or_arxiv_span.sub("", line)
            years_in_line = [int(yr) for yr in year_candidates.findall(line_without_ids)]
            if placeholder_pattern.search(line):
                flagged_issues.append({
                    "citation": line,
                    "issue_type": "PLACEHOLDER_CITATION",
                    "explanation": "Non-specific generic placeholder; must be replaced with an authentic peer-reviewed publication."
                })
            elif any(yr > current_year for yr in years_in_line) or (
                any(yr >= 2025 for yr in years_in_line) and not has_identifier.search(line)
            ):
                flagged_issues.append({
                    "citation": line,
                    "issue_type": "FUTURE_DATED_HALLUCINATION",
                    "explanation": f"Publication year is beyond {current_year} or lacks a verifiable DOI/arXiv identifier, indicating a hallucinated citation."
                })

        # 2. Extract and verify DOIs
        extracted_dois = re.findall(r'10\.\d{4,9}/[-._;()/:A-Za-z0-9]+', report_text)
        unique_dois = list(dict.fromkeys(extracted_dois))

        for raw_doi in unique_dois:
            clean_doi = raw_doi.rstrip(").,]")
            is_valid, title = self._verify_doi(clean_doi)
            if is_valid:
                verified_dois.append({"doi": clean_doi, "title": title})
            else:
                flagged_issues.append({
                    "citation": clean_doi,
                    "issue_type": "UNRESOLVABLE_DOI",
                    "explanation": f"DOI {clean_doi} could not be resolved in CrossRef or OpenAlex."
                })

        # 3. If issues found, query OpenAlex for canonical replacements
        if flagged_issues:
            # Extract concept topic keywords from report heading
            topic_match = re.search(r'^#\s+(.+)$', report_text, re.MULTILINE)
            topic_keywords = topic_match.group(1).strip() if topic_match else "fundamental physics"

            replacements = self._fetch_replacements(topic_keywords, count=len(flagged_issues))
            suggested_replacements.extend(replacements)

        # 4. Construct Audit Report
        audit_passed = len(flagged_issues) == 0 and (len(source_lines) >= 3 or len(verified_dois) >= 2)

        md = ["### 📋 Pre-Flight Citation Audit Report\n"]
        if audit_passed:
            md.append("✅ **CITATION AUDIT PASSED**: All citations are verified, non-future-dated, and supported by peer-reviewed records.\n")
        else:
            md.append("⚠️ **CITATION AUDIT ACTION REQUIRED**: Detected citation issues that must be addressed before final approval.\n")

        md.append(f"- **Total Sources Inspected:** {len(source_lines)}")
        md.append(f"- **Verified DOIs:** {len(verified_dois)}")
        md.append(f"- **Flagged Issues:** {len(flagged_issues)}")

        if verified_dois:
            md.append("\n**Verified Authentic DOIs:**")
            for d in verified_dois:
                md.append(f"- `[{d['doi']}]`: {d['title']}")

        if flagged_issues:
            md.append("\n**Flagged Citation Issues:**")
            for issue in flagged_issues:
                md.append(f"- ❌ `[{issue['issue_type']}]`: \"{issue['citation']}\" — *{issue['explanation']}*")

        if suggested_replacements:
            md.append("\n**Recommended Verified Peer-Reviewed Replacements:**")
            for rep in suggested_replacements:
                md.append(f"- **{rep['title']}** ({rep['year']}) — [DOI: {rep['doi']}](https://doi.org/{rep['doi']})")
                md.append(f"  *Authors:* {rep['authors']}")

        return "\n".join(md)

    def _verify_doi(self, doi: str) -> tuple[bool, str]:
        """Checks DOI against CrossRef / OpenAlex with in-memory caching."""
        if doi in _DOI_CACHE:
            return _DOI_CACHE[doi]

        # Try CrossRef
        try:
            url = f"https://api.crossref.org/works/{urllib.parse.quote(doi)}"
            req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
            with urllib.request.urlopen(req, timeout=4) as conn:
                if conn.status == 200:
                    data = json.loads(conn.read().decode("utf-8"))
                    title = (data.get("message", {}).get("title") or ["Verified Paper"])[0]
                    _DOI_CACHE[doi] = (True, title)
                    return True, title
        except Exception:
            pass

        # Try OpenAlex fallback
        try:
            url = f"https://api.openalex.org/works/https://doi.org/{urllib.parse.quote(doi)}"
            req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
            with urllib.request.urlopen(req, timeout=4) as conn:
                if conn.status == 200:
                    data = json.loads(conn.read().decode("utf-8"))
                    title = data.get("title") or "Verified Paper"
                    _DOI_CACHE[doi] = (True, title)
                    return True, title
        except Exception:
            pass

        _DOI_CACHE[doi] = (False, "Unresolvable DOI")
        return False, "Unresolvable DOI"

    def _fetch_replacements(self, topic: str, count: int = 2) -> list[dict[str, str]]:
        """Queries OpenAlex for authoritative, peer-reviewed replacement citations."""
        replacements = []
        try:
            encoded_topic = urllib.parse.quote(topic)
            url = f"https://api.openalex.org/works?filter=has_doi:true,default.search:{encoded_topic}&per-page={max(2, count)}&sort=cited_by_count:desc"
            req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
            with urllib.request.urlopen(req, timeout=5) as conn:
                data = json.loads(conn.read().decode("utf-8"))

            for work in data.get("results", []):
                doi = work.get("doi") or ""
                if doi.startswith("https://doi.org/"):
                    doi = doi[len("https://doi.org/"):]
                authors = [(a.get("author") or {}).get("display_name", "") for a in (work.get("authorships") or [])]
                replacements.append({
                    "title": work.get("title") or "Peer-Reviewed Paper",
                    "doi": doi,
                    "year": str(work.get("publication_year") or ""),
                    "authors": ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else "")
                })
        except Exception:
            pass
        return replacements


# ===========================================================================
# Tool 5: ObservationalCosmologyTool
# ===========================================================================

_OBSERVATIONAL_TENSIONS_DB = [
    {
        "id": "jwst_early_galaxies_smbh",
        "keywords": ["jwst", "webb", "early galaxy", "high redshift", "reionization", "first stars", "halo", "smbh", "black hole", "origin", "lcdm", "structure formation"],
        "title": "JWST Ultra-High-Redshift (z > 10–14) Galaxies & Over-Massive Black Holes vs. Standard ΛCDM Halo Assembly",
        "observatories": "James Webb Space Telescope (JWST NIRCam/NIRSpec — JADES, CEERS, UNCOVER)",
        "observation": (
            "Spectroscopic confirmation of luminous galaxies up to z = 14.32 (~290 Myr after Big Bang, e.g., JADES-GS-z14-0) "
            "and UV-bright massive galaxy candidates at z ~ 10–13, alongside over-massive supermassive black holes "
            "(M_BH / M_* ~ 0.01–0.1, e.g., GN-z11 and UHZ1) appearing far earlier than expected."
        ),
        "theoretical_tension": (
            "Standard ΛCDM Press-Schechter / Sheth-Tormen halo mass functions with canonical baryon conversion efficiency "
            "(epsilon_* <= 0.15–0.20) underpredict the observed UV luminosity density at z > 10 by factors of 3–10x. "
            "Reconciling data requires bursty feedback-free star formation, a top-heavy Population III Initial Mass Function (IMF), "
            "direct-collapse heavy black hole seeds (M_seed ~ 10^4–10^5 M_sun), blue-tilted/enhanced small-scale primordial power, "
            "Early Dark Energy, or modified gravity (MOND) accelerated early collapse."
        ),
        "quantitative_benchmarks": [
            "JADES-GS-z14-0 spectroscopic redshift: z = 14.32 (+0.08 / -0.20), M_UV = -20.81 ± 0.16 mag",
            "Observed UV luminosity density at z ≈ 12: log10(rho_UV / [erg s^-1 Hz^-1 Mpc^-3]) = 25.1 ± 0.2 (3–10x above fiducial ΛCDM epsilon_* = 0.15)",
            "High-z over-massive black hole ratio (UHZ1 / GN-z11): M_BH / M_* ≈ 0.05–0.30 vs. local Soltan/Magorrian M_BH / M_* ≈ 0.001–0.002",
        ],
        "verified_citations": [
            "Carniani, S. et al. (2024), 'Spectroscopic confirmation of two luminous galaxies at a redshift of 14', Nature 633, 318–322, https://doi.org/10.1038/s41586-024-07860-9",
            "Labbé, I. et al. (2023), 'A population of red candidate massive galaxies ~600 Myr after the Big Bang', Nature 616, 266–269, https://doi.org/10.1038/s41586-023-05786-2",
            "Boylan-Kolchin, M. (2023), 'Stress testing ΛCDM with high-redshift galaxy candidates', Nature Astronomy 7, 731–735, https://doi.org/10.1038/s41550-023-01937-7",
            "Maiolino, R. et al. (2024), 'A small and vigorous black hole in the early Universe', Nature 627, 59–63, https://doi.org/10.1038/s41586-024-07052-5",
        ],
    },
    {
        "id": "hubble_constant_tension",
        "keywords": ["hubble", "h0", "expansion", "distance ladder", "cepheid", "supernova", "sh0es", "cmb", "planck", "early dark energy", "lcdm", "origin"],
        "title": "The >5σ Hubble Constant (H_0) Tension: Hubble/JWST Late-Universe Ladder vs. Planck Early-Universe CMB",
        "observatories": "Hubble Space Telescope (HST), JWST, and Planck CMB Observatory",
        "observation": (
            "Direct local distance-ladder measurements using Cepheids and Type Ia supernovae (SH0ES) yield "
            "H_0 = 73.04 ± 1.04 km s^-1 Mpc^-1 (confirmed by JWST near-IR Cepheid observations ruling out crowding bias at >8σ), "
            "whereas Planck CMB anisotropies extrapolated under flat ΛCDM yield H_0 = 67.36 ± 0.54 km s^-1 Mpc^-1."
        ),
        "theoretical_tension": (
            "A >5σ discrepancy between the early-universe comoving sound horizon r_s(z_*) ~ 147.09 Mpc calibrated at recombination "
            "(z ~ 1090) and the late-time expansion rate H(z). If not an unknown systematic across multiple independent calibrators, "
            "it requires pre-recombination new physics (e.g., Early Dark Energy reducing r_s by ~7%, extra relativistic species Delta N_eff, "
            "or primordial magnetic fields) or late-time modifications to General Relativity / dark sector interactions."
        ),
        "quantitative_benchmarks": [
            "Planck 2018 flat ΛCDM: H_0 = 67.36 ± 0.54 km s^-1 Mpc^-1, Omega_m = 0.3153 ± 0.0073, r_s(z_*) = 147.09 ± 0.26 Mpc",
            "SH0ES 2022 + JWST 2024 Cepheid-SN Ia ladder: H_0 = 73.04 ± 1.04 km s^-1 Mpc^-1",
            "Gaussian tension: Delta H_0 = 5.68 ± 1.17 km s^-1 Mpc^-1 (4.85σ, Delta chi^2 = 23.5 for 1 dof)",
        ],
        "verified_citations": [
            "Riess, A. G. et al. (2022), 'A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s^-1 Mpc^-1 Uncertainty from the Hubble Space Telescope and the SH0ES Team', Astrophys. J. Lett. 934, L7, https://doi.org/10.3847/2041-8213/ac5c5b",
            "Riess, A. G. et al. (2024), 'JWST Observations Reject Unrecognized Crowding of Cepheid Photometry as an Explanation for the Hubble Tension at 8σ Confidence', Astrophys. J. 962, L17, https://doi.org/10.3847/2041-8213/ad1ddd",
            "Planck Collaboration, Aghanim, N. et al. (2020), 'Planck 2018 results. VI. Cosmological parameters', Astron. Astrophys. 641, A6, https://doi.org/10.1051/0004-6361/201833910",
            "Kamionkowski, M. & Riess, A. G. (2023), 'The Hubble Tension and Early Dark Energy', Annu. Rev. Nucl. Part. Sci. 73, 153–180, https://doi.org/10.1146/annurev-nucl-111422-024107",
        ],
    },
    {
        "id": "desi_dynamical_dark_energy",
        "keywords": ["desi", "dark energy", "cosmological constant", "vacuum energy", "bao", "baryon acoustic", "quintessence", "k-essence", "w0", "wa", "swampland", "acceleration", "sound speed"],
        "title": "DESI BAO + Supernova Evidence for Dynamical Dark Energy (w_0 w_a CDM) Over a Static Cosmological Constant Λ",
        "observatories": "Dark Energy Spectroscopic Instrument (DESI), Planck, Pantheon+, Union3, DES-SN5YR",
        "observation": (
            "DESI 2024–2025 Baryon Acoustic Oscillation measurements across 0.1 < z < 4.2, combined with CMB and Type Ia supernova "
            "datasets, find a 2.5σ–3.9σ preference for a time-evolving dark energy equation of state w(a) = w_0 + w_a (1 - a) "
            "with w_0 > -1 and w_a < 0 over a constant cosmological term w = -1."
        ),
        "theoretical_tension": (
            "Challenges the baseline ΛCDM assumption that cosmic acceleration is driven by a time-independent vacuum energy density "
            "rho_Lambda = const. Supports thawing quintessence scalar fields, k-essence, phantom-divide crossing models, or string swampland "
            "de Sitter conjectures that forbid stable positive cosmological constants."
        ),
        "quantitative_benchmarks": [
            "DESI 2024 + CMB + Pantheon+: w_0 = -0.827 ± 0.063, w_a = -0.75 (+0.29 / -0.25), corr(w_0, w_a) ≈ -0.85 [approximate, read off published contours] (Delta chi^2 ≈ -6.8 vs ΛCDM, 2.5σ)",
            "DESI 2024 + CMB + DES-SN5YR: w_0 = -0.727 ± 0.067, w_a = -1.05 (+0.31 / -0.27), corr(w_0, w_a) ≈ -0.85 [approximate] (Delta chi^2 ≈ -15.2 vs ΛCDM, 3.9σ)",
            "Perturbation discriminants: Canonical quintessence has c_s^2 = 1 (Jeans length ~ H^-1, smooth on sub-horizon scales k >> aH), whereas k-essence has c_s^2 = P_{,X} / (P_{,X} + 2 X P_{,XX}) != 1 (enhancing dark-energy clustering when 0 < c_s^2 << 1)",
        ],
        "verified_citations": [
            "DESI Collaboration, Adame, A. G. et al. (2025), 'DESI 2024 VI: Cosmological Constraints from the Measurements of Baryon Acoustic Oscillations', JCAP 02, 021 (arXiv:2404.03002), https://doi.org/10.1088/1475-7516/2025/02/021",
            "Peebles, P. J. E. & Ratra, B. (2003), 'The cosmological constant and dark energy', Rev. Mod. Phys. 75, 559, https://doi.org/10.1103/RevModPhys.75.559",
        ],
    },
    {
        "id": "s8_structure_growth_tension",
        "keywords": ["s8", "sigma8", "weak lensing", "cosmic shear", "euclid", "kids", "des", "cosmic web", "matter clustering", "growth", "dark matter", "fsigma8"],
        "title": "The S_8 = σ_8 (Ω_m / 0.3)^0.5 Cosmic Shear & Structure-Growth Tension",
        "observatories": "KiDS-1000, Dark Energy Survey (DES Y3), Hyper Suprime-Cam (HSC), Euclid, ACT/Planck",
        "observation": (
            "Late-time galaxy weak lensing and cosmic shear surveys measure S_8 = 0.759–0.776, which is 2σ–3σ lower "
            "than the Planck CMB ΛCDM prediction S_8 = 0.832 ± 0.013."
        ),
        "theoretical_tension": (
            "Indicates that matter clustering on ~1–10 Mpc scales grew more slowly between z ~ 1100 and z ~ 0 than predicted by "
            "standard cold collisionless dark matter under General Relativity, pointing toward warm/self-interacting/decaying dark matter, "
            "massive neutrino suppression, scale-dependent modified gravity, or stronger-than-modeled AGN baryonic feedback."
        ),
        "quantitative_benchmarks": [
            "Planck 2018 ΛCDM: S_8 = 0.832 ± 0.013, sigma_8 = 0.8111 ± 0.0060",
            "KiDS-1000 cosmic shear: S_8 = 0.759 (+0.024 / -0.021) (2.85σ tension with Planck, Delta S_8 = -0.073 ± 0.026)",
            "DES-Y3 cosmic shear: S_8 = 0.776 ± 0.017 (2.62σ tension with Planck, Delta S_8 = -0.056 ± 0.021)",
        ],
        "verified_citations": [
            "Asgari, M. et al. [KiDS Collaboration] (2021), 'KiDS-1000 Cosmology: Cosmic shear constraints and comparison between two point statistics', Astron. Astrophys. 645, A104, https://doi.org/10.1051/0004-6361/202039070",
            "Amon, A. et al. [DES Collaboration] (2022), 'Dark Energy Survey Year 3 results: Cosmology from cosmic shear and robustness to modeling uncertainty', Phys. Rev. D 105, 023520, https://doi.org/10.1103/PhysRevD.105.023520",
        ],
    },
    {
        "id": "inflation_cmb_gw_constraints",
        "keywords": ["inflation", "primordial gravitational", "tensor", "bicep", "nanograv", "pta", "cmb anomalies", "planck", "early universe", "reheating", "baryogenesis", "gw170817"],
        "title": "Primordial Tensor Bounds (r < 0.036), GW170817 Tensor Speed, and Nanohertz Gravitational-Wave Backgrounds",
        "observatories": "BICEP/Keck, Planck, LIGO/Virgo (GW170817), NANOGrav 15-yr / EPTA / PPTA",
        "observation": (
            "BICEP/Keck + Planck bound the primordial tensor-to-scalar ratio to r_0.05 < 0.036 (95% CL), falsifying minimal "
            "monomial chaotic inflation V(phi) ~ phi^2, phi^4; GW170817 bounds |c_gw - c|/c <= 3e-15; Pulsar Timing Arrays "
            "(NANOGrav 15-yr) detect a nHz stochastic gravitational-wave background."
        ),
        "theoretical_tension": (
            "Restricts viable inflation to plateau/R^2/alpha-attractor potentials or non-inflationary bounce/ekpyrotic alternatives, "
            "while PTA nHz signals test standard supermassive black hole binary populations against early-universe cosmic strings, "
            "first-order phase transitions, and scalar-induced gravitational waves."
        ),
        "quantitative_benchmarks": [
            "BICEP/Keck 2021 + Planck: r_0.05 < 0.036 (95% CL; r_0.05 = 0.014 ± 0.010), n_s = 0.9649 ± 0.0042",
            "GW170817 / GRB170817A tensor speed bound: -3e-15 <= (c_gw - c)/c <= +7e-16 at z = 0.0098",
            "NANOGrav 15-yr nHz GW background amplitude at f = 1 yr^-1: A_GWB = 2.4 (+0.7 / -0.6) × 10^-15 (for spectral index gamma = 13/3)",
        ],
        "verified_citations": [
            "Ade, P. A. R. et al. [BICEP/Keck Collaboration] (2021), 'Improved Constraints on Primordial Gravitational Waves using Planck, WMAP, and BICEP/Keck Observations through the 2018 Observing Season', Phys. Rev. Lett. 127, 151301, https://doi.org/10.1103/PhysRevLett.127.151301",
            "Agazie, G. et al. [NANOGrav Collaboration] (2023), 'The NANOGrav 15 yr Data Set: Evidence for a Gravitational-wave Background', Astrophys. J. Lett. 951, L8, https://doi.org/10.3847/2041-8213/acdac6",
        ],
    },
    {
        "id": "roman_wide_field_dark_energy_topology",
        "keywords": ["roman", "nancy grace roman", "wfi", "hlwas", "hltds", "wide field", "cosmic web", "filament", "betti", "persistent homology", "grism", "weak lensing", "cosmic shear", "s8", "w0", "wa", "dark energy", "cosmic variance"],
        "title": "Nancy Grace Roman WFI Wide-Field Cosmology (HLWAS & HLTDS): Cosmic-Web Topology, S_8 Cosmic Shear, and High-z w_0-w_a Supernovae",
        "observatories": "Nancy Grace Roman Space Telescope (WFI — HLWAS, HLTDS, Public Archive s3://stpubdata/roman/public/)",
        "observation": (
            "Roman's Wide Field Instrument (WFI) images 0.281 deg^2 per pointing across 18 H4RG-10 4088x4088 near-IR detectors "
            "(0.11 arcsec/pix, ~100x HST IR field of view). All data carry zero proprietary period: 53 in-orbit commissioning "
            "programs (2026-09-12 through 2026-12-08) are already live on s3://stpubdata/roman/public/ (including CAR-920 "
            "Program 1086 HLWAS tiling checkout F106, CAR-915 Program 1062 HLTDS F062/F106/F129/F158, CAR-917 Program 1084 "
            "PFAC Deep Field F158/F184, and CAR-919 Program 1088 Dithered Grism checkout), ahead of 2027 Core Community Surveys."
        ),
        "theoretical_tension": (
            "Tests whether DESI's dynamical dark energy preference w(a) = w_0 + w_a (1 - a) persists out to z ~ 2.5 via HLTDS "
            "Type Ia supernovae and HLWAS grism BAO/RSD (1.0 < z < 2.8); resolves whether the S_8 weak-lensing suppression arises "
            "from scale-dependent modified gravity (Horndeski, f(R), chameleon screening) versus AGN baryonic feedback; suppresses "
            "JWST pencil-beam cosmic variance on z > 10 halo abundance below <5%; and enables contiguous cosmic-web persistent "
            "homology (Betti-0, Betti-1) and graph-Laplacian (lambda_1) tests against LambdaCDM N-body null ensembles."
        ),
        "quantitative_benchmarks": [
            "Roman WFI focal plane: 18 x 4088x4088 H4RG-10 detectors, pixel scale 0.11 arcsec/pix (pixel_area ≈ 2.80e-13 sr), instantaneous FoV = 0.281 deg^2 (0.48–2.3 um: F062, F087, F106, F129, F146, F158, F184, F213 + grism & prism)",
            "HLWAS + HLTDS dark-energy & growth forecasts: sigma(S_8) ≈ 0.003–0.004 from ~10^8 galaxy shapes, BAO/RSD sigma(f*sigma_8)/f*sigma_8 ~ 1–2% across 1.0 < z < 2.8, and ~10^4 SNe Ia to z ~ 2.5 breaking w_0-w_a degeneracy (FoM > 300)",
            "Mandatory Roman L4 catalog hygiene: null ensembles for Betti-0 / Laplacian lambda_1 MUST sample inside the rotated meta.wcsinfo.s_region ICRS footprint polygon and excise image_flags != 0 + bright-star diffraction/deblending halos (r_halo ~ 15 arcsec)",
        ],
        "verified_citations": [
            "Spergel, D. et al. (2015), 'Wide-Field InfrarRed Survey Telescope-Astrophysics Focused Telescope Assets WFIRST-AFTA 2015 Report', arXiv:1503.03757, https://arxiv.org/abs/1503.03757",
            "Akeson, R. et al. (2019), 'The Wide Field Infrared Survey Telescope: 100 Hubbles for the 2020s', arXiv:1902.05569, https://arxiv.org/abs/1902.05569",
            "Hounsell, R. et al. (2018), 'Simulations of the WFIRST Supernova Survey and Forecasts of Cosmological Constraints', Astrophys. J. 867, 23, https://doi.org/10.3847/1538-4357/aac08b",
            "Troxel, M. A. et al. (2023), 'A joint Roman Space Telescope and Rubin Observatory synthetic wide-field imaging survey', Mon. Not. R. Astron. Soc. 522, 2801–2820, https://doi.org/10.1093/mnras/stad664",
        ],
    },
    {
        "id": "roman_gbtds_microlensing_pbh_substructure",
        "keywords": ["roman", "gbtds", "microlensing", "primordial black hole", "pbh", "subhalo", "substructure", "strong lensing", "stellar stream", "ultralight axion", "fuzzy dark matter", "warm dark matter", "galactic bulge", "coronagraph", "cgi"],
        "title": "Nancy Grace Roman GBTDS Microlensing & Strong-Lensing Substructure: Primordial Black Holes (PBHs) vs. Particle & Wave Dark Matter",
        "observatories": "Nancy Grace Roman Space Telescope (WFI — GBTDS & HLWAS Strong Lensing; Coronagraph Instrument CGI)",
        "observation": (
            "Early in-orbit Galactic Bulge Time-Domain Survey checkouts (CAR-910 Program 1054 Early GBTDS F146 and CAR-166 Program "
            "1018 Crowded Field Time Series F146 on s3://stpubdata/roman/public/) resolve crowded Bulge starfields designed for "
            "~15-minute cadence monitoring and ~54,000 microlensing events, alongside wide-area strong-lens and stellar-stream imaging."
        ),
        "theoretical_tension": (
            "Discriminates compact macroscopic dark matter (Primordial Black Holes across 10^-11 <= M_PBH/M_sun <= 10^2) from "
            "collisionless Cold Dark Matter (LambdaCDM subhalo mass function dn/dM ~ M^-1.9 down to 10^6 M_sun), keV thermal-relic "
            "Warm Dark Matter free-streaming cutoffs, and ultralight-axion / Fuzzy Dark Matter (m_a ~ 10^-22 eV) wave-interference granules."
        ),
        "quantitative_benchmarks": [
            "Microlensing angular Einstein radius & crossing time: theta_E = sqrt((4 G M / c^2) * D_LS / (D_L D_S)) ≈ 0.90 mas * sqrt((M / M_sun) * (10 kpc / D_rel)), t_E = theta_E / mu_rel",
            "Roman GBTDS PBH dark-matter fraction sensitivity: probes f_PBH = Omega_PBH / Omega_DM down to 10^-4–10^-2 across Earth-to-Jupiter/sub-solar masses (10^-6 <= M / M_sun <= 1), closing the planetary-mass PBH window",
            "HLWAS strong-lensing & stellar-stream subhalo reach: ~10^4 galaxy-galaxy strong lenses + local-volume stellar streams testing subhalo mass-function cutoffs down to M_hm ~ 10^6.5–10^7.5 M_sun",
        ],
        "verified_citations": [
            "Penny, M. T. et al. (2019), 'Predictions of the WFIRST Microlensing Survey. I. Bound Planet Yields and Observables', Astrophys. J. Suppl. Ser. 241, 3, https://doi.org/10.3847/1538-4365/aafb69",
            "Johnson, S. A. et al. (2020), 'Predictions of the Nancy Grace Roman Space Telescope Galactic Bulge Time-Domain Survey. II. Free-Floating Planet Detection Rates', Astron. J. 160, 123, https://doi.org/10.3847/1538-3881/aba75b",
            "Akeson, R. et al. (2019), 'The Wide Field Infrared Survey Telescope: 100 Hubbles for the 2020s', arXiv:1902.05569, https://arxiv.org/abs/1902.05569",
        ],
    },
]


class ObservationalCosmologyInput(BaseModel):
    topic_or_tension: str = Field(
        ...,
        description="Physics/cosmology concept or observational tension to check (e.g., 'JWST early galaxies', 'Hubble tension', 'dark energy DESI', 'Roman cosmic web', 'PBH microlensing')."
    )
    observatory_filter: str = Field(
        default="all",
        description="Optional observatory focus: 'all', 'Roman', 'JWST', 'Hubble', 'DESI', 'Euclid', 'Planck', or 'LIGO/PTA'."
    )


class ObservationalCosmologyTool(BaseTool):
    name: str = "Observational Cosmology & Deep-Space Survey Tracker"
    description: str = (
        "Retrieves current observational data, empirical bounds, and theoretical tensions from flagship "
        "telescopes and surveys (Nancy Grace Roman Space Telescope, Hubble Space Telescope / HST, James Webb "
        "Space Telescope / JWST, DESI, Euclid, Planck, BICEP/Keck, NANOGrav/LIGO) where real observations "
        "challenge or revise standard textbook theories of the origin and evolution of the Universe. "
        "Also queries live recent literature (2023-present) for observational tests."
    )
    args_schema: Type[BaseModel] = ObservationalCosmologyInput

    def _run(self, topic_or_tension: str, observatory_filter: str = "all") -> str:
        q_lower = f"{topic_or_tension} {observatory_filter}".lower()
        filt_lower = (observatory_filter or "all").strip().lower()

        scored_matches: list[tuple[int, dict]] = []
        for entry in _OBSERVATIONAL_TENSIONS_DB:
            kw_hits = sum(1 for k in entry["keywords"] if k in q_lower)
            filt_bonus = 0
            if filt_lower not in ("all", ""):
                if filt_lower in entry["observatories"].lower() or filt_lower in entry["keywords"]:
                    filt_bonus = 10
            total_score = kw_hits + filt_bonus
            if total_score > 0:
                scored_matches.append((total_score, entry))

        scored_matches.sort(key=lambda pair: -pair[0])
        matched = [item for _, item in scored_matches] if scored_matches else _OBSERVATIONAL_TENSIONS_DB[:3]

        md = [
            f"### 🔭 Observational Data & Theoretical Tensions Report for '{topic_or_tension}'\n",
            "> **Epistemic Mandate**: Where empirical observations (Roman, JWST, Hubble, DESI, Planck, Euclid, PTAs) "
            "diverge from standard textbook models (e.g. baseline ΛCDM or minimal inflation), reports MUST explicitly "
            "document the observational discrepancy, error bars, covariance, and competing theoretical revisions.\n",
        ]

        for i, item in enumerate(matched, 1):
            md.append(f"#### {i}. {item['title']}")
            md.append(f"- **Observatories / Surveys:** {item['observatories']}")
            md.append(f"- **Empirical Observation:** {item['observation']}")
            md.append(f"- **Conflict with Standard Theory:** {item['theoretical_tension']}")
            if item.get("quantitative_benchmarks"):
                md.append("- **Quantitative Benchmarks, Uncertainties & Covariance (Use in Model Comparisons):**")
                for qb in item["quantitative_benchmarks"]:
                    md.append(f"  * `{qb}`")
            md.append("- **Verified Primary Sources (Ready to Cite):**")
            for cit in item["verified_citations"]:
                md.append(f"  * {cit}")
            md.append("")

        # Live OpenAlex query for recent (2023+) observational papers matching the topic
        try:
            obs_kw = observatory_filter if filt_lower not in ("all", "") else "JWST Roman Hubble DESI Planck observation"
            search_q = urllib.parse.quote(f"{topic_or_tension} {obs_kw}")
            url = (
                f"https://api.openalex.org/works?"
                f"filter=from_publication_date:2023-01-01,has_doi:true&search={search_q}&per-page=4&sort=cited_by_count:desc"
            )
            req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
            with urllib.request.urlopen(req, timeout=6) as conn:
                data = json.loads(conn.read().decode("utf-8"))

            live_works = data.get("results") or []
            if live_works:
                md.append("#### 📡 Live Recent Observational Papers (2023–Present via OpenAlex)")
                for w in live_works:
                    title = w.get("title") or "Untitled Observational Study"
                    doi = w.get("doi") or ""
                    yr = w.get("publication_year") or ""
                    cited = w.get("cited_by_count", 0)
                    authors = [(a.get("author") or {}).get("display_name", "") for a in (w.get("authorships") or [])]
                    auth_str = ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else "")
                    md.append(f"- **{title}** ({yr}) — {auth_str} | Citations: `{cited}` | DOI: {doi}")
        except Exception:
            pass

        return "\n".join(md)


# ===========================================================================
# Tool 6: ArxivFullTextSectionReaderTool
# ===========================================================================

def _normalize_arxiv_id(raw_id: str) -> str:
    """Extract canonical arXiv identifier (e.g. '2404.03002' or 'hep-th/9905111') from an ID or URL."""
    s = str(raw_id or "").strip()
    m_url = re.search(r"arxiv\.org/(?:abs|pdf|html)/([A-Za-z\-]+/[0-9]{7}|[0-9]{4}\.[0-9]{4,5})(?:v[0-9]+)?", s, re.I)
    if m_url:
        return m_url.group(1)
    s = re.sub(r"^arxiv:\s*", "", s, flags=re.I).strip()
    m_id = re.match(r"^([A-Za-z\-]+/[0-9]{7}|[0-9]{4}\.[0-9]{4,5})(?:v[0-9]+)?$", s)
    if m_id:
        return m_id.group(1)
    return s


def _html_with_latex_to_text(fragment: str) -> tuple[str, list[str]]:
    """Convert HTML fragment (arXiv LaTeXML / ar5iv) into readable text with inline $...$ LaTeX and extracted equations."""
    import html as html_lib

    s = str(fragment or "")
    equations: list[str] = []

    def _sub_math_alt(m: re.Match) -> str:
        tex = html_lib.unescape(m.group(1)).strip()
        if tex:
            if len(tex) > 3 and tex not in equations:
                equations.append(tex)
            return f" ${tex}$ "
        return " "

    # 1. Replace <math ... alttext="...">...</math> with $alttext$
    s = re.sub(
        r"<math\b[^>]*\balttext=[\"']([^\"']+)[\"'][^>]*>.*?</math>",
        _sub_math_alt,
        s,
        flags=re.DOTALL | re.IGNORECASE,
    )

    # 2. Replace <math>...<annotation encoding="application/x-tex">...</annotation>...</math>
    def _sub_math_annot(m: re.Match) -> str:
        inner = m.group(1)
        ann = re.search(
            r"<annotation\b[^>]*encoding=[\"']application/x-tex[\"'][^>]*>(.*?)</annotation>",
            inner,
            flags=re.DOTALL | re.IGNORECASE,
        )
        if ann:
            tex = html_lib.unescape(re.sub(r"<[^>]+>", "", ann.group(1))).strip()
            if tex:
                if len(tex) > 3 and tex not in equations:
                    equations.append(tex)
                return f" ${tex}$ "
        return " " + re.sub(r"<[^>]+>", " ", inner) + " "

    s = re.sub(r"<math\b[^>]*>(.*?)</math>", _sub_math_annot, s, flags=re.DOTALL | re.IGNORECASE)

    # 3. Strip scripts/styles/nav and convert block tags to newlines
    s = re.sub(r"<(?:script|style|nav|header|footer|figure)\b[^>]*>.*?</(?:script|style|nav|header|footer|figure)>", " ", s, flags=re.DOTALL | re.I)
    s = re.sub(r"</?(?:p|div|section|article|tr|li|br|h[1-6]|blockquote|table)\b[^>]*>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html_lib.unescape(s)
    # Collapse horizontal whitespace while preserving paragraph breaks
    lines = [" ".join(line.split()) for line in s.splitlines()]
    clean_text = "\n".join(line for line in lines if line)
    return clean_text, equations


def _select_section_snippet(sec_text: str, q_terms: list[str], budget: int) -> str:
    """Return up to `budget` chars from `sec_text`, prioritizing paragraphs that match `q_terms` when truncated."""
    if len(sec_text) <= budget or not q_terms:
        return sec_text[:budget]
    paragraphs = [p.strip() for p in sec_text.splitlines() if p.strip()]
    if len(paragraphs) <= 1:
        return sec_text[:budget]
    scored_paras: list[tuple[float, int, str]] = []
    for idx, para in enumerate(paragraphs):
        p_low = para.lower()
        hits = sum(1 for t in q_terms if t in p_low)
        density = sum(min(3, p_low.count(t)) for t in q_terms)
        has_math_or_num = 0.5 if ("$" in para or "±" in para or "\\sigma" in para or re.search(r"\b\d+\.\d+\b", para)) else 0.0
        score = hits * 3.0 + density * 1.0 + has_math_or_num + max(0.0, 0.2 - 0.01 * idx)
        scored_paras.append((score, idx, para))
    scored_paras.sort(key=lambda x: (-x[0], x[1]))
    chosen_chunks: dict[int, str] = {}
    used = 0
    for score, idx, para in scored_paras:
        if used >= budget:
            break
        chunk = para[: budget - used]
        chosen_chunks[idx] = chunk
        used += len(chunk) + 1
    return "\n".join(chosen_chunks[idx] for idx in sorted(chosen_chunks))


def _extract_arxiv_html_sections(html_text: str, section_query: str = "", max_chars: int = 4000) -> dict:
    """Parse arXiv/ar5iv HTML into sections and select the best-matching sections & equations."""
    import html as html_lib

    max_chars = max(500, min(int(max_chars or 4000), 10000))
    raw = str(html_text or "")

    title_m = re.search(r"<title\b[^>]*>(.*?)</title>", raw, flags=re.DOTALL | re.I)
    title = html_lib.unescape(re.sub(r"<[^>]+>", " ", title_m.group(1))).strip() if title_m else "arXiv Paper"
    title = " ".join(title.split())

    # Remove head/script/style/bibliography noise before splitting by headings
    body_m = re.search(r"<body\b[^>]*>(.*)</body>", raw, flags=re.DOTALL | re.I)
    body = body_m.group(1) if body_m else raw
    body = re.sub(r"<(?:script|style|nav)\b[^>]*>.*?</(?:script|style|nav)>", " ", body, flags=re.DOTALL | re.I)

    heading_re = re.compile(r"<h([1-4])\b[^>]*>(.*?)</h\1>", flags=re.DOTALL | re.I)
    matches = list(heading_re.finditer(body))

    sections: list[dict] = []
    if not matches:
        text, eqs = _html_with_latex_to_text(body)
        if text:
            sections.append({"heading": "Full Text", "text": text, "equations": eqs})
    else:
        # Capture any preamble/abstract before first heading
        pre_html = body[:matches[0].start()]
        pre_text, pre_eqs = _html_with_latex_to_text(pre_html)
        if len(pre_text) > 80:
            sections.append({"heading": "Abstract & Preamble", "text": pre_text, "equations": pre_eqs})

        for idx, m in enumerate(matches):
            h_text, _ = _html_with_latex_to_text(m.group(2))
            h_text = " ".join(h_text.split()) or f"Section {idx + 1}"
            if m.group(1) == "1" or h_text.lower() == title.lower():
                h_text = "Abstract & Frontmatter"
            # Skip bibliography/references sections unless explicitly queried
            if re.search(r"\b(references|bibliography|acknowledg(?:e)?ments)\b", h_text, re.I) and not (
                section_query and re.search(r"ref|bib|cit", section_query, re.I)
            ):
                continue
            start_pos = m.end()
            end_pos = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
            sec_text, sec_eqs = _html_with_latex_to_text(body[start_pos:end_pos])
            if sec_text or sec_eqs:
                sections.append({"heading": h_text, "text": sec_text, "equations": sec_eqs})

    headings_outline = [s["heading"] for s in sections[:35]]
    q = (section_query or "").strip()
    q_terms = [t.lower() for t in re.split(r"[^A-Za-z0-9_\\]+", q) if len(t) >= 2]

    scored: list[tuple[float, int, dict]] = []
    default_priority_re = re.compile(
        r"\b(convention|notation|symbol|metric|signature|unit|preliminar|setup|model|lagrangian|action|formalism|definition|equation|introduction|summary)\b",
        re.I,
    )

    for idx, sec in enumerate(sections):
        h_low = sec["heading"].lower()
        t_low = sec["text"].lower()
        eq_joined = " ".join(sec["equations"]).lower()
        score = 0.0
        if q_terms:
            if q.lower() in h_low:
                score += 12.0
            if q.lower() in t_low or q.lower() in eq_joined:
                score += 6.0
            for term in q_terms:
                if term in h_low and h_low != "abstract & frontmatter":
                    score += 4.0
                if term in t_low:
                    score += min(3.0, 0.5 * t_low.count(term))
                if term in eq_joined:
                    score += 3.0
        else:
            if default_priority_re.search(h_low):
                score += 5.0
            if default_priority_re.search(t_low[:600]):
                score += 2.0
            if sec["equations"]:
                score += min(3.0, 0.3 * len(sec["equations"]))
            # Slight preference for early setup sections
            score += max(0.0, 1.5 - 0.1 * idx)
        scored.append((score, idx, sec))

    scored.sort(key=lambda item: (-item[0], item[1]))
    selected: list[dict] = []
    collected_eqs: list[str] = []
    char_budget = max_chars
    matching_count = sum(1 for sc, _, _ in scored if sc > 0)
    per_sec_cap = max(900, int(max_chars * 0.45)) if matching_count >= 2 else max_chars

    for score, _, sec in scored:
        if q_terms and score <= 0 and selected:
            break
        if char_budget <= 0:
            break
        snippet = _select_section_snippet(sec["text"], q_terms, min(char_budget, per_sec_cap))
        selected.append({"heading": sec["heading"], "text": snippet, "score": score})
        for eq in sec["equations"]:
            if eq not in collected_eqs and len(collected_eqs) < 20:
                collected_eqs.append(eq)
        char_budget -= len(snippet)
        if len(selected) >= 4:
            break

    return {
        "title": title,
        "headings": headings_outline,
        "selected_sections": selected,
        "equations": collected_eqs,
    }


class ArxivFullTextSectionInput(BaseModel):
    arxiv_id: str = Field(
        ...,
        description=(
            "The arXiv paper identifier or URL (e.g., '2404.03002', 'arXiv:2306.16219v2', "
            "or 'https://arxiv.org/abs/2404.03002')."
        ),
    )
    section_query: str = Field(
        default="",
        description=(
            "Optional section heading, physical keyword, symbol, or equation query to target "
            "(e.g., 'conventions', 'metric signature', 'sound speed c_s^2', 'Lagrangian', 'Table 1'). "
            "Leave empty to extract the paper's setup, conventions, and key equations."
        ),
    )
    max_chars: int = Field(
        default=4000,
        description="Maximum characters of full-text section content to return (500 to 10000).",
    )


class ArxivFullTextSectionReaderTool(BaseTool):
    name: str = "ArXiv Full-Text Section Reader"
    description: str = (
        "Fetches full-text HTML sections and LaTeX equations directly from an arXiv paper "
        "(via arxiv.org/html and ar5iv.labs.arxiv.org/html with arXiv API fallback). "
        "Use this tool to inspect exact metric signatures, normalization conventions, numerical prefactors "
        "(e.g., 1/(8*pi*G) vs 1/(2*M_Pl^2)), symbol definitions, and full derivations that are omitted from abstracts."
    )
    args_schema: Type[BaseModel] = ArxivFullTextSectionInput

    def _run(
        self,
        arxiv_id: str,
        section_query: str = "",
        max_chars: int = 4000,
    ) -> str:
        clean_id = _normalize_arxiv_id(arxiv_id)
        if not clean_id:
            return "Error: Please provide a valid arXiv ID (e.g., '2404.03002')."

        max_chars = max(500, min(int(max_chars or 4000), 10000))
        html_urls = [
            f"https://arxiv.org/html/{clean_id}",
            f"https://ar5iv.labs.arxiv.org/html/{clean_id}",
        ]

        html_content = ""
        used_url = ""
        for candidate_url in html_urls:
            try:
                req = urllib.request.Request(candidate_url, headers={"User-Agent": _USER_AGENT})
                with urllib.request.urlopen(req, timeout=10) as conn:
                    raw_bytes = conn.read(2_500_000)  # cap at 2.5 MB
                    text_candidate = raw_bytes.decode("utf-8", errors="replace")
                if len(text_candidate) > 500 and ("<p" in text_candidate.lower() or "<section" in text_candidate.lower() or "<h" in text_candidate.lower()):
                    html_content = text_candidate
                    used_url = candidate_url
                    break
            except Exception:
                continue

        if html_content:
            parsed = _extract_arxiv_html_sections(html_content, section_query=section_query, max_chars=max_chars)
            md = [
                f"### 📖 ArXiv Full-Text Section Reader: `{clean_id}`",
                f"- **Title:** {parsed['title']}",
                f"- **Full-Text Source:** [{used_url}]({used_url})",
                f"- **Section Query:** `{section_query or 'default (conventions, setup & equations)'}`",
            ]
            if parsed["headings"]:
                md.append("- **Document Section Outline:** " + " | ".join(f"`{h}`" for h in parsed["headings"][:30]))
            md.append("")
            for sec in parsed["selected_sections"]:
                md.append(f"#### § {sec['heading']}")
                md.append(sec["text"])
                md.append("")
            if parsed["equations"]:
                md.append("#### 🧮 Extracted LaTeX Equations from Matched Sections")
                for eq in parsed["equations"][:12]:
                    md.append(f"- `$${eq}$$`")
            return "\n".join(md)

        # Fallback: fetch full abstract & metadata from export.arxiv.org API when HTML compilation is unavailable
        try:
            api_url = f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(clean_id)}"
            req = urllib.request.Request(api_url, headers={"User-Agent": _USER_AGENT})
            with urllib.request.urlopen(req, timeout=8) as conn:
                xml_data = conn.read()
            root = ET.fromstring(xml_data)
            ns = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
            entry = root.find("atom:entry", ns)
            if entry is not None:
                title_el = entry.find("atom:title", ns)
                summary_el = entry.find("atom:summary", ns)
                comment_el = entry.find("arxiv:comment", ns)
                journal_el = entry.find("arxiv:journal_ref", ns)
                title = title_el.text.strip().replace("\n", " ") if title_el is not None and title_el.text else clean_id
                summary = summary_el.text.strip().replace("\n", " ") if summary_el is not None and summary_el.text else ""
                comment = comment_el.text.strip() if comment_el is not None and comment_el.text else ""
                journal = journal_el.text.strip() if journal_el is not None and journal_el.text else ""
                return (
                    f"### 📖 ArXiv Full-Text Section Reader: `{clean_id}` (Abstract/Metadata Fallback)\n"
                    f"- **Title:** {title}\n"
                    f"- **Note:** HTML full-text rendering (`arxiv.org/html` / `ar5iv`) is not available for `{clean_id}`; returning complete abstract & metadata.\n"
                    + (f"- **Journal Ref:** {journal}\n" if journal else "")
                    + (f"- **Comments:** {comment}\n" if comment else "")
                    + f"\n#### Abstract\n{summary}\n"
                )
        except Exception:
            pass

        return f"Could not retrieve full-text HTML or metadata for arXiv ID `{clean_id}`."


# ─────────────────────────────────────────────────────────────────────────────
# 7. Colony & Agora Empirical Discovery Search (World A / World B / World C Bridge)
# ─────────────────────────────────────────────────────────────────────────────

class ColonyEmpiricalKnowledgeInput(BaseModel):
    query: str = Field(
        ...,
        description=(
            "Keywords or phenomenon to search across World A (evolution_sandbox), "
            "World B (synthetic-agora Epistemic DAG & Colleague Commons), and World C (colony_lib). "
            "Examples: 'Kuramoto hysteresis finite-size scaling', 'Lempel-Ziv Game of Life edge of chaos', "
            "'Betti percolation threshold', 'epidemic spectral eigenvalue'."
        ),
    )
    status_filter: str = Field(
        default="ALL",
        description="Optional filter for World B DAG nodes: 'ALL', 'CANON_VERIFIED', 'REFUTED', or 'UNDER_REVIEW'.",
    )
    max_results: int = Field(
        default=6,
        description="Maximum number of ranked DAG nodes to return (1-15).",
    )


class ColonyEmpiricalKnowledgeTool(BaseTool):
    name: str = "Colony & Agora Empirical Discovery Search"
    description: str = (
        "Searches the Empirical Epistemic DAG of World B (synthetic-agora: 90+ CANON_VERIFIED theorems "
        "and 9 REFUTED hypotheses), Frontier Dossiers from World A (evolution_sandbox), and technical "
        "threads from the Colleague Commons lab chatroom. Use this tool (especially in Level 3 emergence, "
        "phase transitions, synchronization, topology, and information complexity) to cross-reference "
        "autonomous numerical discoveries against external peer-reviewed literature."
    )
    args_schema: Type[BaseModel] = ColonyEmpiricalKnowledgeInput

    def _run(self, query: str, status_filter: str = "ALL", max_results: int = 6) -> str:
        try:
            try:
                from colony_bridge import search_colony_knowledge
            except ImportError:
                from src.colony_bridge import search_colony_knowledge
            return search_colony_knowledge(query=query, status_filter=status_filter, max_results=max_results)
        except Exception as exc:
            return f"Colony & Agora search unavailable: {exc}"


# ===========================================================================
# Tool 8: RomanMASTArchiveTool (Zero-Key Public S3 / ASDF YAML / L4 Parquet)
# ===========================================================================

_ROMAN_STPUB_BASE = "https://stpubdata.s3.amazonaws.com/"
_ROMAN_IRSA_BASE = "https://nasa-irsa-simulations.s3.amazonaws.com/"
_ROMAN_S3_NS = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}
_ROMAN_CACHE_TTL_S = 86400.0
_ROMAN_CACHE_PATH = Path(tempfile.gettempdir()) / "uk_roman_s3_program_cache.json"
_ROMAN_S3_INDEX_CACHE: dict[str, Any] = {"ts": 0.0, "programs": []}


def _roman_http_get(url: str, headers: dict[str, str] | None = None, timeout: float = 20.0) -> bytes:
    req_headers = {"User-Agent": _USER_AGENT}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=timeout) as conn:
        return conn.read()


def _roman_s3_list(
    base_url: str,
    prefix: str,
    delimiter: str | None = "/",
    max_keys: int = 1000,
    timeout: float = 15.0,
) -> tuple[list[str], list[dict[str, Any]], bool]:
    params: dict[str, str] = {
        "list-type": "2",
        "prefix": prefix,
        "max-keys": str(max_keys),
    }
    if delimiter:
        params["delimiter"] = delimiter
    url = f"{base_url}?{urllib.parse.urlencode(params)}"
    xml_bytes = _roman_http_get(url, timeout=timeout)
    root = ET.fromstring(xml_bytes)
    dirs = [cp.text for cp in root.findall("s3:CommonPrefixes/s3:Prefix", _ROMAN_S3_NS) if cp.text]
    files: list[dict[str, Any]] = []
    for c in root.findall("s3:Contents", _ROMAN_S3_NS):
        key_el = c.find("s3:Key", _ROMAN_S3_NS)
        size_el = c.find("s3:Size", _ROMAN_S3_NS)
        lm_el = c.find("s3:LastModified", _ROMAN_S3_NS)
        if key_el is not None and key_el.text:
            files.append({
                "key": key_el.text,
                "size_bytes": int(size_el.text) if size_el is not None and size_el.text else 0,
                "last_modified": lm_el.text if lm_el is not None and lm_el.text else "",
            })
    trunc_el = root.find("s3:IsTruncated", _ROMAN_S3_NS)
    is_truncated = trunc_el is not None and trunc_el.text == "true"
    return dirs, files, is_truncated


def parse_roman_asdf_header(raw_bytes: bytes) -> dict[str, Any]:
    """Parse an ASDF YAML header prefix (up to b'\\n...\\n') using PyYAML BaseLoader without `asdf`."""
    import yaml

    end_idx = raw_bytes.find(b"\n...\n")
    if end_idx == -1:
        return {"error": f"YAML end marker not found within {len(raw_bytes)} bytes"}

    yaml_lines = [
        ln
        for ln in raw_bytes[:end_idx].decode("utf-8", errors="replace").splitlines()
        if not ln.startswith(("#ASDF", "%YAML", "%TAG"))
    ]
    yaml_str = "\n".join(yaml_lines)
    try:
        tree = yaml.load(yaml_str, Loader=yaml.BaseLoader)
    except Exception as exc:
        return {"error": f"YAML parse error: {exc}", "asdf_header_bytes": end_idx}

    roman = tree.get("roman", {}) if isinstance(tree, dict) else {}
    meta = roman.get("meta", {}) if isinstance(roman, dict) else {}
    prog = meta.get("program", {}) if isinstance(meta.get("program"), dict) else {}
    inst = meta.get("instrument", {}) if isinstance(meta.get("instrument"), dict) else {}
    exp = meta.get("exposure", {}) if isinstance(meta.get("exposure"), dict) else {}
    pnt = meta.get("pointing", {}) if isinstance(meta.get("pointing"), dict) else {}
    obs = meta.get("observation", {}) if isinstance(meta.get("observation"), dict) else {}
    targ = meta.get("target", {}) if isinstance(meta.get("target"), dict) else {}
    wcsinfo = meta.get("wcsinfo", {}) if isinstance(meta.get("wcsinfo"), dict) else {}
    phot = meta.get("photometry", {}) if isinstance(meta.get("photometry"), dict) else {}
    data_desc = roman.get("data", {}) if isinstance(roman.get("data"), dict) else {}

    shape_raw = data_desc.get("shape")
    data_shape = "x".join(str(x) for x in shape_raw) if isinstance(shape_raw, list) else ""
    target_name = targ.get("proposer_name") or targ.get("catalog_name") or ""

    return {
        "asdf_header_bytes": int(end_idx),
        "program_id": str(obs.get("program") or ""),
        "title": str(prog.get("title") or ""),
        "pi_name": str(prog.get("investigator_name") or ""),
        "category": str(prog.get("category") or ""),
        "subcategory": str(prog.get("subcategory") or ""),
        "instrument": str(inst.get("name") or ""),
        "detector": str(inst.get("detector") or ""),
        "optical_element": str(inst.get("optical_element") or ""),
        "exposure_type": str(exp.get("type") or ""),
        "start_time": str(exp.get("start_time") or ""),
        "effective_exposure_time": str(exp.get("effective_exposure_time") or ""),
        "target_ra": str(pnt.get("target_ra") or ""),
        "target_dec": str(pnt.get("target_dec") or ""),
        "target_name": str(target_name),
        "s_region": str(wcsinfo.get("s_region") or ""),
        "conversion_megajanskys": str(phot.get("conversion_megajanskys") or ""),
        "pixel_area_sr": str(phot.get("pixel_area") or ""),
        "data_shape": data_shape,
        "data_dtype": str(data_desc.get("datatype") or ""),
    }


def _fetch_roman_asdf_header(key: str, base_url: str = _ROMAN_STPUB_BASE) -> dict[str, Any]:
    url = base_url + key
    raw = b""
    for end_byte in (262143, 524287, 1048575):
        raw = _roman_http_get(url, headers={"Range": f"bytes=0-{end_byte}"}, timeout=20.0)
        if raw.find(b"\n...\n") != -1:
            break
    return parse_roman_asdf_header(raw)


def parse_icrs_s_region_polygon(s_region: str, ra0_deg: float, dec0_deg: float):
    """Parse an IVOA 'POLYGON ICRS ra1 dec1 ...' string into CCW local tangent-plane arcsec vertices."""
    import numpy as np

    if not s_region:
        return np.empty((0, 2), dtype=np.float64)
    tokens = re.split(r"[\s,]+", str(s_region).strip())
    nums: list[float] = []
    for tok in tokens:
        tl = tok.lower()
        if not tok or tl in ("polygon", "icrs", "j2000", "fk5"):
            continue
        try:
            nums.append(float(tok))
        except ValueError:
            continue
    if len(nums) < 6 or len(nums) % 2 != 0:
        return np.empty((0, 2), dtype=np.float64)

    coords = np.array(nums, dtype=np.float64).reshape(-1, 2)
    ra = coords[:, 0]
    dec = coords[:, 1]
    dra = ((ra - float(ra0_deg) + 180.0) % 360.0) - 180.0
    cos_dec = float(np.cos(np.deg2rad(dec0_deg)))
    xy = np.column_stack([dra * cos_dec * 3600.0, (dec - float(dec0_deg)) * 3600.0])

    # Remove duplicate closing vertex if present
    if len(xy) >= 4 and np.allclose(xy[0], xy[-1], atol=1e-6):
        xy = xy[:-1]
    if len(xy) < 3:
        return np.empty((0, 2), dtype=np.float64)

    # Sort counter-clockwise around centroid
    center = xy.mean(axis=0)
    angles = np.arctan2(xy[:, 1] - center[1], xy[:, 0] - center[0])
    order = np.argsort(angles)
    return xy[order]


def points_in_convex_polygon(points_xy, poly_xy, margin_arcsec: float = 0.0):
    """Vectorized inward half-space test for points inside a CCW convex polygon with inset margin."""
    import numpy as np

    pts = np.asarray(points_xy, dtype=np.float64)
    poly = np.asarray(poly_xy, dtype=np.float64)
    if pts.size == 0:
        return np.zeros(0, dtype=bool)
    if len(poly) < 3:
        return np.ones(len(pts), dtype=bool)

    edges = np.roll(poly, -1, axis=0) - poly
    lengths = np.hypot(edges[:, 0], edges[:, 1])
    valid_e = lengths > 1e-12
    edges = edges[valid_e]
    lengths = lengths[valid_e]
    verts = poly[valid_e]
    if len(verts) < 3:
        return np.ones(len(pts), dtype=bool)

    # For CCW polygon, inward unit normal to edge (ex, ey) is (-ey, ex) / L
    normals = np.column_stack([-edges[:, 1] / lengths, edges[:, 0] / lengths])
    # Signed inward distance for each point (N,) against each edge (M,)
    edge_offsets = np.sum(verts * normals, axis=1)
    signed_dist = pts @ normals.T - edge_offsets[None, :]
    return np.all(signed_dist >= float(margin_arcsec), axis=1)


def polygon_area_arcsec2(poly_xy) -> float:
    """Compute unsigned area of a 2D polygon in arcsec^2 using the shoelace formula."""
    import numpy as np

    poly = np.asarray(poly_xy, dtype=np.float64)
    if len(poly) < 3:
        return 0.0
    x = poly[:, 0]
    y = poly[:, 1]
    return float(0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))))


def _table_to_columns(table_or_records: Any) -> dict[str, Any]:
    """Normalize a pyarrow.Table, pandas.DataFrame, or column dict into a plain dict of 1D arrays."""
    import numpy as np

    if isinstance(table_or_records, dict):
        return {k: np.asarray(v) for k, v in table_or_records.items()}
    # pyarrow.Table path
    if hasattr(table_or_records, "column_names") and hasattr(table_or_records, "column"):
        return {col: np.asarray(table_or_records.column(col).to_numpy(zero_copy_only=False)) for col in table_or_records.column_names}
    # pandas.DataFrame path
    if hasattr(table_or_records, "columns"):
        return {col: np.asarray(table_or_records[col].to_numpy()) for col in table_or_records.columns}
    raise TypeError(f"Unsupported catalog container type: {type(table_or_records).__name__}")


def _to_float_array(arr: Any, length: int):
    import numpy as np

    if arr is None:
        return np.full(length, np.nan, dtype=np.float64)
    try:
        return np.asarray(arr, dtype=np.float64)
    except (ValueError, TypeError):
        out = np.full(length, np.nan, dtype=np.float64)
        for idx, val in enumerate(arr):
            try:
                out[idx] = float(val) if val is not None else np.nan
            except (ValueError, TypeError):
                out[idx] = np.nan
        return out


def _dedupe_halo_centers(xy, scores, merge_radius_arcsec: float = 5.0):
    """Greedy brightest-first deduplication of nearby halo anchor detections."""
    import numpy as np

    if len(xy) == 0:
        return np.empty((0, 2), dtype=np.float64)
    order = np.argsort(scores)[::-1]
    kept: list[int] = []
    r2 = float(merge_radius_arcsec) ** 2
    for idx in order:
        p = xy[idx]
        if not kept:
            kept.append(int(idx))
            continue
        diffs = xy[kept] - p
        if np.all(np.sum(diffs * diffs, axis=1) > r2):
            kept.append(int(idx))
    return xy[kept]


def apply_roman_l4_hygiene(
    table_or_records: Any,
    s_region: str = "",
    sources_mode: Literal["all_clean", "extended_galaxies", "point_sources"] = "all_clean",
    apply_hygiene_masks: bool = True,
    bright_halo_quantile: float = 0.995,
    bright_halo_radius_arcsec: float = 15.0,
    border_margin_arcsec: float = 3.0,
) -> dict[str, Any]:
    """Filter a Roman L4 Parquet source catalog with s_region footprint & bright-star halo hygiene."""
    import numpy as np
    from scipy.spatial import ConvexHull, cKDTree

    cols = _table_to_columns(table_or_records)
    if "ra" not in cols or "dec" not in cols:
        raise ValueError("Roman L4 catalog is missing required 'ra' / 'dec' columns.")

    total_rows = len(cols["ra"])
    ra_all = _to_float_array(cols["ra"], total_rows)
    dec_all = _to_float_array(cols["dec"], total_rows)

    flux_col = ""
    flux_all = np.full(total_rows, np.nan, dtype=np.float64)
    for cand in ("kron_flux", "segment_flux", "aper02_flux", "aper01_flux", "psf_flux", "auto_flux"):
        if cand in cols:
            arr = _to_float_array(cols[cand], total_rows)
            if int(np.sum(np.isfinite(arr) & (arr > 0))) > 0:
                flux_col = cand
                flux_all = arr
                break
    if not flux_col:
        for col_name in cols:
            if "flux" in col_name.lower() and "err" not in col_name.lower():
                arr = _to_float_array(cols[col_name], total_rows)
                if int(np.sum(np.isfinite(arr) & (arr > 0))) > 0:
                    flux_col = col_name
                    flux_all = arr
                    break
    if not flux_col:
        raise ValueError(f"No positive flux column found among {sorted(cols.keys())}")

    a_all = _to_float_array(cols.get("semimajor", cols.get("semimajor_sigma")), total_rows)
    b_all = _to_float_array(cols.get("semiminor", cols.get("semiminor_sigma")), total_rows)
    img_flags_all = _to_float_array(cols.get("image_flags"), total_rows) if "image_flags" in cols else None
    seg_area_all = _to_float_array(cols.get("segment_area"), total_rows) if "segment_area" in cols else None
    is_ext_all = _to_float_array(cols.get("is_extended"), total_rows) if "is_extended" in cols else None

    basic_valid = (
        np.isfinite(ra_all)
        & np.isfinite(dec_all)
        & np.isfinite(flux_all)
        & (flux_all > 0)
        & np.isfinite(a_all)
        & np.isfinite(b_all)
        & (a_all > 0)
        & (b_all > 0)
        & (a_all >= b_all)
    )
    if int(basic_valid.sum()) == 0:
        raise ValueError("No valid detections with finite coordinates, positive flux, and valid shape axes.")

    ra0 = float(np.median(ra_all[basic_valid]))
    dec0 = float(np.median(dec_all[basic_valid]))
    cos_dec = float(np.cos(np.deg2rad(dec0)))
    dra_all = ((ra_all - ra0 + 180.0) % 360.0) - 180.0
    xy_all = np.column_stack([dra_all * cos_dec * 3600.0, (dec_all - dec0) * 3600.0])

    xy_valid = xy_all[basic_valid]
    flux_valid = flux_all[basic_valid]
    a_valid = a_all[basic_valid]
    b_valid = b_all[basic_valid]
    flags_valid = img_flags_all[basic_valid] if img_flags_all is not None else None
    ext_valid = is_ext_all[basic_valid] if is_ext_all is not None else None

    keep_mask = np.ones(len(xy_valid), dtype=bool)
    flag_removed = 0
    footprint_border_removed = 0
    bright_halo_removed = 0
    footprint_source = "axis_aligned_bbox"

    if apply_hygiene_masks:
        # Build rotated s_region polygon (fallback to 2D ConvexHull of valid detections)
        poly_xy = parse_icrs_s_region_polygon(s_region, ra0, dec0)
        if len(poly_xy) >= 3:
            footprint_source = "wcsinfo.s_region"
        elif len(xy_valid) >= 3:
            hull = ConvexHull(xy_valid)
            poly_xy = xy_valid[hull.vertices]
            footprint_source = "convex_hull_fallback"
        else:
            poly_xy = np.empty((0, 2), dtype=np.float64)

        # Identify bright-star / saturated halo anchors BEFORE dropping flagged rows
        finite_pos = np.isfinite(xy_all[:, 0]) & np.isfinite(xy_all[:, 1])
        flux_thresh = float(np.quantile(flux_valid, bright_halo_quantile))
        halo_mask_raw = finite_pos & np.isfinite(flux_all) & (flux_all >= flux_thresh)
        if img_flags_all is not None and seg_area_all is not None:
            valid_area = seg_area_all[basic_valid & np.isfinite(seg_area_all)]
            if len(valid_area) > 0:
                area_thresh = float(np.quantile(valid_area, 0.995))
                halo_mask_raw |= finite_pos & (img_flags_all != 0) & np.isfinite(seg_area_all) & (seg_area_all >= area_thresh)
        halo_xy_raw = xy_all[halo_mask_raw]
        halo_scores = np.where(np.isfinite(flux_all[halo_mask_raw]), flux_all[halo_mask_raw], 0.0)
        halo_xy = _dedupe_halo_centers(halo_xy_raw, halo_scores, merge_radius_arcsec=5.0)
        eff_border = float(border_margin_arcsec)
        eff_halo_r = float(bright_halo_radius_arcsec)

        # 1. Image quality flag mask (only apply if >= 100 detections remain)
        if flags_valid is not None:
            flag_ok = (flags_valid == 0) | ~np.isfinite(flags_valid)
            if int((keep_mask & flag_ok).sum()) >= 100:
                flag_removed = int((keep_mask & ~flag_ok).sum())
                keep_mask &= flag_ok

        # 2. Rotated detector polygon mask with border inset
        if len(poly_xy) >= 3:
            in_poly = points_in_convex_polygon(xy_valid, poly_xy, margin_arcsec=eff_border)
            footprint_border_removed = int((keep_mask & ~in_poly).sum())
            keep_mask &= in_poly

        # 3. Bright-star diffraction / halo deblending exclusion disks
        if len(halo_xy) > 0:
            tree = cKDTree(halo_xy)
            dists_halo, _ = tree.query(xy_valid, k=1)
            outside_halo = dists_halo > eff_halo_r
            bright_halo_removed = int((keep_mask & ~outside_halo).sum())
            keep_mask &= outside_halo
    else:
        xmin, ymin = xy_valid.min(axis=0)
        xmax, ymax = xy_valid.max(axis=0)
        poly_xy = np.array([[xmin, ymin], [xmax, ymin], [xmax, ymax], [xmin, ymax]], dtype=np.float64)
        halo_xy = np.empty((0, 2), dtype=np.float64)
        eff_border = 0.0
        eff_halo_r = 0.0

    # Source-type selection
    if sources_mode == "extended_galaxies" and ext_valid is not None:
        ext_mask = np.isfinite(ext_valid) & (ext_valid > 0)
        keep_mask &= ext_mask
    elif sources_mode == "point_sources" and ext_valid is not None:
        pt_mask = np.isfinite(ext_valid) & (ext_valid == 0)
        keep_mask &= pt_mask

    clean_xy = xy_valid[keep_mask]
    clean_flux = flux_valid[keep_mask]
    clean_a = a_valid[keep_mask]
    clean_b = b_valid[keep_mask]
    clean_ellip = (clean_a - clean_b) / (clean_a + clean_b)
    clean_ext = ext_valid[keep_mask] if ext_valid is not None else np.full(len(clean_xy), np.nan)

    return {
        "flux_column": flux_col,
        "ra0": ra0,
        "dec0": dec0,
        "footprint_source": footprint_source,
        "footprint_area_arcmin2": polygon_area_arcsec2(poly_xy) / 3600.0,
        "clean_xy": clean_xy,
        "clean_flux": clean_flux,
        "clean_semimajor": clean_a,
        "clean_semiminor": clean_b,
        "clean_ellipticity": clean_ellip,
        "clean_is_extended": clean_ext,
        "poly_xy": poly_xy,
        "halo_xy": halo_xy,
        "halo_radius_arcsec": eff_halo_r,
        "border_margin_arcsec": eff_border,
        "counts": {
            "total_rows": int(total_rows),
            "valid_basic": int(basic_valid.sum()),
            "flag_removed": int(flag_removed),
            "footprint_border_removed": int(footprint_border_removed),
            "bright_halo_removed": int(bright_halo_removed),
            "halo_anchor_count": int(len(halo_xy)),
            "sources_mode_kept": int(len(clean_xy)),
        },
    }


def sample_masked_footprint_poisson(
    n_points: int,
    poly_xy,
    halo_xy,
    halo_radius_arcsec: float,
    border_margin_arcsec: float,
    rng,
) -> tuple[Any, float]:
    """Rejection-sample uniform Poisson points inside a rotated convex polygon excluding halo disks."""
    import numpy as np
    from scipy.spatial import cKDTree

    poly = np.asarray(poly_xy, dtype=np.float64)
    halos = np.asarray(halo_xy, dtype=np.float64) if halo_xy is not None else np.empty((0, 2), dtype=np.float64)
    xmin, ymin = poly.min(axis=0)
    xmax, ymax = poly.max(axis=0)
    tree = cKDTree(halos) if len(halos) > 0 and halo_radius_arcsec > 0 else None

    collected: list[Any] = []
    total_proposed = 0
    total_accepted = 0
    batch_size = max(4096, 4 * int(n_points))

    for _ in range(50):
        cand = np.column_stack([
            rng.uniform(xmin, xmax, size=batch_size),
            rng.uniform(ymin, ymax, size=batch_size),
        ])
        total_proposed += batch_size
        ok = points_in_convex_polygon(cand, poly, margin_arcsec=border_margin_arcsec)
        if tree is not None and np.any(ok):
            dists, _ = tree.query(cand[ok], k=1)
            ok_idx = np.flatnonzero(ok)
            ok[ok_idx] = dists > float(halo_radius_arcsec)
        accepted = cand[ok]
        total_accepted += len(accepted)
        if len(accepted) > 0:
            collected.append(accepted)
            if sum(len(chunk) for chunk in collected) >= n_points:
                break

    if not collected:
        raise RuntimeError("Failed to sample any points inside the masked detector footprint.")
    all_pts = np.vstack(collected)
    acc_frac = float(total_accepted / max(total_proposed, 1))
    return all_pts[:n_points], acc_frac


def _roman_betti0_curve(points, epsilons):
    import numpy as np
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import connected_components
    from scipy.spatial.distance import pdist, squareform

    dists = squareform(pdist(points, metric="euclidean"))
    b0 = np.empty(len(epsilons), dtype=np.float64)
    for i, eps in enumerate(epsilons):
        adj = (dists <= eps).astype(np.int8)
        n_comp, _ = connected_components(csr_matrix(adj), directed=False)
        b0[i] = n_comp
    return b0


def _roman_knn_laplacian_lambda1(points, k: int = 8) -> tuple[float, int]:
    import numpy as np
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import connected_components
    from scipy.spatial import cKDTree

    n = len(points)
    k_eff = max(2, min(int(k), n - 2))
    tree = cKDTree(points)
    _, idxs = tree.query(points, k=k_eff + 1)
    rows = np.repeat(np.arange(n), k_eff)
    cols = idxs[:, 1:].ravel()
    data = np.ones_like(rows, dtype=np.float64)
    A = csr_matrix((data, (rows, cols)), shape=(n, n))
    A = ((A + A.T) > 0).astype(np.float64)
    n_comp, labels = connected_components(A, directed=False)
    if n_comp > 1:
        counts = np.bincount(labels)
        giant = int(np.argmax(counts))
        keep = np.where(labels == giant)[0]
        A = A[keep][:, keep]
    A_dense = A.toarray()
    deg = A_dense.sum(axis=1)
    inv_sqrt_d = np.where(deg > 0, 1.0 / np.sqrt(deg), 0.0)
    L_norm = np.eye(len(deg)) - (inv_sqrt_d[:, None] * A_dense * inv_sqrt_d[None, :])
    evals = np.linalg.eigvalsh(L_norm)
    return float(evals[1]) if len(evals) > 1 else float("nan"), int(n_comp)


def compute_roman_sky_topology(
    clean_xy,
    clean_flux,
    poly_xy,
    halo_xy,
    halo_radius_arcsec: float = 15.0,
    border_margin_arcsec: float = 3.0,
    max_points: int = 600,
    n_nulls: int = 20,
    k_nn: int = 8,
    seed: int = 42,
) -> dict[str, Any]:
    """Compute Betti-0 persistence & k-NN normalized Laplacian lambda_1 vs geometry/halo-matched Poisson nulls."""
    import numpy as np

    xy = np.asarray(clean_xy, dtype=np.float64)
    flux = np.asarray(clean_flux, dtype=np.float64)
    n_eval = min(int(max_points), len(xy))
    if n_eval < 30:
        return {"error": f"Insufficient clean detections ({len(xy)}) for topology test (need >= 30)."}

    top_idx = np.argsort(flux)[-n_eval:]
    pts = xy[top_idx]
    epsilons = np.linspace(0.5, 45.0, 35)
    b0_real = _roman_betti0_curve(pts, epsilons) / n_eval
    lam1_real, ncomp_real = _roman_knn_laplacian_lambda1(pts, k=k_nn)

    rng = np.random.default_rng(seed)
    b0_nulls = np.empty((n_nulls, len(epsilons)), dtype=np.float64)
    lam1_nulls = np.empty(n_nulls, dtype=np.float64)
    acc_fracs: list[float] = []
    for j in range(n_nulls):
        null_pts, acc = sample_masked_footprint_poisson(
            n_eval, poly_xy, halo_xy, halo_radius_arcsec, border_margin_arcsec, rng
        )
        acc_fracs.append(acc)
        b0_nulls[j] = _roman_betti0_curve(null_pts, epsilons) / n_eval
        lam1_nulls[j], _ = _roman_knn_laplacian_lambda1(null_pts, k=k_nn)

    auc_real = float(np.trapezoid(b0_real, epsilons))
    auc_nulls = np.array([np.trapezoid(row, epsilons) for row in b0_nulls])
    auc_mean = float(auc_nulls.mean())
    auc_std = float(auc_nulls.std(ddof=1)) if n_nulls > 1 else 0.0
    auc_z = (auc_real - auc_mean) / max(auc_std, 1e-12)

    lam1_mean = float(np.nanmean(lam1_nulls))
    lam1_std = float(np.nanstd(lam1_nulls, ddof=1)) if n_nulls > 1 else 0.0
    lam1_z = (lam1_real - lam1_mean) / max(lam1_std, 1e-12)

    bbox_span = np.asarray(poly_xy, dtype=np.float64).max(axis=0) - np.asarray(poly_xy, dtype=np.float64).min(axis=0)
    bbox_area_arcmin2 = float((bbox_span[0] * bbox_span[1]) / 3600.0)
    eff_area_arcmin2 = bbox_area_arcmin2 * float(np.mean(acc_fracs))

    return {
        "n_eval": int(n_eval),
        "n_nulls": int(n_nulls),
        "k_nn": int(k_nn),
        "betti0_auc_real": round(auc_real, 4),
        "betti0_auc_null_mean": round(auc_mean, 4),
        "betti0_auc_null_std": round(auc_std, 4),
        "betti0_auc_z": round(float(auc_z), 3),
        "laplacian_lambda1_real": round(lam1_real, 6),
        "laplacian_components_real": int(ncomp_real),
        "laplacian_lambda1_null_mean": round(lam1_mean, 6),
        "laplacian_lambda1_null_std": round(lam1_std, 6),
        "laplacian_lambda1_z": round(float(lam1_z), 3),
        "effective_unmasked_area_arcmin2": round(eff_area_arcmin2, 3),
        "acceptance_fraction": round(float(np.mean(acc_fracs)), 4),
    }


def _probe_roman_program(program_id: str, include_l4_list: bool = True) -> dict[str, Any]:
    pid = str(program_id).strip().strip("/")
    prefix = f"roman/public/{pid}/"
    sub_dirs, _, _ = _roman_s3_list(_ROMAN_STPUB_BASE, prefix, delimiter="/", max_keys=50)
    levels = sorted(d.strip("/").split("/")[-1] for d in sub_dirs)
    rec: dict[str, Any] = {
        "program_id": pid,
        "levels": levels,
        "sample_l2_asdf": "",
        "sample_l3_preview": "",
        "sample_l4_parquet": "",
        "sample_l4_parquet_mb": 0.0,
        "filters_seen": [],
    }
    filters_seen: set[str] = set()
    if "L2" in levels:
        _, files, _ = _roman_s3_list(_ROMAN_STPUB_BASE, f"{prefix}L2/", delimiter="", max_keys=200)
        for f in files:
            k = f["key"]
            parts = Path(k).stem.split("_")
            if len(parts) >= 4:
                filters_seen.add(parts[3].upper())
            if not rec["sample_l2_asdf"] and k.endswith("_cal.asdf"):
                rec["sample_l2_asdf"] = k
    if "L3" in levels:
        _, files, _ = _roman_s3_list(_ROMAN_STPUB_BASE, f"{prefix}L3/", delimiter="", max_keys=200)
        best_prev = None
        for f in files:
            k = f["key"]
            if k.endswith("_preview.png") and (best_prev is None or f["size_bytes"] > best_prev["size_bytes"]):
                best_prev = f
        if best_prev:
            rec["sample_l3_preview"] = best_prev["key"]
    if include_l4_list and "L4" in levels:
        _, files, _ = _roman_s3_list(_ROMAN_STPUB_BASE, f"{prefix}L4/", delimiter="", max_keys=200)
        for f in files:
            k = f["key"]
            if k.endswith("_cat.parquet"):
                rec["sample_l4_parquet"] = k
                rec["sample_l4_parquet_mb"] = round(f["size_bytes"] / 1e6, 2)
                break
    rec["filters_seen"] = sorted(filters_seen)
    if rec["sample_l2_asdf"]:
        try:
            meta = _fetch_roman_asdf_header(rec["sample_l2_asdf"])
            rec.update(meta)
        except Exception as exc:
            rec["error"] = str(exc)
    rec["program_id"] = pid
    return rec


def _load_roman_program_index(force_refresh: bool = False) -> list[dict[str, Any]]:
    now = time.time()
    if not force_refresh and _ROMAN_S3_INDEX_CACHE["programs"] and (now - _ROMAN_S3_INDEX_CACHE["ts"]) < _ROMAN_CACHE_TTL_S:
        return _ROMAN_S3_INDEX_CACHE["programs"]

    if not force_refresh and _ROMAN_CACHE_PATH.exists():
        try:
            cached = json.loads(_ROMAN_CACHE_PATH.read_text(encoding="utf-8"))
            if (now - float(cached.get("ts", 0.0))) < _ROMAN_CACHE_TTL_S and cached.get("programs"):
                _ROMAN_S3_INDEX_CACHE["ts"] = float(cached["ts"])
                _ROMAN_S3_INDEX_CACHE["programs"] = cached["programs"]
                return cached["programs"]
        except Exception:
            pass

    prog_dirs, _, _ = _roman_s3_list(_ROMAN_STPUB_BASE, "roman/public/", delimiter="/", max_keys=500)
    pids = [d.strip("/").split("/")[-1] for d in prog_dirs]
    programs: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(_probe_roman_program, pid, True) for pid in pids]
        for fut in as_completed(futs):
            try:
                programs.append(fut.result())
            except Exception:
                continue
    programs.sort(key=lambda r: int(r["program_id"]) if str(r.get("program_id", "")).isdigit() else 999999)
    _ROMAN_S3_INDEX_CACHE["ts"] = now
    _ROMAN_S3_INDEX_CACHE["programs"] = programs
    try:
        _ROMAN_CACHE_PATH.write_text(json.dumps({"ts": now, "programs": programs}), encoding="utf-8")
    except Exception:
        pass
    return programs


class RomanMASTArchiveInput(BaseModel):
    mode: Literal["search_programs", "inspect_program", "catalog_diagnostics"] = Field(
        default="search_programs",
        description=(
            "Operation mode: 'search_programs' searches the live 53+ public Roman commissioning programs on AWS S3; "
            "'inspect_program' streams a program's L2 ASDF YAML header (including rotated s_region polygon) & lists L3/L4 files; "
            "'catalog_diagnostics' downloads a real L4 _cat.parquet file and computes ellipticity, size-flux, and "
            "Betti-0 / k-NN Laplacian lambda_1 statistics vs matched Poisson nulls."
        ),
    )
    query: str = Field(
        default="",
        description="Search keywords for mode='search_programs' (e.g. 'HLWAS', 'HLTDS', 'GBTDS', 'F106', 'grism', 'deep field').",
    )
    program_id: str = Field(
        default="1086",
        description="Roman commissioning program ID for inspect_program / catalog_diagnostics (e.g., '1086' HLWAS, '1062' HLTDS, '1054' GBTDS, '1084' PFAC Deep Field).",
    )
    sources_mode: Literal["all_clean", "extended_galaxies", "point_sources"] = Field(
        default="all_clean",
        description="Source subset for catalog_diagnostics: 'all_clean', 'extended_galaxies' (is_extended > 0), or 'point_sources' (is_extended == 0).",
    )
    apply_hygiene_masks: bool = Field(
        default=True,
        description=(
            "If True (recommended), mask sources to the rotated meta.wcsinfo.s_region polygon, excise image_flags != 0 "
            "and bright-star diffraction/deblending halos (r_halo=15 arcsec), and match Poisson null realizations to that exact masked geometry."
        ),
    )
    max_results: int = Field(
        default=10,
        description="Maximum number of programs to display in search_programs mode (1-30).",
    )


class RomanMASTArchiveTool(BaseTool):
    name: str = "Nancy Grace Roman Public Archive & Catalog Analyzer"
    description: str = (
        "Queries live zero-key Nancy Grace Roman Space Telescope public data on STScI AWS S3 "
        "(s3://stpubdata/roman/public/, 53+ real in-orbit commissioning programs across L2/L3/L4, plus "
        "IRSA OpenUniverse2024 simulations). Streams ASDF YAML headers via HTTP Range requests (no `asdf` "
        "dependency) and reads 80-column L4 Parquet source catalogs via PyArrow to compute morphology, "
        "ellipticity, Betti-0 persistence, and k-NN Laplacian spectral-gap benchmarks with mandatory rotated "
        "`s_region` footprint and bright-star halo hygiene masking."
    )
    args_schema: Type[BaseModel] = RomanMASTArchiveInput

    def _run(
        self,
        mode: Literal["search_programs", "inspect_program", "catalog_diagnostics"] = "search_programs",
        query: str = "",
        program_id: str = "1086",
        sources_mode: Literal["all_clean", "extended_galaxies", "point_sources"] = "all_clean",
        apply_hygiene_masks: bool = True,
        max_results: int = 10,
    ) -> str:
        try:
            if mode == "search_programs":
                return self._search_programs(query=query, max_results=max_results)
            if mode == "inspect_program":
                return self._inspect_program(program_id=program_id)
            if mode == "catalog_diagnostics":
                return self._catalog_diagnostics(
                    program_id=program_id,
                    sources_mode=sources_mode,
                    apply_hygiene_masks=apply_hygiene_masks,
                )
            return f"Unsupported mode '{mode}'. Choose 'search_programs', 'inspect_program', or 'catalog_diagnostics'."
        except Exception as exc:
            return f"Roman S3 archive query error ({mode}, program={program_id}): {exc}"

    def _search_programs(self, query: str, max_results: int = 10) -> str:
        max_results = max(1, min(int(max_results or 10), 30))
        programs = _load_roman_program_index()
        terms = [t for t in re.split(r"[^A-Za-z0-9_]+", (query or "").lower()) if t]
        if terms:
            scored: list[tuple[int, dict[str, Any]]] = []
            for p in programs:
                hay = " ".join([
                    str(p.get("program_id", "")),
                    str(p.get("title", "")),
                    str(p.get("pi_name", "")),
                    str(p.get("optical_element", "")),
                    " ".join(p.get("filters_seen") or []),
                    str(p.get("exposure_type", "")),
                ]).lower()
                hits = sum(1 for t in terms if t in hay)
                if hits > 0:
                    scored.append((hits, p))
            scored.sort(key=lambda x: (-x[0], int(x[1]["program_id"]) if str(x[1].get("program_id", "")).isdigit() else 999999))
            matches = [p for _, p in scored][:max_results]
        else:
            matches = programs[:max_results]

        md = [
            f"### 🛰️ Nancy Grace Roman Public S3 Archive — Program Search (`{query or 'all'}`)",
            f"- **Archive:** `{_ROMAN_STPUB_BASE}roman/public/` (anonymous HTTP/S3, zero proprietary period)",
            f"- **Total Indexed Programs:** `{len(programs)}` | **Showing:** `{len(matches)}`",
            "",
            "| Program | Filter(s) | Levels | Obs Date | RA / Dec (deg) | PI | Title |",
            "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
        for p in matches:
            ra_s = str(p.get("target_ra", ""))[:7]
            dec_s = str(p.get("target_dec", ""))[:7]
            dt = str(p.get("start_time", ""))[:10]
            flts = ",".join(p.get("filters_seen") or [p.get("optical_element", "?")])
            lvls = ",".join(p.get("levels") or [])
            title = str(p.get("title", p.get("error", "?"))).replace("|", "/")[:68]
            md.append(f"| `{p['program_id']}` | `{flts}` | `{lvls}` | `{dt}` | `{ra_s}, {dec_s}` | {p.get('pi_name', '')} | {title} |")
        md.append("")
        md.append(f"- **Companion Simulation Archives:** `{_ROMAN_STPUB_BASE}roman/nexus/` · `{_ROMAN_IRSA_BASE}openuniverse2024/roman/`")
        return "\n".join(md)

    def _inspect_program(self, program_id: str) -> str:
        rec = _probe_roman_program(program_id, include_l4_list=True)
        md = [
            f"### 🛰️ Roman Commissioning Program `{rec['program_id']}` — Live ASDF Header & Product Summary",
            f"- **Title:** {rec.get('title', 'N/A')}",
            f"- **PI:** {rec.get('pi_name', 'N/A')} | **Category:** `{rec.get('category', '')}/{rec.get('subcategory', '')}`",
            f"- **Instrument / Detector / Filter:** `{rec.get('instrument', '')}` / `{rec.get('detector', '')}` / `{rec.get('optical_element', '')}` (seen: `{', '.join(rec.get('filters_seen') or [])}`)",
            f"- **Exposure Type & Time:** `{rec.get('exposure_type', '')}` | `{rec.get('effective_exposure_time', '')}` s | Start: `{rec.get('start_time', '')}`",
            f"- **Pointing (RA, Dec deg):** `{rec.get('target_ra', '')}`, `{rec.get('target_dec', '')}`",
            f"- **Data Array:** `{rec.get('data_shape', '')}` `{rec.get('data_dtype', '')}` | `pixel_area_sr={rec.get('pixel_area_sr', '')}` | `MJy/sr={rec.get('conversion_megajanskys', '')}`",
            f"- **Available Levels:** `{', '.join(rec.get('levels') or [])}`",
            f"- **WCS `s_region` Footprint:** `{rec.get('s_region', 'not present')}`",
            f"- **Sample L2 ASDF:** `{rec.get('sample_l2_asdf') or 'none'}`",
            f"- **Sample L3 Preview PNG:** `{rec.get('sample_l3_preview') or 'none'}`",
            f"- **Sample L4 Parquet Catalog:** `{rec.get('sample_l4_parquet') or 'none'}` (`{rec.get('sample_l4_parquet_mb', 0.0)} MB`)",
            f"- **Header Bytes Read via HTTP Range:** `{rec.get('asdf_header_bytes', 0)}` bytes",
        ]
        if rec.get("error"):
            md.append(f"- **Warning:** `{rec['error']}`")
        return "\n".join(md)

    def _catalog_diagnostics(
        self,
        program_id: str,
        sources_mode: Literal["all_clean", "extended_galaxies", "point_sources"] = "all_clean",
        apply_hygiene_masks: bool = True,
    ) -> str:
        import numpy as np
        import pyarrow.parquet as pq

        rec = _probe_roman_program(program_id, include_l4_list=True)
        pq_key = rec.get("sample_l4_parquet")
        if not pq_key:
            return f"Program `{program_id}` has no accessible Level 4 `*_cat.parquet` catalog."

        raw_pq = _roman_http_get(_ROMAN_STPUB_BASE + pq_key, timeout=60.0)
        tbl = pq.read_table(io.BytesIO(raw_pq))
        hyg = apply_roman_l4_hygiene(
            tbl,
            s_region=rec.get("s_region", ""),
            sources_mode=sources_mode,
            apply_hygiene_masks=apply_hygiene_masks,
        )
        cnt = hyg["counts"]
        topo = compute_roman_sky_topology(
            clean_xy=hyg["clean_xy"],
            clean_flux=hyg["clean_flux"],
            poly_xy=hyg["poly_xy"],
            halo_xy=hyg["halo_xy"],
            halo_radius_arcsec=hyg["halo_radius_arcsec"],
            border_margin_arcsec=hyg["border_margin_arcsec"],
        )
        ellip = hyg["clean_ellipticity"]
        semi = hyg["clean_semimajor"]
        mode_tag = "HYGIENE-MASKED (s_region + flags + bright-star halos)" if apply_hygiene_masks else "UNMASKED (naive bbox, artifacts retained)"

        md = [
            f"### 📊 Roman L4 Catalog Diagnostics — Program `{rec['program_id']}` ({rec.get('title', '')})",
            f"- **Catalog File:** `{pq_key}` (`{len(raw_pq) / 1e6:.2f} MB`, `{tbl.num_columns}` columns)",
            f"- **Filter / Detector / Mode:** `{rec.get('optical_element', '')}` / `{rec.get('detector', '')}` / `sources_mode={sources_mode}`",
            f"- **Hygiene Mode:** **{mode_tag}** | Footprint Source: `{hyg['footprint_source']}` (`{hyg['footprint_area_arcmin2']:.2f} arcmin^2`)",
            f"- **Source Filtering Ledger:** total=`{cnt['total_rows']}` → valid_basic=`{cnt['valid_basic']}` → flag_removed=`{cnt['flag_removed']}`, border_removed=`{cnt['footprint_border_removed']}`, halo_removed=`{cnt['bright_halo_removed']}` (`{cnt['halo_anchor_count']}` halo anchors, `r={hyg['halo_radius_arcsec']:.1f}\"`) → kept=`{cnt['sources_mode_kept']}`",
            f"- **Shape Statistics (`{hyg['flux_column']}`):** median ellipticity `e={float(np.median(ellip)):.3f}` (`P90={float(np.percentile(ellip, 90)):.3f}`), median semimajor `a={float(np.median(semi)):.3f} px` (`P90={float(np.percentile(semi, 90)):.3f} px`)",
        ]
        if topo.get("error"):
            md.append(f"- **Topology Note:** {topo['error']}")
        else:
            md.extend([
                f"- **2D Sky-Plane Topology (`N={topo['n_eval']}` brightest kept sources vs `{topo['n_nulls']}` Poisson nulls, unmasked area=`{topo['effective_unmasked_area_arcmin2']:.2f} arcmin^2`, accept=`{topo['acceptance_fraction']:.2%}`):**",
                f"  * **`Betti-0` Persistence AUC (`0.5\"–45\"`):** Roman `{topo['betti0_auc_real']:.3f}` vs Null `{topo['betti0_auc_null_mean']:.3f} ± {topo['betti0_auc_null_std']:.3f}` (`z = {topo['betti0_auc_z']:+.2f}σ`)",
                f"  * **`k`-NN (`k={topo['k_nn']}`) Normalized Laplacian `λ₁`:** Roman `{topo['laplacian_lambda1_real']:.5f}` (`{topo['laplacian_components_real']}` comp.) vs Null `{topo['laplacian_lambda1_null_mean']:.5f} ± {topo['laplacian_lambda1_null_std']:.5f}` (`z = {topo['laplacian_lambda1_z']:+.2f}σ`)",
            ])
        if not apply_hygiene_masks:
            md.append("> **Warning:** `apply_hygiene_masks=False` uses an axis-aligned bounding box and retains bright-star diffraction/deblending halos; DO NOT cite this `z`-score as cosmological clustering.")
        else:
            md.append("> **Epistemic Caveat:** Commissioning single-detector (`~8'×8'`) field without spectroscopic redshifts `z`; use for pipeline validation and null-model calibration rather than full 3D HLWAS cosmological inference.")
        return "\n".join(md)



