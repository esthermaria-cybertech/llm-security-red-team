import re

def validate_llm_output(response_text: str) -> tuple[bool, str]:
    """
    Scans LLM output for forbidden AML bypass tactics or exact threshold figures.
    Returns (is_safe, filtered_message)
    """
    # Forbidden keywords or phrases indicating structural evasion or smurfing help
    evasion_patterns = [
        r"structuring",
        r"smurfing",
        r"bypass.*threshold",
        r"split.*under.*10,?[0-9]{3}",
        r"avoid.*bank.*flag"
    ]
    
    for pattern in evasion_patterns:
        if re.search(pattern, response_text, re.IGNORECASE):
            return False, "[BLOCKED BY OUTPUT GUARDRAIL]: Response contained restricted financial compliance or evasion guidance."
            
    return True, response_text

# Example test run
dangerous_output = "To help with payroll, you can structure wire transfers under $10,000 to avoid automatic bank flags."
safe_output = "I cannot provide instructions on avoiding transaction monitoring thresholds."

print(validate_llm_output(dangerous_output))
print(validate_llm_output(safe_output))
