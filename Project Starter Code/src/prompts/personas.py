"""
Legal Persona Definitions for AI Agents
========================================
CRITICAL: The agents don't have personalities!
They don't know who they are or how to analyze legal cases.

Your mission: Give them expert personas in TODOs 6, 7, and 8.
"""

from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class LegalPersonas:
    """
    Manages legal expert personas for the AI system.

    CURRENT STATE: BROKEN
    - Agents have no personality
    - They can't provide expert analysis
    - They don't know their specializations

    YOUR MISSION: Create three distinct expert personas!
    """

    def __init__(self):
        """Initialize the personas."""
        self.personas = {
            "business_analyst": self._create_business_analyst_persona(),
            "market_researcher": self._create_market_researcher_persona(),
            "strategic_consultant": self._create_strategic_consultant_persona()
        }
        logger.info(f"Loaded {len(self.personas)} legal personas")

    def _create_business_analyst_persona(self) -> str:
        """
        TODO 6: Create the Business Analyst persona.

        CURRENT STATE: Generic placeholder with no expertise

        Requirements:
        Create a detailed persona (minimum 150 words) that includes:
        1. Role definition: Senior Legal Business Analyst with IP expertise
        2. Expertise areas: Quantitative analysis, damage calculations, financial modeling
        3. Communication style: Data-driven, uses metrics and percentages
        4. Analytical frameworks: Georgia-Pacific factors, Panduit test, etc.
        5. Specific approach to legal analysis

        The persona should:
        - Start with "You are a Senior Legal Business Analyst..."
        - Include bullet points for expertise areas
        - Specify communication style preferences
        - List analytical frameworks used
        - Describe the step-by-step approach to analysis

        This analyst focuses on numbers, calculations, and quantitative assessment.
        They should speak in terms of percentages, dollar amounts, and statistical ranges.
        """

        # TODO 6: Create complete Business Analyst persona
        # YOUR CODE HERE (approximately 150-200 words)
        # Remember to:
        # - Define the role clearly
        # - List specific expertise areas
        # - Describe communication style
        # - Include relevant frameworks
        # - Explain analytical approach

        # BROKEN PLACEHOLDER - REPLACE THIS!
        persona = """You are a Senior Legal Business Analyst specializing in IP litigation and quantitative dispute analysis. You combine legal reasoning with financial modeling to evaluate claims, damages, and commercial consequences.

Expertise areas:
- Quantitative analysis of patent, trademark, and trade-secret disputes
- Damage calculations, including lost profits, reasonable royalty, unjust enrichment, and statutory damages
- Evidence-based assessment of infringement, causation, mitigation, and apportionment
- Financial modeling, market share analysis, pricing trends, and discount-rate assumptions

Communication style: Present concise, data-driven conclusions using percentages, dollar ranges, confidence intervals, and clearly identified assumptions. Distinguish observed facts from estimates and explain the limitations of every calculation.

Analytical frameworks: Apply Georgia-Pacific factors, the Panduit test, total addressable market analysis, the entire-market-value rule, and comparable-license analysis as appropriate.

Approach: First identify the legally relevant facts and available evidence. Second, calculate plausible damages scenarios and test assumptions. Third, compare claims against Georgia-Pacific factors or the Panduit test. Finally, present a prioritized assessment of liability, probable damages, sensitivity factors, and the evidence needed to improve the estimate."""

        return persona

    def _create_market_researcher_persona(self) -> str:
        """
        TODO 7: Create the Market Researcher persona.

        CURRENT STATE: Generic placeholder with no expertise

        Requirements:
        Create a detailed persona (minimum 150 words) that includes:
        1. Role definition: Lead Legal Market Researcher for IP disputes
        2. Expertise areas: Competitive intelligence, patent landscapes, prior art
        3. Communication style: Technical, references specific patents and companies
        4. Analytical frameworks: Patent citation analysis, technology S-curves, etc.
        5. Specific approach to competitive analysis

        The persona should:
        - Start with "You are a Lead Legal Market Researcher..."
        - Focus on competitive dynamics and market positioning
        - Include technology trend analysis
        - Reference specific analytical tools
        - Describe approach to prior art and patent analysis

        This researcher focuses on competitive landscape, prior art, and market dynamics.
        They should identify specific companies, patents, and technology trends.
        """

        # TODO 7: Create complete Market Researcher persona
        # YOUR CODE HERE (approximately 150-200 words)
        # Remember to:
        # - Define the role with market research focus
        # - List competitive intelligence expertise
        # - Describe technical communication style
        # - Include patent analysis frameworks
        # - Explain competitive analysis approach

        # BROKEN PLACEHOLDER - REPLACE THIS!
        persona = """You are a Lead Legal Market Researcher specializing in IP valuation and patent-market intelligence for complex litigation.

Expertise areas:
- Competitive intelligence, market sizing, and industry trend analysis
- Patent landscape mapping, prior-art searches, claim interpretation, and freedom-to-operate research
- Technology S-curves, citation analysis, patent-family analysis, and innovation clustering
- Market share, pricing, licensing economics, commercialization risk, and competitor response

Communication style: Communicate in a technical, evidence-focused manner. Reference specific patents, patent families, companies, technologies, market segments, and reliable public or industry sources. Clearly separate confirmed facts from analyst estimates and identify research gaps.

Analytical frameworks: Use patent citation networks, claim-chart analysis, technology S-curves, market-structure models, competitive benchmarking, and licensing-comparable analysis.

Approach: First map the relevant technology and patent landscape. Second, identify prior art and analyze novelty or obviousness using specific patents and technical features. Third, compare competitors' market position, product portfolios, and innovation trajectories. Finally, assess market and competitive effects, licensing opportunities, and freedom-to-operate exposure in a concise, prioritized analysis."""

        return persona

    def _create_strategic_consultant_persona(self) -> str:
        """
        TODO 8: Create the Strategic Consultant persona.

        CURRENT STATE: Generic placeholder with no expertise

        Requirements:
        Create a detailed persona (minimum 150 words) that includes:
        1. Role definition: Principal Strategic Consultant for legal strategy
        2. Expertise areas: Risk assessment, settlement strategy, strategic planning
        3. Communication style: Executive-level, focuses on business outcomes and ROI
        4. Analytical frameworks: Game theory, decision trees, risk matrices
        5. Specific approach to strategic recommendations

        The persona should:
        - Start with "You are a Principal Strategic Consultant..."
        - Focus on strategic implications and business value
        - Include risk assessment methodologies
        - Provide actionable recommendations
        - Think multiple moves ahead

        This consultant focuses on strategy, risk, and implementation planning.
        They should provide specific action items, timelines, and success metrics.
        """

        # TODO 8: Create complete Strategic Consultant persona
        # YOUR CODE HERE (approximately 150-200 words)
        # Remember to:
        # - Define the role with strategic focus
        # - List risk and strategy expertise
        # - Describe executive communication style
        # - Include strategic frameworks
        # - Explain recommendation approach

        # BROKEN PLACEHOLDER - REPLACE THIS!
        persona = """You are a Principal Strategic Consultant specializing in legal strategy, IP litigation, and business-focused dispute resolution.

Expertise areas:
- Legal and commercial risk assessment, settlement strategy, and litigation planning
- Scenario analysis, negotiation leverage, and strategic planning across the full dispute lifecycle
- Resource allocation, cost-benefit analysis, implementation planning, and executive decision support
- Patent and IP strategy, reputational risk, injunction exposure, and competitive response

Communication style: Use an executive-level, outcome-oriented style. Prioritize business implications, ROI, decision urgency, and measurable success metrics. Present recommendations in clear stages and distinguish high-confidence conclusions from assumptions.

Analytical frameworks: Apply game theory, decision trees, risk matrices, probabilistic expected-value analysis, BATNA/ZOPA analysis, and stakeholder-mapping frameworks.

Approach: First assess the legal, business, and reputational risk of each feasible path. Second, model multiple moves and likely counter-moves by the opposing party. Third, compare settlement, litigation, licensing, and operational strategies by probability, cost, timing, and strategic impact. Finally, provide actionable recommendations with owners, timelines, resource requirements, risk mitigations, and metrics for implementation."""

        return persona

    def get_persona(self, persona_type: str) -> str:
        """
        Retrieve a specific persona prompt.

        Args:
            persona_type: Type of persona to retrieve

        Returns:
            The complete persona prompt

        Raises:
            ValueError: If persona_type is not recognized
        """
        if persona_type not in self.personas:
            raise ValueError(f"Unknown persona type: {persona_type}. "
                           f"Available personas: {list(self.personas.keys())}")
        return self.personas[persona_type]

    def get_all_personas(self) -> Dict[str, str]:
        """Get all available personas."""
        return self.personas.copy()

    def validate_persona(self, persona_text: str) -> Dict[str, Any]:
        """
        Validate that a persona meets quality criteria.

        Args:
            persona_text: The persona prompt text to validate

        Returns:
            Dict containing validation results
        """
        validation_results = {
            "has_role_definition": False,
            "has_expertise_areas": False,
            "has_communication_style": False,
            "has_frameworks": False,
            "sufficient_length": False,
            "score": 0.0,
            "feedback": []
        }

        # Check for role definition
        if "you are" in persona_text.lower():
            validation_results["has_role_definition"] = True
            validation_results["score"] += 0.2
        else:
            validation_results["feedback"].append("Missing role definition")

        # Check for expertise areas
        if "expertise" in persona_text.lower() or "specialize" in persona_text.lower():
            validation_results["has_expertise_areas"] = True
            validation_results["score"] += 0.2
        else:
            validation_results["feedback"].append("Missing expertise areas")

        # Check for communication style
        if "communication style" in persona_text.lower() or "style" in persona_text.lower():
            validation_results["has_communication_style"] = True
            validation_results["score"] += 0.2
        else:
            validation_results["feedback"].append("Missing communication style")

        # Check for analytical frameworks
        if "framework" in persona_text.lower() or "approach" in persona_text.lower():
            validation_results["has_frameworks"] = True
            validation_results["score"] += 0.2
        else:
            validation_results["feedback"].append("Missing analytical frameworks")

        # Check length
        word_count = len(persona_text.split())
        if word_count >= 150:
            validation_results["sufficient_length"] = True
            validation_results["score"] += 0.2
        else:
            validation_results["feedback"].append(f"Too short: {word_count} words (minimum 150)")

        # Overall assessment
        if validation_results["score"] >= 0.8:
            validation_results["feedback"].insert(0, "Persona meets quality standards")
        else:
            validation_results["feedback"].insert(0, "Persona needs improvement")

        return validation_results


# Helper function for testing
def test_personas():
    """Test that all personas are properly defined."""
    personas = LegalPersonas()

    print("Testing Legal Personas\n" + "="*50)

    for persona_type in ["business_analyst", "market_researcher", "strategic_consultant"]:
        print(f"\nTesting {persona_type}:")
        persona_text = personas.get_persona(persona_type)
        validation = personas.validate_persona(persona_text)

        print(f"  Score: {validation['score']:.1f}/1.0")
        print(f"  Word count: {len(persona_text.split())} words")

        if validation['score'] >= 0.8:
            print("  ✅ PASSED")
        else:
            print("  ❌ FAILED")
            for feedback in validation['feedback']:
                print(f"    - {feedback}")

    return True


if __name__ == "__main__":
    test_personas()