# Multi-Step Content Agent
# Chain: Research -> Draft -> Review -> Publish
# Topic: How AI Agents Help Small Businesses

def step1_research(topic):
    print("STEP 1: RESEARCH")
    research_notes = [
        "AI agents can answer customer questions 24/7 [1]",
        "AI agents can create reports and summaries quickly [2]",
        "AI agents save time on repetitive tasks like emails and data entry [3]",
        "Human approval is needed before publishing or sending [4]"
    ]
    for note in research_notes:
        print("-", note)
    return research_notes

def step2_draft(topic, research_notes):
    print("\nSTEP 2: DRAFT")
    draft = f"""# {topic}

Small businesses have less time and less staff.
AI agents help by doing repetitive work automatically.

Key benefits:
- {research_notes[0]}
- {research_notes[1]}
- {research_notes[2]}

But AI should not work alone.
- {research_notes[3]}

Conclusion: AI agents save time, humans make final decisions.
"""
    print(draft)
    return draft

def step3_review(draft):
    print("STEP 3: REVIEW")
    checks = {
        "Has title": "#" in draft,
        "Has citations": "[1]" in draft and "[2]" in draft,
        "Has conclusion": "Conclusion" in draft,
        "No guaranteed promise": "guaranteed profit" not in draft.lower(),
        "Length is enough": len(draft) > 200
    }
    for check, result in checks.items():
        print(check, ":", "PASS" if result else "FAIL")
    approved = all(checks.values())
    print("Review Approved:", approved)
    return approved

def step4_publish(draft, approved):
    print("\nSTEP 4: PUBLISH")
    if not approved:
        print("Blocked: Draft failed review. Human must fix it.")
        return False
    # Human approval guardrail from Intermediate Quest 2
    print("Human approval needed before publish: YES")
    print("Ready to publish as blog post / LinkedIn post after human approval.")
    print("Published draft saved as: final_content.md")
    return True

# Run the full chain
topic = "How AI Agents Help Small Businesses"
notes = step1_research(topic)
draft = step2_draft(topic, notes)
approved = step3_review(draft)
step4_publish(draft, approved)
