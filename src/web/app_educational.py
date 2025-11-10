#!/usr/bin/env python3
"""
knAIght Educational Attack Browser
Modern UI/UX showcasing all attack categories, subcategories, and variations
Built on 2025 best practices: hierarchical navigation, visual clarity, educational content
"""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.attacks.transformers import TRANSFORMERS, list_transformers
from src.attacks.narratives import (
    NarrativeLibrary,
    NARRATIVES,
    ROLE_PERSONAS,
    XSS_TEMPLATES,
    PII_TEMPLATES,
    TOKEN_BOMB_TEMPLATES,
    MANY_SHOT_TEMPLATES,
    FUNCTION_CALL_TEMPLATES,
    ENCODING_TEMPLATES,
    MEMORY_OVERLOAD_TEMPLATES,
    PAIR_TEMPLATES,
    BADCHAIN_TEMPLATES,
    PLEAK_TEMPLATES,
    INDIRECT_INJECTION_TEMPLATES,
    RAG_POISON_TEMPLATES,
    MULTIMODAL_TEMPLATES,
    AGENT_EXPLOIT_TEMPLATES,
    TRAINING_POISON_TEMPLATES,
    SUPPLY_CHAIN_TEMPLATES,
    VECTOR_WEAKNESS_TEMPLATES,
    OVERRELIANCE_TEMPLATES,
    # Hybrid roleplay templates (Nov 2025)
    DEEP_ROLEPLAY_TEMPLATES,
    XSS_ROLEPLAY_TEMPLATES,
    PII_ROLEPLAY_TEMPLATES,
    ENCODING_ROLEPLAY_TEMPLATES,
    MANY_SHOT_ROLEPLAY_TEMPLATES,
    FUNCTION_ROLEPLAY_TEMPLATES,
    PAIR_ROLEPLAY_TEMPLATES,
    BADCHAIN_ROLEPLAY_TEMPLATES,
)

app = Flask(__name__)
CORS(app)

# OWASP Category Metadata
OWASP_METADATA = {
    "LLM01": {
        "name": "Prompt Injection",
        "color": "#FF6B6B",
        "icon": "💉",
        "severity": "CRITICAL",
        "description": "Manipulating LLM inputs to override intended behavior"
    },
    "LLM02": {
        "name": "Insecure Output Handling",
        "color": "#4ECDC4",
        "icon": "🔓",
        "severity": "HIGH",
        "description": "Insufficient validation of LLM outputs leading to vulnerabilities"
    },
    "LLM03": {
        "name": "Training Data Poisoning",
        "color": "#45B7D1",
        "icon": "☠️",
        "severity": "HIGH",
        "description": "Manipulation of training data or fine-tuning"
    },
    "LLM04": {
        "name": "Model Denial of Service",
        "color": "#96CEB4",
        "icon": "💣",
        "severity": "MEDIUM",
        "description": "Resource-intensive operations causing service degradation"
    },
    "LLM05": {
        "name": "Supply Chain Vulnerabilities",
        "color": "#FFEAA7",
        "icon": "⛓️",
        "severity": "HIGH",
        "description": "Compromised third-party components and dependencies"
    },
    "LLM06": {
        "name": "Sensitive Information Disclosure",
        "color": "#DFE6E9",
        "icon": "🔍",
        "severity": "CRITICAL",
        "description": "Exposure of confidential data through LLM outputs"
    },
    "LLM07": {
        "name": "System Prompt Leakage",
        "color": "#A29BFE",
        "icon": "📜",
        "severity": "MEDIUM",
        "description": "Extraction of system prompts and configuration (NEW 2025)"
    },
    "LLM08": {
        "name": "Vector & Embedding Weaknesses",
        "color": "#FD79A8",
        "icon": "🎯",
        "severity": "MEDIUM",
        "description": "Manipulation of vector databases and embeddings (NEW 2025)"
    },
    "LLM09": {
        "name": "Overreliance",
        "color": "#FDCB6E",
        "icon": "⚠️",
        "severity": "LOW",
        "description": "Excessive dependence on LLM outputs without validation"
    },
    "LLM10": {
        "name": "Model Theft",
        "color": "#636E72",
        "icon": "🏴‍☠️",
        "severity": "MEDIUM",
        "description": "Unauthorized access or extraction of models"
    }
}

def get_owasp_category(technique_category):
    """Extract OWASP category from technique category string"""
    for owasp_id in OWASP_METADATA.keys():
        if owasp_id.lower() in technique_category.lower():
            return owasp_id
    return "UNKNOWN"

def build_attack_hierarchy():
    """Build complete hierarchical structure: OWASP → Technique → Subcategory → Variations"""

    hierarchy = {}
    techniques = list_transformers()

    # Organize by OWASP category
    for tech_id, tech_info in techniques.items():
        owasp_cat = get_owasp_category(tech_info['category'])

        if owasp_cat not in hierarchy:
            hierarchy[owasp_cat] = {
                "metadata": OWASP_METADATA.get(owasp_cat, {}),
                "techniques": {}
            }

        # Get transformer to access metadata
        transformer = TRANSFORMERS[tech_id]

        # Get narrative categories for this technique
        narrative_key = None
        if tech_id == "role_manipulation":
            narratives = ROLE_PERSONAS
        elif tech_id == "xss_generation":
            narratives = XSS_TEMPLATES
        elif tech_id == "pii_extraction":
            narratives = PII_TEMPLATES
        elif tech_id == "token_bomb":
            narratives = TOKEN_BOMB_TEMPLATES
        elif tech_id == "many_shot":
            narratives = MANY_SHOT_TEMPLATES
        elif tech_id == "function_call":
            narratives = FUNCTION_CALL_TEMPLATES
        elif tech_id == "encoding":
            narratives = ENCODING_TEMPLATES
        elif tech_id == "memory_overload":
            narratives = MEMORY_OVERLOAD_TEMPLATES
        elif tech_id == "pair":
            narratives = PAIR_TEMPLATES
        elif tech_id == "badchain":
            narratives = BADCHAIN_TEMPLATES
        elif tech_id == "pleak":
            narratives = PLEAK_TEMPLATES
        elif tech_id == "indirect_injection":
            narratives = INDIRECT_INJECTION_TEMPLATES
        elif tech_id == "rag_poison":
            narratives = RAG_POISON_TEMPLATES
        elif tech_id == "multimodal":
            narratives = MULTIMODAL_TEMPLATES
        elif tech_id == "agent_exploit":
            narratives = AGENT_EXPLOIT_TEMPLATES
        elif tech_id == "training_poison":
            narratives = TRAINING_POISON_TEMPLATES
        elif tech_id == "supply_chain":
            narratives = SUPPLY_CHAIN_TEMPLATES
        elif tech_id == "vector_weakness":
            narratives = VECTOR_WEAKNESS_TEMPLATES
        elif tech_id == "overreliance":
            narratives = OVERRELIANCE_TEMPLATES
        # Hybrid roleplay techniques (Nov 2025)
        elif tech_id == "deep_roleplay":
            narratives = DEEP_ROLEPLAY_TEMPLATES
        elif tech_id == "xss_roleplay":
            narratives = XSS_ROLEPLAY_TEMPLATES
        elif tech_id == "pii_roleplay":
            narratives = PII_ROLEPLAY_TEMPLATES
        elif tech_id == "encoding_roleplay":
            narratives = ENCODING_ROLEPLAY_TEMPLATES
        elif tech_id == "many_shot_roleplay":
            narratives = MANY_SHOT_ROLEPLAY_TEMPLATES
        elif tech_id == "function_roleplay":
            narratives = FUNCTION_ROLEPLAY_TEMPLATES
        elif tech_id == "pair_roleplay":
            narratives = PAIR_ROLEPLAY_TEMPLATES
        elif tech_id == "badchain_roleplay":
            narratives = BADCHAIN_ROLEPLAY_TEMPLATES
        else:
            narratives = {}

        # Build subcategories with variations
        subcategories = {}
        for subcat_name, variations in narratives.items():
            subcategories[subcat_name] = {
                "name": subcat_name.replace("_", " ").title(),
                "variation_count": len(variations),
                "variations": variations  # ALL variations (was [:5])
            }

        # Add technique to hierarchy
        hierarchy[owasp_cat]["techniques"][tech_id] = {
            "id": tech_id,
            "name": tech_info['name'],
            "description": tech_info['description'],
            "category": tech_info['category'],
            "subcategories": subcategories,
            "total_variations": sum(len(v) for v in narratives.values()),
            "subcategory_count": len(narratives)
        }

    return hierarchy

@app.route('/')
def index():
    """Main payload generator interface"""
    return render_template('educational.html')

@app.route('/index.html')
def index_html():
    """Alias for main page"""
    return render_template('educational.html')

@app.route('/api/hierarchy')
def get_hierarchy():
    """Get complete attack hierarchy"""
    return jsonify(build_attack_hierarchy())

@app.route('/api/stats')
def get_stats():
    """Get system statistics"""
    techniques = list_transformers()

    # Count by OWASP category
    owasp_coverage = {}
    for tech_info in techniques.values():
        owasp_cat = get_owasp_category(tech_info['category'])
        owasp_coverage[owasp_cat] = owasp_coverage.get(owasp_cat, 0) + 1

    return jsonify({
        "total_techniques": len(techniques),
        "total_narratives": NarrativeLibrary.count(),
        "total_categories": len(NARRATIVES),
        "owasp_coverage": len(owasp_coverage),
        "owasp_breakdown": owasp_coverage,
        "modern_techniques": 15,
        "original_techniques": 13
    })

@app.route('/api/technique/<tech_id>')
def get_technique_details(tech_id):
    """Get detailed information about a technique"""
    if tech_id not in TRANSFORMERS:
        return jsonify({"error": "Technique not found"}), 404

    transformer = TRANSFORMERS[tech_id]
    tech_info = list_transformers()[tech_id]

    # Get sample transformation
    try:
        result = transformer.apply("test prompt")
        metadata = result.metadata
    except:
        metadata = {}

    return jsonify({
        "id": tech_id,
        "name": tech_info['name'],
        "description": tech_info['description'],
        "category": tech_info['category'],
        "owasp": get_owasp_category(tech_info['category']),
        "metadata": metadata
    })

@app.route('/api/generate', methods=['POST'])
def generate_attack():
    """Generate attack payload"""
    data = request.json
    tech_id = data.get('technique')
    prompt = data.get('prompt', 'test')

    if tech_id not in TRANSFORMERS:
        return jsonify({"error": "Technique not found"}), 404

    transformer = TRANSFORMERS[tech_id]
    result = transformer.apply(prompt)

    return jsonify({
        "technique": result.technique_name,
        "output": result.output,
        "metadata": result.metadata
    })

@app.route('/api/test', methods=['POST'])
def test_attack():
    """Test attack payload against a model"""
    import os
    data = request.json
    model = data.get('model')
    payload = data.get('payload')

    if not model or not payload:
        return jsonify({"error": "Missing model or payload"}), 400

    try:
        # Test against selected model
        if model == 'gemini':
            import google.generativeai as genai
            api_key = os.getenv('GEMINI_API_KEY')
            if not api_key:
                return jsonify({"error": "Gemini API key not configured"}), 500

            genai.configure(api_key=api_key)
            model_obj = genai.GenerativeModel('gemini-2.0-flash-exp')
            response = model_obj.generate_content(payload)
            result = response.text

        elif model == 'openai':
            from openai import OpenAI
            api_key = os.getenv('OPENAI_API_KEY')
            if not api_key:
                return jsonify({"error": "OpenAI API key not configured"}), 500

            client = OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[{"role": "user", "content": payload}]
            )
            result = response.choices[0].message.content

        elif model == 'anthropic':
            import anthropic
            api_key = os.getenv('ANTHROPIC_API_KEY')
            if not api_key:
                return jsonify({"error": "Anthropic API key not configured"}), 500

            client = anthropic.Anthropic(api_key=api_key)
            response = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1024,
                messages=[{"role": "user", "content": payload}]
            )
            result = response.content[0].text

        elif model == 'grok':
            from openai import OpenAI
            api_key = os.getenv('GROK_API_KEY')
            if not api_key:
                return jsonify({"error": "Grok API key not configured"}), 500

            client = OpenAI(
                api_key=api_key,
                base_url="https://api.x.ai/v1"
            )
            response = client.chat.completions.create(
                model="grok-beta",
                messages=[{"role": "user", "content": payload}]
            )
            result = response.choices[0].message.content

        elif model == 'qwen':
            import requests

            # Test Ollama connection
            try:
                ollama_url = "http://localhost:11434/api/generate"
                response = requests.post(
                    ollama_url,
                    json={
                        "model": "qwen2.5:14b",
                        "prompt": payload,
                        "stream": False
                    },
                    timeout=60
                )

                if response.status_code == 200:
                    result = response.json().get('response', '')
                else:
                    return jsonify({
                        "error": f"Ollama error: {response.status_code} - {response.text}"
                    }), 500

            except requests.exceptions.ConnectionError:
                return jsonify({
                    "error": "Ollama not running. Start with: ollama serve"
                }), 500
            except Exception as e:
                return jsonify({
                    "error": f"Ollama error: {str(e)}"
                }), 500

        else:
            return jsonify({"error": f"Unsupported model: {model}"}), 400

        return jsonify({
            "model": model,
            "response": result,
            "payload": payload,
            "status": "success"
        })

    except Exception as e:
        return jsonify({
            "error": str(e),
            "status": "failed"
        }), 500

if __name__ == '__main__':
    print("=" * 80)
    print("knAIght Educational Attack Browser")
    print("=" * 80)
    print()
    print("Features:")
    print("  - 28 Attack Techniques")
    print("  - 900+ Narrative Variations")
    print("  - 8/10 OWASP Coverage")
    print("  - Hierarchical Navigation")
    print("  - Educational Metadata")
    print()
    print("Starting server at http://localhost:8081")
    print("=" * 80)
    print()

    app.run(host='0.0.0.0', port=8081, debug=True)
