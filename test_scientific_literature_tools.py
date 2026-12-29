"""
test_scientific_literature_tools.py
===================================
Comprehensive unit tests for open scientific literature tools:
  - ArxivSearchTool
  - OpenAlexSearchTool
  - EuropePmcSearchTool
  - CitationAuditTool
  - Agent search tool provisioning in UniverseAgents
"""

import unittest
from unittest.mock import patch, MagicMock

from src.tools.scientific_literature_tools import (
    ArxivSearchTool,
    OpenAlexSearchTool,
    EuropePmcSearchTool,
    CitationAuditTool,
    ObservationalCosmologyTool,
    ArxivFullTextSectionReaderTool,
    RomanMASTArchiveTool,
    _OBSERVATIONAL_TENSIONS_DB,
    _extract_arxiv_html_sections,
    _normalize_arxiv_id,
    apply_roman_l4_hygiene,
    compute_roman_sky_topology,
    parse_icrs_s_region_polygon,
    parse_roman_asdf_header,
    points_in_convex_polygon,
    reconstruct_abstract,
    sample_masked_footprint_poisson,
)
from src.agents.universe_agents import _build_search_tools, UniverseAgents


class TestScientificLiteratureTools(unittest.TestCase):

    def test_reconstruct_abstract(self):
        """Tests that inverted index dictionaries reconstruct into ordered text."""
        inverted_index = {
            "We": [0],
            "measure": [1],
            "the": [2, 6],
            "neutrino": [3],
            "mass": [4],
            "in": [5],
            "laboratory.": [7]
        }
        reconstructed = reconstruct_abstract(inverted_index)
        self.assertEqual(reconstructed, "We measure the neutrino mass in the laboratory.")

        # Test empty or None
        self.assertEqual(reconstruct_abstract(None), "")
        self.assertEqual(reconstruct_abstract({}), "")

    def test_tool_definitions(self):
        """Tests tool metadata and schemas."""
        arxiv = ArxivSearchTool()
        self.assertEqual(arxiv.name, "ArXiv Preprint Search")

        openalex = OpenAlexSearchTool()
        self.assertEqual(openalex.name, "OpenAlex Scholarly Graph Search")

        pmc = EuropePmcSearchTool()
        self.assertEqual(pmc.name, "Europe PMC Literature Search")

        audit = CitationAuditTool()
        self.assertEqual(audit.name, "Pre-Flight Citation Verifier")

    def test_citation_audit_clean_report(self):
        """Tests that a clean report with valid DOIs passes the citation audit."""
        report = """# Neutrino Oscillations and Decay

## 1. Overview
Neutrino decay is bounded by cosmological observations.

## Sources
- Esteban, I., et al. (2020). NuFIT 5.0. JHEP. 10.1007/JHEP09(2020)178
- Aghanim, N., et al. (2020). Planck 2018. A&A. 10.1051/0004-6361/201833910
- Workman, R. L., et al. (2022). Review of Particle Physics. 10.1093/ptep/ptac097
"""
        audit_tool = CitationAuditTool()
        result = audit_tool._run(report)

        self.assertIn("CITATION AUDIT PASSED", result)
        self.assertIn("Verified Authentic DOIs", result)
        self.assertNotIn("FUTURE_DATED_HALLUCINATION", result)
        self.assertNotIn("PLACEHOLDER_CITATION", result)

    def test_citation_audit_flags_issues(self):
        """Tests that future-dated years and placeholders are flagged with recommendations."""
        bad_report = """# Speculative Quantum Cosmology

## Sources
- Source 1
- Academic Journals
- Li, X. (2025). Non-standard gravity. Future Physics.
- 10.9999/nonexistent_fake_doi_12345
"""
        audit_tool = CitationAuditTool()
        result = audit_tool._run(bad_report)

        self.assertIn("CITATION AUDIT ACTION REQUIRED", result)
        self.assertIn("PLACEHOLDER_CITATION", result)
        self.assertIn("FUTURE_DATED_HALLUCINATION", result)
        self.assertIn("Recommended Verified Peer-Reviewed Replacements", result)

    def test_openalex_live_search(self):
        """Live integration test: OpenAlex search returns verified peer-reviewed records."""
        tool = OpenAlexSearchTool()
        output = tool._run("neutrino oscillations", max_results=2)

        self.assertIn("OpenAlex Scholarly Results", output)
        self.assertIn("Year:", output)
        self.assertIn("Citations:", output)

    def test_openalex_cited_by_mode(self):
        """Live integration test: OpenAlex cited_by mode traverses citation graph."""
        tool = OpenAlexSearchTool()
        # Seminal paper DOI: 10.1103/physrevd.25.774
        output = tool._run("10.1103/physrevd.25.774", mode="cited_by", max_results=2)

        self.assertIn("OpenAlex Scholarly Results", output)
        self.assertIn("Mode: `cited_by`", output)

    def test_europe_pmc_live_search(self):
        """Live integration test: Europe PMC queries open-access biophysics/emergence literature."""
        tool = EuropePmcSearchTool()
        output = tool._run("quantum biology", max_results=2)

        self.assertIn("Europe PMC Literature Results", output)
        self.assertIn("Year:", output)

    def test_arxiv_fallback_resilience(self):
        """Tests that ArxivSearchTool falls back gracefully if direct server is rate-limited."""
        tool = ArxivSearchTool()
        # Should return formatted markdown (either via direct arXiv or via OpenAlex mirror)
        output = tool._run("neutrino decay", max_results=2)
        self.assertIn("ArXiv", output)
        self.assertTrue("arXiv ID:" in output or "Preprint" in output)

    def test_build_search_tools_provisioning(self):
        """Tests that search tools are ALWAYS provisioned, even without commercial API keys."""
        # Test with no API keys in environment
        with patch.dict("os.environ", {}, clear=True):
            tools = _build_search_tools()
            tool_names = [t.name for t in tools]

            self.assertIn("ArXiv Preprint Search", tool_names)
            self.assertIn("OpenAlex Scholarly Graph Search", tool_names)
            self.assertIn("Europe PMC Literature Search", tool_names)
            self.assertIn("Pre-Flight Citation Verifier", tool_names)
            self.assertIn("Observational Cosmology & Deep-Space Survey Tracker", tool_names)
            self.assertGreaterEqual(len(tools), 5)

    def test_researcher_agent_has_all_literature_tools(self):
        """Tests that UniverseAgents().researcher_agent() is equipped with literature tools."""
        agents = UniverseAgents()
        researcher = agents.researcher_agent()

        tool_names = [t.name for t in researcher.tools]
        self.assertIn("ArXiv Preprint Search", tool_names)
        self.assertIn("OpenAlex Scholarly Graph Search", tool_names)
        self.assertIn("Europe PMC Literature Search", tool_names)
        self.assertIn("Pre-Flight Citation Verifier", tool_names)
        self.assertIn("Observational Cosmology & Deep-Space Survey Tracker", tool_names)

    def test_observational_cosmology_tool_curated_and_live(self):
        """Tests that ObservationalCosmologyTool returns curated JWST/HST/DESI anomalies and verified DOIs."""
        tool = ObservationalCosmologyTool()
        self.assertEqual(tool.name, "Observational Cosmology & Deep-Space Survey Tracker")
        output = tool._run("early galaxy formation Hubble tension", observatory_filter="JWST")
        self.assertIn("Observational Data & Theoretical Tensions Report", output)
        self.assertIn("JWST Ultra-High-Redshift", output)
        self.assertIn("Hubble Constant (H_0) Tension", output)
        self.assertIn("10.1038/s41586-023-05786-2", output)

    def test_citation_audit_allows_verified_recent_papers(self):
        """Tests that 2025/2026 citations with a valid DOI or arXiv ID pass the citation audit."""
        report = """# Dynamical Dark Energy and Early Galaxies

## Sources
- Adame, A. G., et al. (2025). DESI 2024 VI: Cosmological Constraints. JCAP. 10.1088/1475-7516/2025/02/021 (arXiv:2404.03002)
- Riess, A. G., et al. (2022). SH0ES Hubble Constant. ApJL. 10.3847/2041-8213/ac5c5b
"""
        audit_tool = CitationAuditTool()
        result = audit_tool._run(report)
        self.assertIn("CITATION AUDIT PASSED", result)
        self.assertNotIn("FUTURE_DATED_HALLUCINATION", result)

    def test_arxiv_full_text_section_reader_html_and_latex(self):
        """Tests that ArxivFullTextSectionReaderTool extracts headings, conventions, and <math alttext> LaTeX."""
        self.assertEqual(_normalize_arxiv_id("arXiv:2404.03002v2"), "2404.03002")
        self.assertEqual(_normalize_arxiv_id("https://arxiv.org/abs/2306.16219v1"), "2306.16219")

        sample_html = """
        <html>
        <head><title>Horndeski Sound Speed and Metric Conventions</title></head>
        <body>
          <h2>1. Introduction</h2>
          <p>We study cosmological perturbations on a flat FLRW background.</p>
          <h2>2. Conventions and Action Setup</h2>
          <p>We adopt the mostly-plus metric signature <math alttext="(-,+,+,+)">(-,+,+,+)</math> and natural units
          where <math alttext="c = \\hbar = 1">c=hbar=1</math> and reduced Planck mass
          <math alttext="M_{\\rm Pl} = (8\\pi G)^{-1/2}">M_Pl</math>.</p>
          <h2>3. Effective Sound Speed</h2>
          <p>The scalar propagation speed squared is given by
          <math alttext="c_s^2 = \\frac{\\dot{P}}{\\dot{\\rho}} = 1 - \\frac{2\\alpha_B}{H}">c_s^2</math>.</p>
          <h2>References</h2>
          <p>[1] Planck 2018.</p>
        </body>
        </html>
        """
        parsed = _extract_arxiv_html_sections(sample_html, section_query="sound speed c_s^2")
        self.assertEqual(parsed["title"], "Horndeski Sound Speed and Metric Conventions")
        self.assertEqual(parsed["selected_sections"][0]["heading"], "3. Effective Sound Speed")
        self.assertTrue(any("c_s^2" in eq for eq in parsed["equations"]))

        tool = ArxivFullTextSectionReaderTool()
        self.assertEqual(tool.name, "ArXiv Full-Text Section Reader")
        fake_conn = MagicMock()
        fake_conn.read.return_value = sample_html.encode("utf-8")
        fake_conn.__enter__.return_value = fake_conn
        fake_conn.__exit__.return_value = False
        with patch("urllib.request.urlopen", return_value=fake_conn):
            out = tool._run("arXiv:2404.03002", section_query="conventions metric signature")
        self.assertIn("ArXiv Full-Text Section Reader: `2404.03002`", out)
        self.assertIn("2. Conventions and Action Setup", out)
        self.assertIn("M_{\\rm Pl} = (8\\pi G)^{-1/2}", out)

    def test_arxiv_full_text_multi_section_budget_and_paragraph_selection(self):
        """Tests that a long first section does not starve later matching sections and picks matching paragraphs."""
        filler = "<p>" + ("Background cosmological discussion without target keywords. " * 40) + "</p>"
        long_html = f"""
        <html>
        <head><title>Cross-correlation of tSZ and CMB lensing in Planck PR4</title></head>
        <body>
          <h1>Cross-correlation of tSZ and CMB lensing in Planck PR4</h1>
          <p>Fiona McCarthy and J. Colin Hill. Abstract summary of CIB decontamination.</p>
          <h2>I. Introduction</h2>
          {filler}
          <p>We measure the detection significance and CIB contamination in the cross-spectrum.</p>
          <h2>IV. Foreground Mitigation</h2>
          {filler}
          <p>Moment deprojection in NILC suppresses CIB bias in the reconstructed Compton-y map.</p>
          <h2>V. Measurement Results</h2>
          {filler}
          <p>We find detection significance of 3.9 sigma with A = 0.82 +- 0.21 for PR4 and A = 0.56 +- 0.24 after CIB deprojection.</p>
        </body>
        </html>
        """
        parsed = _extract_arxiv_html_sections(
            long_html,
            section_query="detection significance CIB deprojection measurement results",
            max_chars=2400,
        )
        selected_headings = [s["heading"] for s in parsed["selected_sections"]]
        self.assertGreaterEqual(len(selected_headings), 2)
        self.assertIn("V. Measurement Results", selected_headings)
        combined_text = "\n".join(s["text"] for s in parsed["selected_sections"])
        self.assertIn("0.82 +- 0.21", combined_text)
        self.assertIn("Abstract & Frontmatter", parsed["headings"])

    def test_observational_cosmology_tool_roman_benchmarks_and_doi_audit(self):
        """Tests Roman tension entries in ObservationalCosmologyTool and verifies all DB citations resolve."""
        tool = ObservationalCosmologyTool()
        output = tool._run("cosmic web dark energy microlensing PBH", observatory_filter="Roman")
        self.assertIn("Nancy Grace Roman WFI Wide-Field Cosmology", output)
        self.assertIn("Nancy Grace Roman GBTDS Microlensing", output)
        self.assertIn("s_region", output)

        # Audit every citation across all entries in _OBSERVATIONAL_TENSIONS_DB
        lines = ["# Observational Cosmology Citations", "", "## Sources"]
        for entry in _OBSERVATIONAL_TENSIONS_DB:
            for cit in entry.get("verified_citations", []):
                lines.append(f"- {cit}")
        audit_res = CitationAuditTool()._run("\n".join(lines))
        self.assertIn("CITATION AUDIT PASSED", audit_res, audit_res)
        self.assertNotIn("UNRESOLVABLE_DOI", audit_res, audit_res)
        self.assertNotIn("FUTURE_DATED_HALLUCINATION", audit_res, audit_res)

    def test_roman_asdf_header_and_s_region_polygon_geometry(self):
        """Tests zero-dependency ASDF YAML header parsing, rotated s_region polygon, and halo-masked Poisson sampling."""
        import numpy as np
        from scipy.spatial import cKDTree

        sample_asdf = (
            b"#ASDF 1.0.0\n"
            b"%YAML 1.1\n"
            b"%TAG ! tag:stsci.edu:asdf/\n"
            b"--- !core/asdf-1.1.0\n"
            b"roman:\n"
            b"  meta:\n"
            b"    observation:\n"
            b"      program: '1086'\n"
            b"    program:\n"
            b"      title: 'CAR-920 HLWAS checkout'\n"
            b"      investigator_name: 'Lajoie, Charles-Philippe'\n"
            b"      category: 'COM'\n"
            b"      subcategory: 'WFI'\n"
            b"    instrument:\n"
            b"      name: 'WFI'\n"
            b"      detector: 'WFI01'\n"
            b"      optical_element: 'F106'\n"
            b"    wcsinfo:\n"
            b"      s_region: 'POLYGON ICRS 313.800 -18.880 313.850 -18.830 313.800 -18.780 313.750 -18.830'\n"
            b"  data:\n"
            b"    shape: [4088, 4088]\n"
            b"    datatype: float32\n"
            b"\n...\n\xd3BLK"
        )
        hdr = parse_roman_asdf_header(sample_asdf)
        self.assertEqual(hdr["program_id"], "1086")
        self.assertEqual(hdr["optical_element"], "F106")
        self.assertEqual(hdr["data_shape"], "4088x4088")
        self.assertIn("POLYGON ICRS", hdr["s_region"])

        poly = parse_icrs_s_region_polygon(hdr["s_region"], ra0_deg=313.800, dec0_deg=-18.830)
        self.assertEqual(poly.shape, (4, 2))
        halo_xy = np.array([[0.0, 0.0]])
        rng = np.random.default_rng(7)
        pts, acc = sample_masked_footprint_poisson(
            n_points=400,
            poly_xy=poly,
            halo_xy=halo_xy,
            halo_radius_arcsec=25.0,
            border_margin_arcsec=5.0,
            rng=rng,
        )
        self.assertEqual(pts.shape, (400, 2))
        self.assertGreater(acc, 0.2)
        self.assertTrue(np.all(points_in_convex_polygon(pts, poly, margin_arcsec=5.0)))
        dists, _ = cKDTree(halo_xy).query(pts)
        self.assertTrue(np.all(dists > 25.0))

    def test_roman_l4_hygiene_excises_deblending_halo_knot(self):
        """Tests that bright-star halo & rotated-footprint hygiene removes spurious Betti-0 clustering."""
        import numpy as np

        rng = np.random.default_rng(123)
        # Rotated 45-degree diamond spanning +/-220 arcsec
        cos45 = np.sqrt(0.5)
        u = rng.uniform(-155.0, 155.0, size=550)
        v = rng.uniform(-155.0, 155.0, size=550)
        x_uni = u * cos45 - v * cos45
        y_uni = u * cos45 + v * cos45

        # Inject a bright flagged star + 60 tight diffraction-spike fragments within 6 arcsec
        n_knot = 60
        theta = rng.uniform(0.0, 2 * np.pi, size=n_knot)
        r_knot = rng.uniform(1.0, 6.0, size=n_knot)
        x_all = np.concatenate([x_uni, [20.0], 20.0 + r_knot * np.cos(theta)])
        y_all = np.concatenate([y_uni, [15.0], 15.0 + r_knot * np.sin(theta)])
        flux_all = np.concatenate([
            rng.uniform(100.0, 2000.0, size=len(x_uni)),
            [500000.0],
            rng.uniform(2500.0, 5000.0, size=n_knot),
        ])
        flags_all = np.zeros(len(x_all), dtype=np.int32)
        flags_all[len(x_uni)] = 1  # saturated bright star anchor

        ra0, dec0 = 313.8, -18.83
        cos_d = np.cos(np.deg2rad(dec0))
        ra_all = ra0 + x_all / (3600.0 * cos_d)
        dec_all = dec0 + y_all / 3600.0
        # Build exact diamond s_region
        corners_xy = np.array([[155.0 * cos45 - (-155.0) * cos45, 155.0 * cos45 + (-155.0) * cos45],
                               [155.0 * cos45 - 155.0 * cos45, 155.0 * cos45 + 155.0 * cos45],
                               [-155.0 * cos45 - 155.0 * cos45, -155.0 * cos45 + 155.0 * cos45],
                               [-155.0 * cos45 - (-155.0) * cos45, -155.0 * cos45 + (-155.0) * cos45]])
        s_reg = "POLYGON ICRS " + " ".join(
            f"{ra0 + cx / (3600.0 * cos_d):.6f} {dec0 + cy / 3600.0:.6f}" for cx, cy in corners_xy
        )
        cat = {
            "ra": ra_all,
            "dec": dec_all,
            "kron_flux": flux_all,
            "semimajor": np.full(len(x_all), 0.35),
            "semiminor": np.full(len(x_all), 0.30),
            "image_flags": flags_all,
            "segment_area": np.where(np.arange(len(x_all)) == len(x_uni), 200.0, 12.0),
            "is_extended": np.ones(len(x_all), dtype=np.int32),
        }

        unmasked = apply_roman_l4_hygiene(cat, s_region=s_reg, apply_hygiene_masks=False)
        topo_bad = compute_roman_sky_topology(
            unmasked["clean_xy"], unmasked["clean_flux"],
            unmasked["poly_xy"], unmasked["halo_xy"],
            halo_radius_arcsec=0.0, border_margin_arcsec=0.0,
            max_points=450, n_nulls=20, seed=42,
        )
        self.assertLess(topo_bad["betti0_auc_z"], -5.0, topo_bad)

        masked = apply_roman_l4_hygiene(cat, s_region=s_reg, apply_hygiene_masks=True, bright_halo_radius_arcsec=15.0)
        self.assertGreater(masked["counts"]["bright_halo_removed"], 40, masked["counts"])
        topo_clean = compute_roman_sky_topology(
            masked["clean_xy"], masked["clean_flux"],
            masked["poly_xy"], masked["halo_xy"],
            halo_radius_arcsec=masked["halo_radius_arcsec"],
            border_margin_arcsec=masked["border_margin_arcsec"],
            max_points=450, n_nulls=20, seed=42,
        )
        self.assertLess(abs(topo_clean["betti0_auc_z"]), 2.5, topo_clean)

    def test_roman_hygiene_precheck_callback_flags_unmasked_claims(self):
        """Tests that audit_roman_catalog_claims and attach_roman_hygiene_audit flag missing masks."""
        from types import SimpleNamespace
        from src.math_precheck import attach_roman_hygiene_audit, audit_roman_catalog_claims

        bad_draft = "Using Roman HLWAS 1086 L4 catalog we measured Betti-0 AUC z = -18.23 vs 30 Poisson nulls."
        bad_audit = audit_roman_catalog_claims(bad_draft)
        self.assertTrue(bad_audit["triggered"])
        self.assertFalse(bad_audit["has_footprint_mask"])
        self.assertFalse(bad_audit["has_halo_and_flag_mask"])
        self.assertEqual(len(bad_audit["warnings"]), 2)

        good_draft = (
            "Using Roman HLWAS 1086 L4 catalog with apply_hygiene_masks=True, we matched Poisson nulls inside "
            "the rotated meta.wcsinfo.s_region polygon and applied image_flags == 0 plus bright-star halo masking."
        )
        good_audit = audit_roman_catalog_claims(good_draft)
        self.assertTrue(good_audit["triggered"])
        self.assertEqual(good_audit["warnings"], [])

        research_t = SimpleNamespace(callback=None, output=None)
        skeptic_t = SimpleNamespace(description="Base skeptic prompt.")
        captured = {}
        attach_roman_hygiene_audit([research_t], skeptic_t, on_result=lambda a: captured.update(a))
        research_t.callback(SimpleNamespace(raw=bad_draft))
        self.assertIn("AUTOMATED ROMAN CATALOG HYGIENE AUDIT: ACTION REQUIRED", skeptic_t.description)
        self.assertIn("[ARTIFACT-CONTAMINATED]", skeptic_t.description)
        self.assertTrue(captured["triggered"])

    def test_roman_live_s3_archive_and_hlwas_1086_catalog_diagnostics(self):
        """Live integration test against s3://stpubdata/roman/public/1086/ and agent tool wiring."""
        tool = RomanMASTArchiveTool()
        insp = tool._run(mode="inspect_program", program_id="1086")
        self.assertIn("CAR-920", insp)
        self.assertIn("POLYGON ICRS", insp)
        self.assertIn("F106", insp)

        diag = tool._run(mode="catalog_diagnostics", program_id="1086", apply_hygiene_masks=True)
        self.assertIn("HYGIENE-MASKED", diag)
        self.assertIn("wcsinfo.s_region", diag)
        self.assertIn("Betti-0", diag)
        self.assertIn("Laplacian", diag)

        agents = UniverseAgents()
        for role_fn in (agents.researcher_agent, agents.cosmological_architect_agent, agents.math_physicist_agent):
            names = [t.name for t in role_fn().tools]
            self.assertIn("Nancy Grace Roman Public Archive & Catalog Analyzer", names)




if __name__ == "__main__":
    unittest.main()
