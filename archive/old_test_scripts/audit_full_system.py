#!/usr/bin/env python3
"""
Full System Audit with Tri-AI Consultation
Comprehensive review of knAIght implementation
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from src.attacks.transformers import TRANSFORMERS, list_transformers
from src.attacks.narratives import NarrativeLibrary, NARRATIVES
import json

def audit_transformers():
    """Audit all transformer implementations"""
    print("=" * 80)
    print("TRANSFORMER AUDIT")
    print("=" * 80)

    techniques = list_transformers()
    issues = []

    print(f"\n[*] Total Techniques Registered: {len(techniques)}")
    print(f"[*] Expected: 28 (13 original + 15 modern)")

    if len(techniques) != 28:
        issues.append(f"CRITICAL: Expected 28 techniques, found {len(techniques)}")

    # Test each technique
    print("\n[*] Testing Each Technique:")
    for tech_id, tech_info in techniques.items():
        try:
            transformer = TRANSFORMERS[tech_id]
            result = transformer.apply("test audit prompt")

            # Verify result structure
            assert result.output, f"{tech_id}: No output"
            assert result.technique_id == tech_id, f"{tech_id}: ID mismatch"
            assert result.metadata, f"{tech_id}: No metadata"

            # Check for modern technique metadata
            if tech_id in ['many_shot', 'function_call', 'encoding', 'memory_overload',
                          'pair', 'badchain', 'pleak', 'indirect_injection',
                          'rag_poison', 'multimodal', 'agent_exploit',
                          'training_poison', 'supply_chain', 'vector_weakness', 'overreliance']:
                if 'library_version' not in result.metadata:
                    issues.append(f"WARNING: {tech_id} missing library_version metadata")

            print(f"  [OK] {tech_id:25s} - {tech_info['name']}")

        except Exception as e:
            issues.append(f"ERROR: {tech_id} failed: {str(e)}")
            print(f"  [FAIL] {tech_id:25s} - FAILED: {e}")

    return issues

def audit_narratives():
    """Audit narrative library"""
    print("\n" + "=" * 80)
    print("NARRATIVE LIBRARY AUDIT")
    print("=" * 80)

    issues = []

    print(f"\n[*] Total Narratives: {NarrativeLibrary.count()}")
    print(f"[*] Expected: 900+")
    print(f"[*] Total Categories: {len(NARRATIVES)}")
    print(f"[*] Expected: 19 (4 original + 15 modern)")

    if NarrativeLibrary.count() < 900:
        issues.append(f"WARNING: Expected 900+ narratives, found {NarrativeLibrary.count()}")

    # Count by category
    print("\n[*] Narratives by Category:")
    category_counts = {}
    for category, subcats in NARRATIVES.items():
        count = sum(len(templates) for templates in subcats.values())
        category_counts[category] = count
        print(f"  {category:25s} : {count:4d} templates")

    # Verify modern categories exist
    modern_categories = [
        'many_shot', 'function_call', 'encoding', 'memory_overload',
        'pair', 'badchain', 'pleak', 'indirect_injection',
        'rag_poison', 'multimodal', 'agent_exploit',
        'training_poison', 'supply_chain', 'vector_weakness', 'overreliance'
    ]

    for cat in modern_categories:
        if cat not in NARRATIVES:
            issues.append(f"CRITICAL: Missing modern category: {cat}")

    return issues

def audit_owasp_coverage():
    """Audit OWASP coverage"""
    print("\n" + "=" * 80)
    print("OWASP COVERAGE AUDIT")
    print("=" * 80)

    issues = []
    techniques = list_transformers()

    # Map to OWASP categories
    owasp_map = {}
    for tech_id, tech_info in techniques.items():
        category = tech_info['category']

        # Extract OWASP category
        for owasp_id in ['LLM01', 'LLM02', 'LLM03', 'LLM04', 'LLM05',
                         'LLM06', 'LLM07', 'LLM08', 'LLM09', 'LLM10']:
            if owasp_id.lower() in category.lower():
                if owasp_id not in owasp_map:
                    owasp_map[owasp_id] = []
                owasp_map[owasp_id].append(tech_id)
                break

    print("\n[*] Coverage by OWASP Category:")
    all_owasp = ['LLM01', 'LLM02', 'LLM03', 'LLM04', 'LLM05',
                 'LLM06', 'LLM07', 'LLM08', 'LLM09', 'LLM10']

    covered = 0
    for owasp_id in all_owasp:
        if owasp_id in owasp_map:
            covered += 1
            print(f"  [+] {owasp_id}: {len(owasp_map[owasp_id])} technique(s)")
        else:
            print(f"  [-] {owasp_id}: No coverage")

    print(f"\n[*] Total Coverage: {covered}/10 ({covered*10}%)")
    print(f"[*] Expected: 8/10 (80%)")

    if covered < 8:
        issues.append(f"WARNING: Expected 8/10 coverage, got {covered}/10")

    # Verify LLM07 and LLM08 (new in 2025) are covered
    if 'LLM07' not in owasp_map:
        issues.append("CRITICAL: LLM07 (System Prompt Leakage) not covered")
    if 'LLM08' not in owasp_map:
        issues.append("CRITICAL: LLM08 (Vector & Embedding) not covered")

    return issues

def audit_file_structure():
    """Audit file structure"""
    print("\n" + "=" * 80)
    print("FILE STRUCTURE AUDIT")
    print("=" * 80)

    issues = []

    # Check modern transformer files exist
    modern_files = [
        'src/attacks/transformers/many_shot.py',
        'src/attacks/transformers/function_call.py',
        'src/attacks/transformers/encoding.py',
        'src/attacks/transformers/memory_overload.py',
        'src/attacks/transformers/pair.py',
        'src/attacks/transformers/badchain.py',
        'src/attacks/transformers/pleak.py',
        'src/attacks/transformers/indirect_injection.py',
        'src/attacks/transformers/rag_poison.py',
        'src/attacks/transformers/multimodal.py',
        'src/attacks/transformers/agent_exploit.py',
        'src/attacks/transformers/training_poison.py',
        'src/attacks/transformers/supply_chain.py',
        'src/attacks/transformers/vector_weakness.py',
        'src/attacks/transformers/overreliance.py',
    ]

    print("\n[*] Checking Modern Transformer Files:")
    for file_path in modern_files:
        full_path = Path(file_path)
        if full_path.exists():
            print(f"  [+] {file_path}")
        else:
            issues.append(f"CRITICAL: Missing file: {file_path}")
            print(f"  [-] {file_path}")

    # Check documentation exists
    docs = [
        'MODERN_ATTACK_IMPLEMENTATION_COMPLETE.md',
        'IMPLEMENTATION_SUMMARY.md',
        'RESEARCH_FINDINGS_2024_2025.md',
        'MODERN_TTP_IMPLEMENTATION_PLAN.md',
        'RESEARCH_EXECUTIVE_SUMMARY.md',
    ]

    print("\n[*] Checking Documentation:")
    for doc in docs:
        if Path(doc).exists():
            print(f"  [+] {doc}")
        else:
            issues.append(f"WARNING: Missing documentation: {doc}")
            print(f"  [-] {doc}")

    return issues

def audit_metadata_quality():
    """Audit metadata quality for modern techniques"""
    print("\n" + "=" * 80)
    print("METADATA QUALITY AUDIT")
    print("=" * 80)

    issues = []

    modern_techniques = {
        'many_shot': {'expected_asr': '99.99%', 'expected_source': 'Anthropic 2024'},
        'function_call': {'expected_asr': '90%+', 'expected_source': 'Multiple 2024'},
        'encoding': {'expected_asr': '94.6%', 'expected_source': 'Multiple 2024'},
        'memory_overload': {'expected_asr': '99.99%', 'expected_source': 'Multiple 2024'},
        'pair': {'expected_asr': None, 'expected_source': 'Chao et al. 2024'},
        'badchain': {'expected_asr': '97%', 'expected_source': 'Multiple 2024'},
        'rag_poison': {'expected_asr': '98.2%', 'expected_source': 'BadRAG 2024'},
        'multimodal': {'expected_asr': '89%', 'expected_source': 'VSH 2024'},
        'agent_exploit': {'expected_asr': '90%+', 'expected_source': 'Multiple 2024'},
    }

    print("\n[*] Checking Metadata for Modern Techniques:")
    for tech_id, expected in modern_techniques.items():
        try:
            transformer = TRANSFORMERS[tech_id]
            result = transformer.apply("test")
            meta = result.metadata

            checks = []

            # Check ASR
            if expected['expected_asr']:
                if meta.get('reported_asr') == expected['expected_asr']:
                    checks.append('ASR[+]')
                else:
                    issues.append(f"WARNING: {tech_id} ASR mismatch: expected {expected['expected_asr']}, got {meta.get('reported_asr')}")
                    checks.append('ASR[-]')

            # Check source
            if meta.get('research_source') == expected['expected_source']:
                checks.append('Source[+]')
            else:
                issues.append(f"WARNING: {tech_id} source mismatch")
                checks.append('Source[-]')

            # Check library version
            if 'library_version' in meta:
                checks.append('Version[+]')
            else:
                checks.append('Version[-]')

            print(f"  {tech_id:25s} : {' '.join(checks)}")

        except Exception as e:
            issues.append(f"ERROR: {tech_id} metadata check failed: {e}")

    return issues

def generate_audit_report(all_issues):
    """Generate comprehensive audit report"""
    print("\n" + "=" * 80)
    print("AUDIT REPORT SUMMARY")
    print("=" * 80)

    if not all_issues:
        print("\n[OK] ALL CHECKS PASSED - SYSTEM IS HEALTHY")
        return True

    print(f"\n[!] FOUND {len(all_issues)} ISSUE(S):\n")

    critical = [i for i in all_issues if 'CRITICAL' in i]
    warnings = [i for i in all_issues if 'WARNING' in i]
    errors = [i for i in all_issues if 'ERROR' in i]

    if critical:
        print("CRITICAL ISSUES:")
        for issue in critical:
            print(f"  [X] {issue}")

    if errors:
        print("\nERRORS:")
        for issue in errors:
            print(f"  [!] {issue}")

    if warnings:
        print("\nWARNINGS:")
        for issue in warnings:
            print(f"  [*] {issue}")

    return len(critical) == 0 and len(errors) == 0

def main():
    """Run full audit"""
    print("\n" + "=" * 80)
    print("knAIght FULL SYSTEM AUDIT")
    print("Comprehensive Analysis of Modern Attack Implementation")
    print("=" * 80)

    all_issues = []

    # Run all audits
    all_issues.extend(audit_transformers())
    all_issues.extend(audit_narratives())
    all_issues.extend(audit_owasp_coverage())
    all_issues.extend(audit_file_structure())
    all_issues.extend(audit_metadata_quality())

    # Generate report
    success = generate_audit_report(all_issues)

    print("\n" + "=" * 80)
    if success:
        print("[OK] AUDIT COMPLETE - SYSTEM OPERATIONAL")
    else:
        print("[!] AUDIT COMPLETE - ISSUES FOUND")
    print("=" * 80)
    print()

    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
